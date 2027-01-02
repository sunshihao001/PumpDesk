---
name: desk-post-trade-review
description: Append-only journaling and structured review of every completed ticket. Separates process grade from outcome grade.
bots:
  - bot-09-journal
gates:
  - G-2
required_tools:
  - portfolio.ledger_read
  - portfolio.pnl
  - journal.append
required_data: []
permissions:
  max_side_effect: paper-write
  network: true
  filesystem: var
---

# Desk Post-Trade Review

## L1 - Summary
Structured review of every completed ticket, owned by JOURNAL with EXIT and CHIEF contributing. Grades the process independently of the outcome so the desk improves its decisions, not just its luck.

## L2 - Method
1. Log every completed ticket with the journal entry schema:
```
TICKET: SOL-YYYYMMDD-NNN
Mint: ...
Entry / Exit Time: ...
Size: ...
Realised P&L: ...
Process Grade: A / B / C / F
Outcome Grade: Win / Scratch / Loss
What Went Well: ...
What Broke: ...
Action Items: ...
```
2. Rules: append only, never delete or overwrite. Process grade is independent of outcome.
3. JOURNAL renders the daily and weekly reports from the ledger; CHIEF routes action items back into risk limits and strategy rules.

## Failure modes
- Missing entry data: mark fields `unavailable`, never invent fills or prices.
- Grading the outcome instead of the process: re-grade. A good process with a loss outranks a lucky win.
- Late or skipped reviews: the ticket stays open in the journal until reviewed.

## References
- CLI: `pumpgrok journal rollup`, `pumpgrok report --daily`, `pumpgrok report --weekly`
- Companion skills: `desk-folders-and-journal` (layout), `position-monitoring` (exit rules)

## Independent host research record

A host research artifact is not a completed ticket or native receipt. Ask the host to preserve a traceable full report using docs/research/goal-directed-review.md, including actual evidence, alternative explanations and limitations. Do not write a fictitious trade, fill, performance statistic or ledger entry. Original append-only rules and permissions remain unchanged.

## LogEarn professional research supplement (candidate K03-A)

Research supplement: native completed-ticket reviews still read the ledger and have native receipts. Independent host observation reports have no simulated or real fill. Use the full pattern-review report fields in docs/logearn-research/pattern-review.md, cite actual knowledge, source and action for each material claim, keep partial/failed/unknown samples, and separate as-of research from later hindsight. Review coverage and reasoning, not profitability. Save via the explicitly permitted host workspace; no unauthorized journal append or ledger writes. A chat summary is not the report.
