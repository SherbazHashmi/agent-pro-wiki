---
title: "IDE-05 — Epic CLI and existing backlog grouping"
tags: [architecture, build, ideation]
status: reference-only
updated: 2026-12-12
---

# IDE-05 — Epic CLI and existing backlog grouping

> Superseded as a standalone ticket by [IDE-01](ide-01.md). Reference for the Gold lead only; do not import or dispatch separately. The combined contract takes precedence.

Extends: shared/board_cli.py
Read: docs/architecture/build/ideation/ide-05.md

**Work:** build; **minimum grade:** silver; **priority:** urgent; **depends:** IDE-03.
**Requirement:** [slice](../../../business-requirements/ideation/epics.md).
**Architecture / data:** [slice](../../design/ideation-data/epics.md).


## Contract
Add epic list/create/link/unlink/read commands through host API; support explicit project. Document manual classification; no automatic backlog edits.

## Acceptance
Round trip existing ticket and ungrouped state; JSON output; cross-project denied by host; no live changes without approval.
Focused test target (proposed): `tests/test_ideation_05.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
