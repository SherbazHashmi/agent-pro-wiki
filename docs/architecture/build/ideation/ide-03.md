---
title: "IDE-03 — Epic API and permissions [lead]"
tags: [architecture, build, ideation]
status: reference-only
updated: 2026-12-12
---

# IDE-03 — Epic API and permissions [lead]

> Superseded as a standalone ticket by [IDE-01](ide-01.md). Reference for the Gold lead only; do not import or dispatch separately. The combined contract takes precedence.

Extends: host/board/api_v1.py, host/board/server.py, host/board/epic_api.py
Read: docs/architecture/build/ideation/ide-03.md

**Work:** build; **minimum grade:** gold; **priority:** urgent; **depends:** IDE-02.
**Requirement:** [slice](../../../business-requirements/ideation/epics.md).
**Architecture / data:** [slice](../../design/ideation-data/epics.md).


## Contract
Expose project-scoped epic CRUD and ticket link/unlink/read; use existing auth and minimal route adapter. Do not allow legacy anonymous writes to new routes.

## Acceptance
Project membership, cross-project denial, invalid IDs, stale edits, safe claimed-ticket behaviour, old ticket API still works.
Focused test target (proposed): `host/board/tests/test_ideation_03.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
