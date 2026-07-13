"""FT-CoCA pilot: class-conditioned cost adaptation + class-quota curriculum vs uniform-penalty Lagrangian.

Implements the H1 pilot from paper/DRAFT.md §V at reduced scale.
Two arms:
  --method uniform : single Lagrange multiplier, aggregate cost, static class sampling
  --method ftcoca  : per-class multipliers lambda_c + class-quota sampling (mixing floor eps)

Envs:
  --env highway   : highway-env, classes = {highway(common), merge(mid), intersection(rare)}
  --env metadrive : SafeMetaDriveEnv, classes = accident_prob/traffic tiers (cloud/GPU run)

Outputs JSONL logs under --outdir: per-eval per-class failure rates, lambda trajectories.
"""
import argparse, json, os, time
import numpy as np

import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback


# ---------------------------------------------------------------- class configs
HIGHWAY_CLASSES = ["highway", "merge", "intersection"]
# base sampling distribution: intersection is rare by construction (paper §V: long-tail)
HIGHWAY_BASE_P = np.array([0.70, 0.25, 0.05])

OBS_CONFIG = {
    "type": "Kinematics",
    "vehicles_count": 10,
    "features": ["presence", "x", "y", "vx", "vy"],
    "absolute": False,
}

def make_highway_env(cls_name: str):
    env_id = {"highway": "highway-fast-v0", "merge": "merge-v0", "intersection": "intersection-v0"}[cls_name]
    cfg = {
        "observation": OBS_CONFIG,
        "action": {"type": "DiscreteMetaAction"},
        "duration": 30,
    }
    env = gym.make(env_id, config=cfg)
    return env


METADRIVE_CLASSES = ["clean", "obstacle", "dense"]
METADRIVE_BASE_P = np.array([0.70, 0.25, 0.05])

def make_metadrive_env(cls_name: str, seed: int):
    from metadrive.envs.safe_metadrive_env import SafeMetaDriveEnv
    cfg = {
        "clean":    dict(accident_prob=0.0, traffic_density=0.1),
        "obstacle": dict(accident_prob=0.5, traffic_density=0.1),
        "dense":    dict(accident_prob=0.8, traffic_density=0.3),
    }[cls_name]
    return SafeMetaDriveEnv(dict(use_render=False, log_level=50, start_seed=seed, **cfg))


# ---------------------------------------------------------------- shared state
class DualState:
    """Per-class Lagrange multipliers + failure statistics + sampling quotas."""

    def __init__(self, k, method, base_p, budget=0.10, eta=0.05,
                 lam_max=5.0, n_min=8, eps=0.2, window=60):
        self.k, self.method, self.base_p = k, method, np.asarray(base_p, dtype=float)
        self.budget = budget            # per-class failure-rate budget d_c
        self.eta, self.lam_max = eta, lam_max
        self.n_min, self.eps = n_min, eps
        self.window = window
        self.lam = np.ones(k) * 1.0     # uniform: lam[0] is the single multiplier
        self.hist = [[] for _ in range(k)]  # sliding window of 0/1 failures per class

    # --- statistics
    def record(self, cls_idx, failed):
        h = self.hist[cls_idx]
        h.append(1.0 if failed else 0.0)
        if len(h) > self.window:
            h.pop(0)

    def fail_rate(self, c):
        return float(np.mean(self.hist[c])) if self.hist[c] else 0.0

    # --- dual update (bounded: clipping + confidence gating, paper §IV)
    def update(self):
        if self.method == "uniform":
            allh = [x for h in self.hist for x in h]
            if len(allh) >= self.n_min:
                rho = float(np.mean(allh[-self.window:]))
                self.lam[:] = np.clip(self.lam[0] + self.eta * (rho - self.budget), 0.0, self.lam_max)
        else:
            for c in range(self.k):
                if len(self.hist[c]) >= self.n_min:
                    self.lam[c] = float(np.clip(
                        self.lam[c] + self.eta * (self.fail_rate(c) - self.budget), 0.0, self.lam_max))

    # --- class-quota curriculum (ftcoca) vs static base distribution (uniform)
    def sample_class(self, rng):
        if self.method == "uniform":
            p = self.base_p
        else:
            f = np.array([max(self.fail_rate(c), 1e-3) for c in range(self.k)])
            p = (1.0 - self.eps) * f / f.sum() + self.eps / self.k
        return int(rng.choice(self.k, p=p / p.sum()))


