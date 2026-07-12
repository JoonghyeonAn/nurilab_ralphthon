# STATE — Global Run Ledger

> **Single writer: the current Chair** (PROTOCOL §5). All other agents read-only.
> Update on every loop open/close and every ballot tally.

```yaml
run_status: ACTIVE            # ACTIVE | COMPLETE | HALTED
current_phase: P0             # P0 … P5
phase_status: ACTIVE          # ENTRY | ACTIVE | EXIT_VOTE | CLOSED
global_round: 0               # r — drives role rotation (PROTOCOL §5)
chair: agent-a                # r ≡ 0 (mod 3) → agent-a
open_question: >
  P0 setup: (1) all three agents ACK the protocol in their heartbeat;
  (2) confirm the RUBRIC weights; (3) resolve the target-venue inconsistency
  (IROS 2026 workshop vs. ICML full paper) before P1.
active_loop: L0               # L0 | L1 | L2 | L3
l2_active: false
stalled_agents: []            # agents whose heartbeat lagged Chair's last 2 updates
```

## Current best

| field | value |
|---|---|
| Current Best Method | — (not yet proposed; P2 output) |
| Current Best Result | — (not yet run; P3 output) |
| Selected candidate | — |

## Experimentation policy (BINDING — see decisions.md D-0001/D-0002)

- **Compute**: Apple M2 · 8 cores · **8 GB RAM** · Metal/MPS · **no CUDA**.
- **Scale to the machine, not to the paper.** Small/toy-scale runs are fine;
  optimize for **contribution & novelty**, not absolute SOTA. State the
  compute limitation honestly as a limitation.
- **Stack**: MetaWorld (MuJoCo, CPU) + Stable-Baselines3 (PyTorch MPS/CPU).
  Watch RAM — avoid large replay buffers / many parallel envs.
- **Self-review is deferred** to after the research completes; do not gate
  phase progress on it. Proceed when ready.

## Open questions (carried across phases)

1. **Target venue** — PROTOCOL §0 says IROS 2026 workshop; TASK.md + README say ICML
   (≤4 pages, LaTeX). Pick one at P0; it changes the paper format in P5.
2. **Paper set** — `papers/PAPER.md` and `papers/auto_research_paper_list.md` are
   placeholders. P1 is blocked until real papers are supplied.
3. ~~**Stack confirmation**~~ — RESOLVED (D-0002): MetaWorld + SB3 on M2 CPU/MPS.

## Phase ledger

| phase | status | opened (commit) | closed (commit) | summary |
|---|---|---|---|---|
| P0 | ACTIVE | (initial scaffolding) | — | setup & protocol ack |
| P1 | — | — | — | literature synthesis (blocked on papers) |
| P2 | — | — | — | problem formulation & method variants |
| P3 | — | — | — | implementation & experiments |
| P4 | — | — | — | analysis & claims |
| P5 | — | — | — | writing |
