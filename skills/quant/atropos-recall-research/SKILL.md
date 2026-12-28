---
name: atropos-recall-research
description: Design, audit, implement, and evaluate recall strategies in the Atropos repository.
metadata:
  version: 1.3.1
---

# Atropos Recall Research

Use this workflow for a new Atropos recall strategy or a requested re-evaluation. Read the repository's AGENTS.md and the current demand-pool entry, evaluation standard, and pipeline documentation before changing code.

## Research sequence

1. **Select and branch.** Confirm the next eligible demand-pool item. Fetch the latest main branch from the configured remote, fast-forward local main, and create a strategy branch from it. Keep work and outputs under the Atropos project on the user's requested drive.
2. **Design first.** Add a detailed design under docs/recall. Define the falsifiable hypothesis, formula, PIT inputs and timestamps, universe, missing-data rules, parameters, candidate versions, controls, failure criteria, and complete evaluation plan. Stop for the user's review and approval before strategy implementation or future-label evaluation.
3. **Audit without labels.** After approval, inspect input coverage, time semantics, history availability, universe filters, outliers, and denominators without reading future labels. Freeze parameters and a manifest before candidate generation.
4. **Implement frozen candidates.** Use only signal-day and historical data. For A-share minute studies, verify the feed's timestamp contract and exclude the closing auction from continuous-session features when required. Freeze candidate files before joining v2 labels. Never use future returns, label availability, or the day's target count to select or refill candidates.
5. **Evaluate through the shared pipeline.** Use recall_target v2 and the currently published baseline routes. A new route is evaluated as an additional recall route by default, including when the existing baseline is already near or at B=500. Evaluate its natural expansion with de-duplicated B=500 as the primary capacity. Report per-route and merged Precision, Recall, F1, Lift, fill rate, unique-candidate quality, and equal-count random expansion hit, Recall, and F1 advantages with paired confidence intervals. Include annual and rolling stability. Report fixed-budget replacement only where both sides fill the registered budget and the replacement comparison was explicitly registered. Generate the unified HTML report with the five-day diagnostics below.
6. **Decide at the recall layer.** Judge whether the new route contributes useful candidates to the recall pool under the active capacity objective. Do not defer a weak recall result to a downstream ranker. Label-linked five-day and annualized metrics are recall-route diagnostics, not account PnL.
7. **Close the research loop.** Record the final result and deployment decision in the strategy page, demand pool, summary, and changelog. Preserve code and tests for reproducibility. Remove strategy-specific output only after the documented result is complete and verified.

## Five-day diagnostics in the HTML report

- Preserve existing return fields and definitions. Report the five-day mean and valid observation count for retrieved candidates with `recall_target=true` separately from the means for all retrieved candidates and all valid evaluation stocks.
- In the five-day factor correlation and strategy return table, show each recall route plus two separate standard-dataset rows covering the report's mature evaluation dates. The full stock pool contains all valid v2 securities for each date. The hit pool contains the valid v2 securities with `recall_target=true` for that date. Label the hit pool as an ex-post reference.
- For every row report IC, ICIR, RankIC, RankICIR, the respective IC and RankIC valid-day counts, annualized return, maximum drawdown, Sharpe, annualized volatility, and return valid-day count. Join by signal date and security. Compute daily Pearson and Spearman correlations against v2 five-day returns, with average ranks for ties. Use each route's frozen candidate scores. For both standard-dataset rows, use and disclose ADV20, the average daily traded value over 20 sessions through the signal date, as the reference score. Summarize IC and RankIC by daily mean and calculate each IR as the mean divided by its sample standard deviation. Render genuinely undefined values as NA with a reason.
- Use daily equal-weight five-day returns for the return diagnostics. The daily-equivalent curve compounds `(1 + five_day_mean)^(1/5)` for annualized return and maximum drawdown. Sharpe and volatility scale the five-day series by `sqrt(252/5)`. Disclose overlapping five-day observations and treat the results as recall diagnostics. Validate that both reference rows and their values appear in the generated HTML. Ranking, position sizing, and account simulation are outside this report's scope.

## Capacity objective when the baseline reaches B=500

When the existing de-duplicated baseline averages at least the registered capacity B=500, continue to evaluate a new route as an additional route by default. A full-capacity baseline does not by itself change the objective or require replacement evaluation. The user of the new route decides whether it should be added to the recall pool or compared as a replacement. Use replacement evaluation only when the new route is explicitly registered as duplicating an existing strategy or the user explicitly requests a replacement comparison.

For the default additional-route evaluation, report and interpret these metrics:

1. Unique added-candidate Precision, Lift, and equal-count random expansion advantages.
2. Natural-expansion merged Precision, Recall, F1, and capacity usage after de-duplication and B=500 truncation.
3. Five-day mean return for added candidates and `recall_target=true` hits as diagnostics, with valid observation counts.

When replacement evaluation is explicitly registered, report fixed B=500 entrants, displaced candidates, entrant hits, displaced hits, net target hits, and fixed-budget Delta Recall. A production recommendation for replacement requires a positive replacement result whose paired confidence interval lower bound is above zero. Small registered route budgets such as K=20 and K=50 may be used for a high-confidence replacement study, with coverage and empty-day rate reported separately. Never choose additional versus replacement evaluation after reading labels.

## Required references

In the Atropos repository, follow:

- docs/RECALL_PIPELINE.md for pipeline entry points and artifacts.
- docs/RECALL_EVALUATION.md for labels, B=500, random expansion, confidence intervals, and reporting rules.
- docs/recall/README.md and the linked phase-specific demand document for registered hypotheses and research order.
- docs/recall/REPORT_SCHEMA.md for report fields and data contracts.

If the current repository standard differs from this summary, follow the current repository standard and update this skill only when the user requests a skill change.
