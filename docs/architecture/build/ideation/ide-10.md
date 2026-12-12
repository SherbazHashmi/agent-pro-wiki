---
title: "IDE-10 — Ticket context manifest service"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-10 — Ticket context manifest service
Extends: host/board/ticket_context.py
Read: docs/architecture/build/ideation/ide-10.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-07, IDE-08, IDE-09.
**Requirement:** [slice](../../../business-requirements/ideation/context.md).
**Architecture / data:** [slice](../../design/ideation-data/context.md).


## Contract
Generate immutable applicable slice refs from approved graph; role/required/position; bind current manifest and expose compact retrieval contract. Add audit and replan on version change.

## Acceptance
All applicable key slices represented; legacy null supported; mandatory role missing flagged; same hash on retry; scope/claimed state safe.
Focused test target (proposed): `host/board/tests/test_ideation_10.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
