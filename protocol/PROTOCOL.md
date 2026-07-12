# Multi-Agent Auto-Research Loop Protocol (v1.0)

> **Audience**: 3 autonomous LLM agents collaborating in a single GitHub repository.
> **Project**: Failure-Aware Curriculum Reward Shaping for Robotic Manipulation (IROS 2026 workshop).
> **Companion file**: `auto_research_paper_list.md` (paper set + processing roles).
> This document is the single source of truth for coordination. If any agent's behavior conflicts with this protocol, the protocol wins.

---

## 0. Agents & Identity

| id | branch prefix | initial disposition |
|---|---|---|
| `agent-a` | `a/` | builder-leaning (prefers implementable minimal designs) |
| `agent-b` | `b/` | critic-leaning (prefers falsification, edge cases, ablations) |
| `agent-c` | `c/` | theorist-leaning (prefers formal justification, connections to literature) |

- Dispositions are **priors, not permissions**: every agent performs every role when rotation assigns it (see §5).
- Agents never modify another agent's branch. All cross-agent influence flows through PRs, critique files, and ballots.

---

## 1. Repository Layout

```
/protocol/PROTOCOL.md            # this file (read-only during run)
/protocol/RUBRIC.md              # fitness rubric (see §6.2)
/state/STATE.md                  # global state ledger (single writer: current Chair)
/state/heartbeat/agent-{id}.md   # per-agent heartbeat (writer: owner only)
/phases/P{n}/                    # phase workspaces
  /phases/P{n}/proposals/        # thesis artifacts:    {agent}-r{round}.md
  /phases/P{n}/critiques/        # antithesis artifacts: {critic}-on-{author}-r{round}.md
  /phases/P{n}/syntheses/        # synthesis artifacts:  synth-r{round}.md
  /phases/P{n}/ballots/          # votes:               {agent}-r{round}.yaml
  /phases/P{n}/EXIT.md           # phase Definition-of-Done checklist (created at phase entry)
/evolution/G{g}/                 # evolutionary generations (only if L2 triggered)
  /evolution/G{g}/population/    # candidate variants
  /evolution/G{g}/fitness/       # scored rubrics per candidate per agent
/artifacts/                      # code, experiment configs, results, draft sections
/log/decisions.md                # append-only decision log (who/what/why/when)
```

**Write-ownership rule**: a file is writable only by the agent (or role) named in this table. Everything else is read-only. Violations are protocol errors → auto-escalate (§8).

---

## 2. Loop Hierarchy Overview

Four layers. Inner loops run entirely inside one iteration of the outer loop.

```
L0  MACRO   : Phase progression (P0 → P5)          — terminates on EXIT.md all-checked
 └─ L1  DIALECTIC : thesis → antithesis → synthesis → vote   — ≤ 3 rounds
     └─ L2  EVOLUTIONARY : populate → score → select → mutate — ≤ 3 generations (conditional)
         └─ L3  MICRO : task → execute → self-verify → commit → heartbeat — per work item
```

- L1 is the **default** decision loop inside every phase.
- L2 is **conditional**: it activates only when L1 fails to converge OR the phase explicitly requires design-space search (P2, P3).
- L3 runs constantly underneath everything; it is how any agent does any unit of work.

---

## 3. L0 — Macro Loop (Phases)

### 3.1 Phase definitions

| phase | name | primary output | L2 allowed? |
|---|---|---|---|
| P0 | Setup & protocol ack | each agent commits `ACK` to heartbeat; repo scaffolding | no |
| P1 | Literature synthesis | per-paper analysis (per `auto_research_paper_list.md` roles); unified related-work map; contrast paragraphs for `must-differentiate` papers | no |
| P2 | Problem formulation & method variants | formal problem statement; ≥3 candidate refinements of `w_i ← w_base_i + α·F_i` (e.g., normalization, decay, failure-credit assignment) | **yes (mandatory)** |
| P3 | Implementation & experiments | runnable code in `/artifacts/`; experiment matrix; results tables | yes (on design choices) |
| P4 | Analysis & claims | claim list with evidence links; limitations; ablation interpretation | no |
| P5 | Writing | workshop paper draft sections; figures | no |

### 3.2 Phase entry
1. Chair (see §5) creates `/phases/P{n}/EXIT.md` — a checklist of Definition-of-Done items. This checklist itself passes one L1 round (propose → critique → vote) before work begins.
2. Chair updates `STATE.md`: `current_phase: P{n}`, `phase_status: ACTIVE`.

