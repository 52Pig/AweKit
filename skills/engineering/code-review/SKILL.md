---
name: code-review
description: Review a code change for correctness, regressions, security risks, and missing tests when the user requests a review.
metadata:
  version: 1.0.0
---

# Code Review

Review the requested change against its intended behavior and the surrounding code. Findings take priority over summaries.

## Review method

1. Read the relevant diff and nearby implementation, callers, tests, and project instructions.
2. Trace changed behavior through normal entry points. Check supported inputs, failure paths, state changes, and compatibility with existing data.
3. Validate findings against the code and tests. Run focused checks when practical and report checks that were not run.
4. Do not make fixes during a review unless the user also requested implementation.

## Findings

- Report only actionable defects or material risks introduced or exposed by the change.
- Order findings by severity. Use the repository's established severity terms when available.
- Give the file and line for each finding, explain the affected behavior, and state a concrete failure scenario.
- Do not report style preferences as defects. Avoid speculative findings that cannot be tied to code behavior.
- If no findings remain, state that clearly and note relevant verification gaps or residual risks.

## Response

Start with findings. Keep the summary brief and secondary. Include exact test commands and outcomes when they materially support the review.
