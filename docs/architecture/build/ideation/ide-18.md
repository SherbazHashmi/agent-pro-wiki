---
title: "IDE-18 — Idempotent ticket materialisation and release [lead]"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-18 — Idempotent ticket materialisation and release [lead]
Extends: host/board/ideation_release.py, host/board/db.py
Read: docs/architecture/build/ideation/ide-18.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-10, IDE-11, IDE-17.
**Requirement:** [slice](../../../business-requirements/ideation/delivery.md).
**Architecture / data:** [slice](../../design/ideation-data/delivery.md).


## Contract
Compose ticket creation transaction, persist epic and pinned manifest, approved operations into Backlog once. Reuse IDE-01 dependency table and claim gate; map proposal-local keys to actual ticket IDs atomically. No second scheduler.

## Acceptance
Retry one ticket per op; partial transaction rollback; unapproved or unresolved dependencies cannot dispatch; current queue/grade/QA untouched.
Focused test target (proposed): `host/board/tests/test_ideation_18.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
