# Decision Log (append-only)

> Format per PROTOCOL §7. **Who / what / why / when.** Decisions are immutable;
> reversal requires a dedicated L1 loop referencing the original (PROTOCOL §8.4).

---

### D-0000 · Repo scaffolding created
- **when**: 2026-07-12
- **who**: PM (bootstrap, pre-agent)
- **what**: Initialized the repository to match PROTOCOL §1 layout — `protocol/`,
  `state/` (+ heartbeats), `phases/P0/`, `log/`, `papers/`, `background/`,
  `artifacts/`. Added missing scaffolding: `RUBRIC.md`, `STATE.md`, three
  heartbeats, `phases/P0/EXIT.md`, this log, and paper-list/PAPER placeholders.
- **why**: The auto-research loop cannot start without the files the protocol
  reads and writes. This bootstrap is administrative, not a research decision.
- **evidence**: initial commit(s) on `main`.

### OPEN-0001 · Target venue unresolved
- **status**: OPEN (to be decided at P0)
- **what**: PROTOCOL §0 targets *IROS 2026 workshop*; TASK.md + README target
  *ICML* full-paper format (≤4 pages, LaTeX). These imply different P5 outputs.
- **needed**: a P0 decision picking one venue.

### OPEN-0002 · Paper set missing
- **status**: OPEN (blocks P1)
- **what**: `papers/PAPER.md` and `papers/auto_research_paper_list.md` are
  placeholders. Literature review cannot begin until real papers are supplied.
- **needed**: PM to add the paper set (PDFs/links/text) + processing roles.

### D-0001 · PM directive — compute-adaptive, novelty-first experimentation (BINDING)
- **when**: 2026-07-12
- **who**: PM
- **what**: Experiments are scaled to the **local compute environment**, not to
  paper-scale compute. Confirmed hardware: **Apple M2, 8 cores, 8 GB RAM, Metal
  (MPS); no CUDA.** Even small/toy-scale experiments are acceptable **so long as
  the contribution and novelty are the focus** — the point is to demonstrate the
  idea's validity, not to match large-scale numbers.
  - Prefer: small nets, short training budgets, few seeds, cheap MetaWorld tasks,
    CPU/MPS. Keep runs reproducible on this machine.
  - The claim of a paper must be about the **mechanism/novelty**, not absolute SOTA.
  - Report honestly that scale is compute-limited (a stated limitation, not hidden).
- **why**: PM directive; matches available hardware while keeping scientific value.
- **also**: **Self-review is deferred to after the research is complete** — do not
  gate progress on it. Proceed through phases when ready.
- **updates**: supersedes the RUBRIC A2 assumption of an unspecified stack — the
  stack is now MetaWorld + SB3 on Apple-Silicon CPU/MPS (see OPEN-0003 → resolved).

### D-0002 · Experimental stack confirmed
- **when**: 2026-07-12
- **who**: PM (via D-0001)
- **what**: Stack = MetaWorld (MuJoCo, CPU) + Stable-Baselines3 (PyTorch, MPS/CPU)
  on the M2/8 GB machine. Resolves the OPEN stack question. RAM (8 GB) is the tight
  constraint — avoid large replay buffers / parallel envs that exhaust memory.
