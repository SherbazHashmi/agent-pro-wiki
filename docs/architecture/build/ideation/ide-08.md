---
title: "IDE-08 — Revision and slice schema"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-08 — Revision and slice schema
Extends: host/board/knowledge_schema.py
Read: docs/architecture/build/ideation/ide-08.md

**Work:** build; **minimum grade:** silver; **priority:** high; **depends:** IDE-06.
**Requirement:** [slice](../../../business-requirements/ideation/context.md).
**Architecture / data:** [slice](../../design/ideation-data/context.md).


## Contract
Add immutable revision/slice manifest tables, approved revision pointer, ticket context manifest tables and current ticket pointer. Preserve links.

## Acceptance
Migration repeat; revision belongs to item; pinned slice uniqueness; old tickets null; no destructive rewrite.
Focused test target (proposed): `host/board/tests/test_ideation_08.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