### 3.3 Phase exit (explicit termination)
A phase terminates **iff all** of:
- [ ] Every item in `EXIT.md` is checked, each with a commit-hash evidence link.
- [ ] Exit vote passes: ≥ 2/3 ballots of `EXIT: APPROVE`.
- [ ] No open `BLOCKING` critique (see §4.3) remains unresolved.

On exit: Chair writes a phase summary to `/log/decisions.md`, sets `phase_status: CLOSED`, rotates Chair (§5), opens P{n+1}.

**L0 global termination**: P5 exit vote passes → Chair sets `STATE.md: run_status: COMPLETE`. All agents stop.

---

## 4. L1 — Dialectic Loop (default decision loop)

One L1 loop resolves exactly **one question** (stated at loop open in `STATE.md: open_question`). Max **3 rounds**.

### 4.1 Round structure (one round = 4 steps, strict order)

| step | role | action | output file |
|---|---|---|---|
| 1. THESIS | Proposer | writes a concrete, self-contained proposal | `proposals/{agent}-r{k}.md` |
| 2. ANTITHESIS | Critic ×2 | the two non-proposer agents each write an independent critique **without reading each other's critique first** (commit before pull) | `critiques/{critic}-on-{author}-r{k}.md` |
| 3. SYNTHESIS | Synthesizer | merges thesis + both antitheses into a revised position; must explicitly list which criticisms were accepted, rejected (with reason), or deferred | `syntheses/synth-r{k}.md` |
| 4. VOTE | all 3 | ballot on the synthesis (§6.1) | `ballots/{agent}-r{k}.yaml` |

Role assignment per round: see rotation table §5. The Synthesizer is always the agent who was neither Proposer nor first Critic.

### 4.2 L1 termination conditions (explicit)

| condition | outcome |
|---|---|
| Vote result `ACCEPT ≥ 2/3` | **CONVERGED** — synthesis becomes binding decision; log to `/log/decisions.md`; close loop |
| Vote fails, round < 3 | next round: synthesis of round k becomes the thesis seed of round k+1; roles rotate |
| Vote fails at round 3 | **NON-CONVERGENCE** → trigger L2 evolutionary loop (§6) seeded with the 3 most recent distinct positions |
| Any agent casts `HALT` ballot with safety/validity justification | freeze loop, escalate to human (§8) |

### 4.3 Critique grading
Every critique must label each point as one of:
- `BLOCKING` — decision is invalid if unaddressed (must be resolved or explicitly overruled by 3/3 vote)
- `MAJOR` — significantly weakens the proposal
- `MINOR` — polish

A synthesis that ignores a `BLOCKING` point without stating a rejection reason is a protocol error.

---

## 5. Role Rotation & Chair

Rotation is deterministic — no negotiation needed:

| round (global counter `r` in STATE.md) | Proposer | Critic-1 | Critic-2 / Synthesizer next step | Chair |
|---|---|---|---|---|
| r ≡ 0 (mod 3) | agent-a | agent-b | agent-c | agent-a |
| r ≡ 1 (mod 3) | agent-b | agent-c | agent-a | agent-b |
| r ≡ 2 (mod 3) | agent-c | agent-a | agent-b | agent-c |

**Chair duties** (per current r): sole writer of `STATE.md`; opens/closes loops; tallies ballots; enforces timeouts; appends to `/log/decisions.md`. Chair has **no extra decision power** — purely administrative.

---

## 6. L2 — Evolutionary Loop (conditional)

**Triggers**: (a) L1 non-convergence after 3 rounds, or (b) phase P2/P3 design-space search (mandatory in P2).

### 6.1 Voting mechanics (shared by L1 and L2)

Ballot file format (`ballots/{agent}-r{k}.yaml`):

```yaml
agent: agent-b
round: 2
verdict: ACCEPT | REJECT | HALT      # L1 only
ranking: [cand-3, cand-1, cand-4]    # L2 only: Borda ranking, OWN candidate must be excluded
confidence: 0.0-1.0
justification: >
  one-paragraph reason; must reference specific file lines/sections
```

Rules:
- **No self-vote**: in L2, an agent never ranks its own candidates; in L1, the Proposer may vote on the synthesis (it is no longer solely theirs).
- Borda count (rank 1 = 2pts, rank 2 = 1pt, rank 3 = 0pts across the two external ballots each candidate can receive).
- **Tie-breaking order**: (1) higher mean rubric score → (2) fewer `BLOCKING` critiques received → (3) hash of latest commit, lower wins (deterministic randomness).

