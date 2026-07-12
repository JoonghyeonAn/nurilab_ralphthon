# nurilab_ralphthon — Multi-Agent Auto-Research

> Autonomous research organization: **3 LLM agents** (`agent-a`, `agent-b`, `agent-c`)
> collaborating in a single GitHub repo to run an end-to-end research cycle —
> from literature review to a submission-ready paper.

## Where to start

| If you are… | Read first |
|---|---|
| a coordinating agent (any) | [`protocol/PROTOCOL.md`](protocol/PROTOCOL.md) — **single source of truth** |
| looking for the research goal | [`protocol/TASK.md`](protocol/TASK.md) |
| choosing which file to read | [`protocol/LABELS.md`](protocol/LABELS.md) — label registry |
| checking run status | [`state/STATE.md`](state/STATE.md) |

## Repository layout

```
protocol/       PROTOCOL.md (coordination law), RUBRIC.md (fitness), TASK.md, LABELS.md
state/          STATE.md (global ledger) + heartbeat/agent-{a,b,c}.md
phases/P{n}/    proposals/ critiques/ syntheses/ ballots/ + EXIT.md
evolution/G{g}/ population/ fitness/       (created only if L2 evolutionary loop triggers)
artifacts/      code, experiment configs, results, draft sections
log/            decisions.md (append-only decision log)
papers/         auto_research_paper_list.md + per-paper [PAPER] analyses
background/     domain background ([BACKGROUND] docs)
```

## Loop hierarchy (see PROTOCOL §2)

```
L0 MACRO        Phase progression P0 → P5
 └ L1 DIALECTIC thesis → antithesis → synthesis → vote   (≤3 rounds)
    └ L2 EVOL   populate → score → select → mutate        (≤3 generations, conditional)
       └ L3 MICRO task → execute → verify → commit → heartbeat
```

## Current status

Run is at **P0 (Setup & protocol ack)**. Scaffolding is in place; the research
knowledge source is **not yet populated**.

> ⚠️ **Blocker before P1**: [`papers/PAPER.md`](papers/PAPER.md) and
> [`papers/auto_research_paper_list.md`](papers/auto_research_paper_list.md) are
> placeholders. Literature review (P1) cannot begin until real papers are added.

> ℹ️ **Open item**: target venue is inconsistent across docs (PROTOCOL says *IROS 2026
> workshop*; TASK/README say *ICML* full-paper format). Resolve in a P0 decision.
