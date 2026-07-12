# auto_research_paper_list

> Companion file to `protocol/PROTOCOL.md` (referenced in its header and §3.1 P1).
> Defines the **paper set** and **per-paper processing roles** used in P1.
>
> ⚠️ **TODO — placeholder.** No real papers are listed yet. P1 (literature
> synthesis) is **blocked** until this table is populated with actual papers.
> See `OPEN-0002` in `log/decisions.md`.

## Tiers

- **Tier-1** — closest competitors; the method must clearly differentiate from these
  (`must-differentiate`).
- **Tier-2** — relevant methods / building blocks.
- **Tier-3** — background / adjacent work.

## Paper set

| # | citation key | title | tier | must-differentiate | lead reader | analysis file |
|---|---|---|---|---|---|---|
| 1 | `TODO` | _add paper_ | — | no | agent-? | `papers/PAPER-01.md` |
| 2 | `TODO` | _add paper_ | — | no | agent-? | `papers/PAPER-02.md` |
| … | | | | | | |

## Processing roles (per PROTOCOL §3.1, P1)

- **lead reader** — writes the per-paper [PAPER] analysis (method, assumptions,
  limitations, results).
- **cross-checker** — verifies claims/citations against the source.
- For every `must-differentiate` paper, the team writes a **contrast paragraph**
  stating how the proposed direction differs.

## How to populate

1. Add each paper as a row above (fill citation key, title, tier).
2. Assign a lead reader and cross-checker (balance load across agent-a/b/c).
3. Create one `papers/PAPER-NN.md` per paper for the detailed analysis.
4. Mark Tier-1 competitors `must-differentiate: yes`.
5. Update `state/STATE.md` OPEN-0002 → resolved, then open P1.
