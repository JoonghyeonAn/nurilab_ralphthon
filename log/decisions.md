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
