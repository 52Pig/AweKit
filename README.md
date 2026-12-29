# AweKit

AweKit is the versioned home for reusable Codex skills and workflow guidance.

The name combines the curated-resource convention used by Awesome lists with a practical kit of reusable capabilities. The project is broader than vibe coding, so its name does not tie it to one coding style.

## Skills

| Domain | Skill | Lifecycle | Purpose |
|---|---|---|---|
| Engineering | code-review | Active | Review changes for correctness, regression risk, and test gaps. |
| Platform | github-repo-workflow | Active | Connect, push, and create fully described GitHub pull requests. |
| Quant | atropos-recall-research | Pilot | Follow Atropos recall research design, audit, implementation, and evaluation stages. |
| Quant | recall-backtest-report | Pilot | Audit Stage 1 candidate coverage and incremental quality. |
| Quant | [recall-fusion-backtest-report](skills/quant/recall-fusion-backtest-report/SKILL.md) | Pilot | Evaluate candidate fusion against the union and equal-budget round robin, including capacity and downstream ranking checks. |
| Quant | atropos-ranker-research | Pilot | Audit Stage 2 data handoff, decision-time information, market pretraining, pool fine-tuning and overfitting. |
| Quant | ranker-backtest-report | Pilot | Check local Stage 2 reports, matched training controls, Top N rankings, execution and account risk on identical pools. |

catalog.json is the machine-readable registry. Each skill has a SKILL.md entrypoint and may include UI metadata or focused supporting material.

Related public conventions include [awesome-vibe-coding](https://github.com/filipecalegario/awesome-vibe-coding), a curated directory of AI-assisted coding tools and references, and [awesome-agent-skills](https://github.com/sickn33/agentic-awesome-skills), a cross-agent skill collection. AweKit applies that discoverable collection idea to maintained, validated workflow skills.

## Use

Codex discovers user skills under %USERPROFILE%\.codex\skills. AweKit keeps source files on D and provides scripts/Install-Skills.ps1 to install directory junctions from that discovery directory to the catalogued skill folders. Run scripts/Validate-Skills.ps1 after changing a skill.

## Structure

AweKit contains skills grouped under engineering, platform, and quant, plus standards, scripts, and a machine-readable catalog.
