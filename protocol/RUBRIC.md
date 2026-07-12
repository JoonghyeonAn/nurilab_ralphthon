# Fitness Rubric (v1.0)

> Referenced by `PROTOCOL.md` §6.2. Used to score candidates in the L2 evolutionary
> loop and to inform L1 votes. **Axes are fixed at P0; weights are votable once per
> phase** (change via a dedicated L1 loop, logged in `/log/decisions.md`).

## Scoring axes

Each candidate is scored **0–5** on every axis by each non-authoring agent
(no self-scoring). Half-points allowed.

| # | axis | weight | 0 (floor) | 5 (ceiling) |
|---|---|---|---|---|
| A1 | **Novelty** vs. paper-list Tier-1/Tier-3 competitors | 0.25 | reproduces an existing method | clear, defensible delta over closest prior work |
| A2 | **Implementability** within the MetaWorld + SB3 stack | 0.20 | needs infra we don't have | runnable with current stack, ≤1 day to prototype |
| A3 | **Expected evidence strength** | 0.25 | untestable / anecdotal | crisp falsifiable prediction with a clean metric |
| A4 | **Risk** (reward hacking / potential-based invariance loss) | 0.15 | breaks PBRS invariance or invites hacking | provably safe shaping (potential-based or bounded) |
| A5 | **IROS-workshop semantic fit** | 0.15 | off-topic for the venue | squarely on-theme, reviewer-legible contribution |

> Weights sum to **1.00**. A4 is scored as *safety* (higher = lower risk), so all
> axes are "higher is better" and the weighted mean is directly comparable.

> **Compute budget (BINDING, decisions.md D-0001/D-0002).** Score **A2** against the
> *actual* machine — Apple M2, 8 cores, **8 GB RAM**, MPS, no CUDA — not paper-scale
> compute. A candidate that only works at large scale scores low on A2. **Novelty (A1)
> and evidence (A3) are judged on the mechanism**, not on matching SOTA numbers:
> a small, cheap experiment that cleanly isolates the contribution scores full marks.

## Aggregate

```
rubric_score(candidate) = Σ_i  weight_i · axis_score_i        # range 0.0 – 5.0
```

## Floors (BLOCKING per PROTOCOL §6.3)

A candidate is **disqualified** (cannot be SELECTED) if any holds:

- **A4 ≤ 1**: reward-hacking / invariance risk is unacceptable.
- **A2 == 0**: not implementable in the agreed stack.
- Any scorer files a `BLOCKING` critique on the candidate that is not overruled 3/3.

## Thresholds (L2 termination, PROTOCOL §6.3)

| symbol | meaning | default |
|---|---|---|
| `SELECT_MEAN` | min mean rubric score for a Borda winner to be SELECTED | **3.5** |
| `PLATEAU_EPS` | min best-mean improvement between generations | **0.05** |
| `MAX_GEN` | max generations before BUDGET_EXHAUSTED | **3** |

## Change log

- v1.0 (P0) — initial rubric committed as scaffolding. Weights are provisional
  and must pass a P0 confirmation vote before P2's mandatory L2 loop.
