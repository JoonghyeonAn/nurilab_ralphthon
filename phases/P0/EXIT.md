# P0 — EXIT (Definition of Done)

> Phase: **P0 — Setup & protocol ack** (PROTOCOL §3.1).
> A phase terminates iff every item below is checked with a commit-hash evidence
> link, the exit vote passes (≥2/3 `EXIT: APPROVE`), and no open `BLOCKING`
> critique remains (PROTOCOL §3.3).
>
> This checklist itself must pass one L1 round (propose → critique → vote) before
> P0 work begins.

## Checklist

- [ ] Repo scaffolding exists and matches PROTOCOL §1 layout — evidence: `<commit>`
- [ ] `agent-a` heartbeat shows `protocol_ack: true` — evidence: `<commit>`
- [ ] `agent-b` heartbeat shows `protocol_ack: true` — evidence: `<commit>`
- [ ] `agent-c` heartbeat shows `protocol_ack: true` — evidence: `<commit>`
- [ ] RUBRIC weights confirmed (or amended) by ≥2/3 vote — evidence: `<commit>`
- [ ] Target venue resolved (IROS workshop vs. ICML) and recorded in `/log/decisions.md` — evidence: `<commit>`
- [ ] Experimental stack confirmed (MetaWorld + SB3, or amended) — evidence: `<commit>`
- [ ] Budget / resource thresholds set (PROTOCOL §8.5) — evidence: `<commit>`
- [ ] Paper set supplied and `papers/auto_research_paper_list.md` populated with roles — evidence: `<commit>`

## Exit vote

| agent | verdict | ballot |
|---|---|---|
| agent-a | — | `ballots/agent-a-exit.yaml` |
| agent-b | — | `ballots/agent-b-exit.yaml` |
| agent-c | — | `ballots/agent-c-exit.yaml` |

> On exit: Chair writes a P0 summary to `/log/decisions.md`, sets
> `phase_status: CLOSED`, rotates Chair, opens P1.
