---
title: "IDE-01 — Epic schema and migration"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-01 — Epic schema and migration
Extends: host/board/db.py, host/board/knowledge_schema.py
Read: docs/architecture/build/ideation/ide-01.md

**Work:** architecture; **minimum grade:** gold; **priority:** urgent; **depends:** none.
**Requirement:** [slice](../../../business-requirements/ideation/epics.md).
**Architecture / data:** [slice](../../design/ideation-data/epics.md).


## Contract
Implement additive knowledge_items/knowledge_events and nullable indexed tickets.epic_id after legacy migration; separate schema module and minimal Board hook. No UI/API.

## Acceptance
Fresh/legacy/populated DB; idempotent restart; foreign keys valid; existing ticket values and claims unchanged.
Focused test target (proposed): `host/board/tests/test_ideation_01.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
