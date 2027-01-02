# Changelog

## Unreleased

- Update ranker-backtest-report to 1.4.0. Default to daily Top100 five-day target hits and paired gains. Keep the market Top20 benchmark separate.

- Add recall-fusion-backtest-report 1.0.0 for multi-route fusion changes and reports. Require frozen pools, matched budgets, target retention and paired net-hit checks. Historical summaries alone cannot establish daily stability.

- Align atropos-ranker-research 1.6.0 and ranker-backtest-report 1.3.0 with market pretraining and matched-pool fine-tuning. Missing controls leave the comparison partial. No training or account replay is implied.

- Pin daily market inference and disk retention checks in atropos-ranker-research 1.5.0.

- Require market-only training and selection in atropos-ranker-research 1.4.0.

- Separate market-wide supervised rows from capped ranking views in atropos-ranker-research 1.3.0.

- Pin ranking data components, architecture versions and immutable Forge runs in atropos-ranker-research 1.2.0.

- Group standalone ranking runs by model under `output/rank_pipeline/`. Keep evaluation inputs and reports separate from frozen predictions.

- Document local Stage 2 manifest ownership and standalone report paths. Existing pipeline reports retain their original locations. These skill checks do not generate missing training or inference artifacts.

- Add ranking research controls for temporal leakage and overfitting. Require evidence in ranking reports.

- Register separate Atropos recall and ranking report skills. Resolve documentation in the target checkout. The ranking skill audits partial evidence when the dedicated report generator is unavailable.
- Align the recall research version and use the phase index for demand discovery.

## 1.0.0

- Establish AweKit as the source of truth for user-managed Codex skills.
- Add engineering, platform, and quant domains with catalog validation and junction installation.
