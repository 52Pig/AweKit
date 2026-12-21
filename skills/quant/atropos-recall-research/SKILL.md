---
name: atropos-recall-research
description: Design, audit, implement, and evaluate recall strategies in the Atropos repository.
metadata:
  version: 1.0.0
---

# Atropos Recall Research

Use this workflow for a new Atropos recall strategy or a requested re-evaluation. Read the repository's AGENTS.md and the current demand-pool entry, evaluation standard, and pipeline documentation before changing code.

## Research sequence

1. **Select and branch.** Confirm the next eligible demand-pool item. Fetch the latest main branch from the configured remote, fast-forward local main, and create a strategy branch from it. Keep work and outputs under the Atropos project on the user's requested drive.
2. **Design first.** Add a detailed design under docs/recall. Define the falsifiable hypothesis, formula, PIT inputs and timestamps, universe, missing-data rules, parameters, candidate versions, controls, failure criteria, and complete evaluation plan. Stop for the user's review and approval before strategy implementation or future-label evaluation.
3. **Audit without labels.** After approval, inspect input coverage, time semantics, history availability, universe filters, outliers, and denominators without reading future labels. Freeze parameters and a manifest before candidate generation.
4. **Implement frozen candidates.** Use only signal-day and historical data. For A-share minute studies, verify the feed's timestamp contract and exclude the closing auction from continuous-session features when required. Freeze candidate files before joining v2 labels. Never use future returns, label availability, or the day's target count to select or refill candidates.
5. **Evaluate through the shared pipeline.** Use recall_target v2 and the currently published baseline routes. Evaluate natural expansion with de-duplicated B=500 as the primary capacity. Report per-route and merged Precision, Recall, F1, Lift, fill rate, unique-candidate quality, five-day return diagnostics, and equal-count random expansion hit, Recall, and F1 advantages with paired confidence intervals. Include annual and rolling stability. Report fixed-budget replacement only where both sides fill the registered budget.
6. **Decide at the recall layer.** Judge whether the new route contributes useful candidates to the recall pool. Do not defer a weak recall result to a downstream ranker. Label-linked 5-day metrics are diagnostics, not account PnL or annualized returns.
7. **Close the research loop.** Record the final result and deployment decision in the strategy page, demand pool, summary, and changelog. Preserve code and tests for reproducibility. Remove strategy-specific output only after the documented result is complete and verified.

## Required references

In the Atropos repository, follow:

- docs/RECALL_PIPELINE.md for pipeline entry points and artifacts.
- docs/RECALL_EVALUATION.md for labels, B=500, random expansion, confidence intervals, and reporting rules.
- docs/recall/STRATEGY_DEMAND_POOL.md for registered hypotheses and research order.
- docs/recall/REPORT_SCHEMA.md for report fields and data contracts.

If the current repository standard differs from this summary, follow the current repository standard and update this skill only when the user requests a skill change.
