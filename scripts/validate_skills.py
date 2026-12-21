"""Validate AweKit catalog entries and skill entrypoints."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


NAME_PATTERN = re.compile(r"^name:\s*([a-z0-9-]+)\s*$", re.MULTILINE)
DESCRIPTION_PATTERN = re.compile(r'^description:\s*["\']?(.+?)["\']?\s*$', re.MULTILINE)


def fail(message: str) -> None:
    raise ValueError(message)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    args = parser.parse_args()
    root = args.project_root.resolve()
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if catalog.get("schema_version") != 1:
        fail("Unsupported catalog schema_version")

    entries = catalog.get("skills")
    if not isinstance(entries, list) or not entries:
        fail("catalog.json must contain a non-empty skills array")

    names: set[str] = set()
    registered_paths: set[Path] = set()
    for entry in entries:
        name = entry.get("name")
        relative = entry.get("path")
        if not name or name in names:
            fail(f"Missing or duplicate skill name: {name}")
        if entry.get("lifecycle") not in {"pilot", "active", "retired"}:
            fail(f"Invalid lifecycle for {name}")
        skill_root = (root / relative).resolve()
        if root not in skill_root.parents:
            fail(f"Skill path escapes the project root: {relative}")
        skill_file = skill_root / "SKILL.md"
        if not skill_file.is_file():
            fail(f"Missing SKILL.md: {skill_file}")
        text = skill_file.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            fail(f"Missing YAML frontmatter: {skill_file}")
        end = text.find("\n---", 4)
        if end < 0:
            fail(f"Unclosed YAML frontmatter: {skill_file}")
        frontmatter = text[4:end]
        front_name = NAME_PATTERN.search(frontmatter)
        description = DESCRIPTION_PATTERN.search(frontmatter)
        if not front_name or front_name.group(1) != name:
            fail(f"Catalog/frontmatter name mismatch: {name}")
        if not description or not description.group(1).strip():
            fail(f"Missing skill description: {skill_file}")
        if "[TODO" in text:
            fail(f"Unresolved scaffold placeholder: {skill_file}")
        if not (skill_root / "agents" / "openai.yaml").is_file():
            fail(f"Missing agents/openai.yaml: {skill_root}")
        names.add(name)
        registered_paths.add(skill_root)

    discovered = {path.parent.resolve() for path in (root / "skills").rglob("SKILL.md")}
    if discovered != registered_paths:
        missing = discovered - registered_paths
        stale = registered_paths - discovered
        fail(f"Catalog mismatch. Unregistered={missing}; missing skill folders={stale}")

    print(f"Validated {len(entries)} skills in {root}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Skill validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