# ---------------------------------------------------------------- env wrapper
class ClassMixtureEnv(gym.Env):
    """Samples a class per episode, applies r' = r - lambda_c * cost at failure step."""

    def __init__(self, env_kind, dual: DualState, seed: int, classes, make_fn):
        self.dual, self.classes, self.make_fn = dual, classes, make_fn
        self.rng = np.random.default_rng(seed)
        self.envs = {c: make_fn(c) for c in classes}
        # unify spaces: flatten observations to the largest dim, pad with zeros
        dims = {c: int(np.prod(self.envs[c].observation_space.shape)) for c in classes}
        self.obs_dim = max(dims.values())
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, (self.obs_dim,), np.float32)
        acts = {c: self.envs[c].action_space.n for c in classes}
        self.action_space = gym.spaces.Discrete(max(acts.values()))
        self.cur = None
        self.cls_idx = 0

    def _flat(self, obs):
        v = np.asarray(obs, dtype=np.float32).reshape(-1)
        out = np.zeros(self.obs_dim, dtype=np.float32)
        out[: v.shape[0]] = v[: self.obs_dim]
        return out

    def reset(self, *, seed=None, options=None):
        self.cls_idx = self.dual.sample_class(self.rng)
        self.cur = self.envs[self.classes[self.cls_idx]]
        obs, info = self.cur.reset(seed=int(self.rng.integers(0, 2**31 - 1)))
        return self._flat(obs), {"cls": self.cls_idx}

    def step(self, action):
        a = int(action) % self.cur.action_space.n
        obs, r, term, trunc, info = self.cur.step(a)
        failed = bool(info.get("crashed", False)) or (
            "cost" in info and info["cost"] > 0)
        if failed:
            lam = self.dual.lam[self.cls_idx]
            r = float(r) - float(lam)  # Lagrangian penalty at failure step
            term = True
        if term or trunc:
            self.dual.record(self.cls_idx, failed)
        info["cls"] = self.cls_idx
        info["failed"] = failed
        return self._flat(obs), float(r), term, trunc, info


class DualUpdateCallback(BaseCallback):
    def __init__(self, dual, every_steps=2000):
        super().__init__()
        self.dual, self.every = dual, every_steps

    def _on_step(self):
        if self.num_timesteps % self.every == 0:
            self.dual.update()
        return True


# ---------------------------------------------------------------- evaluation
def evaluate(model, classes, make_fn, episodes_per_class, seed):
    rng = np.random.default_rng(seed)
    rates = {}
    for c in classes:
        env = make_fn(c)
        fails = 0
        # eval envs are raw: flatten obs the same way
        dim = int(np.prod(env.observation_space.shape))
        for ep in range(episodes_per_class):
            obs, _ = env.reset(seed=int(rng.integers(0, 2**31 - 1)))
            done = False
            while not done:
                v = np.asarray(obs, dtype=np.float32).reshape(-1)
                pad = np.zeros(model.observation_space.shape[0], dtype=np.float32)
                pad[: v.shape[0]] = v[: pad.shape[0]]
                act, _ = model.predict(pad, deterministic=True)
                a = int(act) % env.action_space.n
                obs, r, term, trunc, info = env.step(a)
                failed = bool(info.get("crashed", False)) or ("cost" in info and info["cost"] > 0)
                if failed:
                    fails += 1
                    break
                done = term or trunc
        env.close()
        rates[c] = fails / episodes_per_class
    return rates


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", choices=["uniform", "ftcoca"], required=True)
    ap.add_argument("--env", choices=["highway", "metadrive"], default="highway")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--steps", type=int, default=60000)
    ap.add_argument("--eval-every", type=int, default=15000)
    ap.add_argument("--eval-episodes", type=int, default=30)
    ap.add_argument("--outdir", default="results")
    args = ap.parse_args()

    if args.env == "highway":
        import highway_env  # noqa: F401  (registers envs)
        classes, base_p = HIGHWAY_CLASSES, HIGHWAY_BASE_P
        make_fn = make_highway_env
    else:
        classes, base_p = METADRIVE_CLASSES, METADRIVE_BASE_P
        make_fn = lambda c: make_metadrive_env(c, args.seed)

    os.makedirs(args.outdir, exist_ok=True)
    tag = f"{args.env}_{args.method}_s{args.seed}"
    log_path = os.path.join(args.outdir, f"{tag}.jsonl")

    dual = DualState(len(classes), args.method, base_p)
    env = ClassMixtureEnv(args.env, dual, args.seed, classes, make_fn)
    model = PPO("MlpPolicy", env, seed=args.seed, verbose=0,
                n_steps=1024, batch_size=256, learning_rate=3e-4)

    t0 = time.time()
    with open(log_path, "w", encoding="utf-8") as f:
        done_steps = 0
        while done_steps < args.steps:
            chunk = min(args.eval_every, args.steps - done_steps)
            model.learn(total_timesteps=chunk, reset_num_timesteps=False,
                        callback=DualUpdateCallback(dual))
            done_steps += chunk
            rates = evaluate(model, classes, make_fn, args.eval_episodes, seed=10_000 + args.seed)
            rec = dict(step=done_steps, method=args.method, seed=args.seed,
                       rates=rates, lam=[float(x) for x in dual.lam],
                       train_fail={c: dual.fail_rate(i) for i, c in enumerate(classes)},
                       wall=round(time.time() - t0, 1))
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"[{tag}] step={done_steps} rates={rates} lam={np.round(dual.lam,2).tolist()}", flush=True)

    print(f"[{tag}] done in {time.time()-t0:.0f}s -> {log_path}", flush=True)


if __name__ == "__main__":
    main()
