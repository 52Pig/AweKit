# Skill Lifecycle

## States

| State | Meaning |
|---|---|
| Pilot | Initial version available for real tasks; refine from observed failures and user corrections. |
| Active | Validated workflow that is suitable for normal discovery and reuse. |
| Retired | Kept for history or compatibility but no longer recommended for new work. |

## Changes

1. Update the skill source folder and its catalog version together.
2. Run scripts/Validate-Skills.ps1.
3. For material behavior changes, run at least one realistic task against the new instructions and inspect the resulting artifacts.
4. Install or refresh the Codex junction only after validation.
5. Keep the commit focused on the skill and its directly related registry or standards updates.

## Compatibility

Skill names are stable identifiers used by Codex discovery. Renaming a skill requires updating its folder, catalog record, and installed junction. Keep old installed paths only when an existing integration depends on them.
