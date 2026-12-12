---
title: "IDE-12 — Evidence schema and store"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-12 — Evidence schema and store
Extends: host/board/verification_store.py, host/board/knowledge_schema.py
Read: docs/architecture/build/ideation/ide-12.md

**Work:** build; **minimum grade:** silver; **priority:** high; **depends:** IDE-07, IDE-08.
**Requirement:** [slice](../../../business-requirements/ideation/progress.md).
**Architecture / data:** [slice](../../design/ideation-data/evidence.md).


## Contract
Add evidence migration in a small prerequisite if needed; append/query revision-bound verification; validate target/test and code baseline.

## Acceptance
Invalid revision denied; append-only; latest relevant evidence retrievable; missing/stale distinguishable.
Focused test target (proposed): `host/board/tests/test_ideation_12.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
