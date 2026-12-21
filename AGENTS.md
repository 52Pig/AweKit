# AweKit Project Rules

## Source of truth

- Maintain each user-owned skill under skills/<domain>/<skill-name>/.
- Keep the installed Codex skill path as a junction to the source folder. Do not maintain divergent copies.
- Do not copy Codex system or plugin skills into this project.
- Register every skill in catalog.json. Keep the catalog path, folder name, frontmatter name, lifecycle, and version aligned.

## Skill quality

- Give each skill one clear capability and a discriminating trigger description.
- Put task-specific decision guidance in SKILL.md. Add references only for substantial details that are conditionally needed.
- Preserve user authorization boundaries. Do not turn one request or incident into broad implicit permission.
- Prefer explicit deliverables, decision criteria, and evidence over generic slogans or fixed ceremony.
- Keep skills provider-neutral where the workflow allows it. State repository-specific constraints in the relevant domain skill.

## Change control

- Increment the skill version when its behavior or required workflow changes.
- Validate catalog consistency and run the skill-creator validator before installing changes.
- For behavior changes, test realistic tasks and record important limitations in the skill or project notes.
- Keep edits focused. Do not add placeholders, copied manuals, duplicate indexes, or unrelated helper tools.
