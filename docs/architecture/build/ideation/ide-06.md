---
title: "IDE-06 — Knowledge graph schema and migrations"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-06 — Knowledge graph schema and migrations
Extends: host/board/knowledge_schema.py
Read: docs/architecture/build/ideation/ide-06.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-04, IDE-05.
**Requirement:** [slice](../../../business-requirements/ideation/traceability.md).
**Architecture / data:** [slice](../../design/ideation-data/knowledge.md).


## Contract
Extend knowledge schema for typed entities/edges, ticket links; add indexes and migration checks. Preserve epic_id.

## Acceptance
Typed foreign keys/unique edges; old epic links survive; idempotent migration and restore; no second DB.
Focused test target (proposed): `host/board/tests/test_ideation_06.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
