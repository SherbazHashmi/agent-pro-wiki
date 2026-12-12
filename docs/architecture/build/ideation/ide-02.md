---
title: "IDE-02 — Epic store and direct ticket linking"
tags: [architecture, build, ideation]
status: reference-only
updated: 2026-12-12
---

# IDE-02 — Epic store and direct ticket linking

> Superseded as a standalone ticket by [IDE-01](ide-01.md). Reference for the Gold lead only; do not import or dispatch separately. The combined contract takes precedence.

Extends: host/board/epics.py, host/board/db.py
Read: docs/architecture/build/ideation/ide-02.md

**Work:** build; **minimum grade:** gold; **priority:** urgent; **depends:** IDE-01.
**Requirement:** [slice](../../../business-requirements/ideation/epics.md).
**Architecture / data:** [slice](../../design/ideation-data/epics.md).


## Contract
Implement create/list/rename/archive and link/unlink transactionally, typed validation and audit. Minimal Board integration; if not small split before dispatch.

## Acceptance
Many tickets per epic; null ungrouped; invalid/archived target denied; claims unchanged; events same transaction; archive preserves links.
Focused test target (proposed): `host/board/tests/test_ideation_02.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
