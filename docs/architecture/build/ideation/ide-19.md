---
title: "IDE-19 — Progress rollups"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-19 — Progress rollups
Extends: host/board/ideation_progress.py
Read: docs/architecture/build/ideation/ide-19.md

**Work:** build; **minimum grade:** silver; **priority:** high; **depends:** IDE-07, IDE-12, IDE-18.
**Requirement:** [slice](../../../business-requirements/ideation/progress.md).
**Architecture / data:** [slice](../../design/ideation-data/evidence.md).


## Contract
Derive distinct counts for spec/delivery/verification, include planned/unreleased and direct tickets; no percentage for unknown.

## Acceptance
Shared task dedupe; stale/failed evidence prevents verified; blocked/unlinked shown; empty denominator unknown.
Focused test target (proposed): `host/board/tests/test_ideation_19.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