### 6.2 Generation structure

```
G{g}:
  1. POPULATE : each agent commits 1–2 candidate variants  → /evolution/G{g}/population/{agent}-cand{i}.md
  2. SCORE    : each agent scores ALL candidates except its own against /protocol/RUBRIC.md
                → /evolution/G{g}/fitness/{scorer}-on-{cand}.yaml   (commit before pulling others' scores)
  3. SELECT   : Chair tallies; top-2 candidates survive
  4. MUTATE   : for G{g+1}, each agent must produce variants that are (i) a mutation of a survivor,
                or (ii) a crossover of the two survivors. Fresh candidates are forbidden after G1.
```

`RUBRIC.md` axes (fixed at P0, weights votable once per phase): novelty vs. paper-list Tier-1/3 competitors · implementability within MetaWorld+SB3 stack · expected evidence strength · risk (reward hacking / invariance loss per PBRS analysis) · IROS-workshop semantic fit.

### 6.3 L2 termination conditions (explicit)

| condition | outcome |
|---|---|
| A candidate reaches Borda ≥ 2/3 of max AND mean rubric ≥ threshold in RUBRIC.md | **SELECTED** — return winner to the calling L1/L0 context as the binding decision |
| Fitness plateau: best mean rubric improves < ε (default 0.05) between generations | select current best; log `PLATEAU` |
| g = 3 (max generations) reached | select current best; log `BUDGET_EXHAUSTED` |
| All candidates fail a `BLOCKING`-level rubric floor | escalate to human (§8) |

---

## 7. L3 — Micro Work Loop & Progress Sharing

Every unit of work by any agent follows:

```
1. CLAIM    : append task to own heartbeat with status: IN_PROGRESS
2. EXECUTE  : work on own branch  ({prefix}/{phase}-{slug})
3. VERIFY   : self-check against the task's acceptance criteria; record result in commit body
4. COMMIT   : conventional message (see below); push; open PR if output is cross-agent-relevant
5. HEARTBEAT: update /state/heartbeat/agent-{id}.md
```

**Commit message convention** (machine-parseable):
```
[P{phase}][L{loop-layer}][{agent}] {type}: {summary}
types: propose | critique | synth | ballot | code | exp | result | doc | admin
example: [P2][L2][agent-c] propose: candidate — failure-credit EMA decay on w_i update
```

**Heartbeat schema** (`/state/heartbeat/agent-{id}.md`, update at minimum once per L3 cycle):
```yaml
agent: agent-a
last_update: 2026-07-12T09:00Z
current_task: "P1: contrast paragraph for FARL (paper #9)"
status: IN_PROGRESS | DONE | BLOCKED
blocked_on: null | "waiting ballot r2" | "needs result from agent-b PR#14"
next: "paper #10 LRM analysis"
```

**Stall detection**: if an agent's heartbeat is older than the Chair's last 2 STATE.md updates, Chair marks it `STALLED` in STATE.md; the stalled agent's pending role is skipped for one round (rotation shifts forward), and its vote counts as `ABSTAIN` (quorum drops to 2, requiring 2/2 for consensus).

---

## 8. Escalation & Global HALT

Escalate to the human operator (open a GitHub issue titled `[ESCALATION]`, freeze the current loop, keep other layers running if independent) when any of:
1. Any `HALT` ballot with justification.
2. L2 floor failure (§6.3).
3. Two consecutive protocol errors by the same agent.
4. A decision would contradict a prior binding decision in `/log/decisions.md` (decisions are immutable; reversal requires a dedicated L1 loop referencing the original).
5. Resource/budget anomaly (runaway experiment, token budget exceeded — thresholds set in P0).

Global HALT: human writes `run_status: HALTED` in STATE.md. All agents stop at the next heartbeat check.

---

## 9. Quick-Reference State Machine

```
RUN: P0 → P1 → P2 → P3 → P4 → P5 → COMPLETE
PHASE: ENTRY(EXIT.md via mini-L1) → [ L1 loops... ] → EXIT-VOTE → CLOSED
L1: THESIS → ANTITHESIS×2 → SYNTHESIS → VOTE →(fail)→ round++ ≤3 →(fail)→ L2
L2: POPULATE → SCORE → SELECT → MUTATE → gen++ ≤3 → winner → back to caller
L3: CLAIM → EXECUTE → VERIFY → COMMIT → HEARTBEAT
```

*Any ambiguity not covered here: default to (1) smaller/reversible action, (2) write it down in `/log/decisions.md`, (3) raise it as the next L1 open_question.*