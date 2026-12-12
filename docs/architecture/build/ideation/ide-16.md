---
title: "IDE-16 — Draft proposals and wiki PR writer [lead]"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-16 — Draft proposals and wiki PR writer [lead]
Extends: host/board/ideation_proposals.py, host/board/wiki_slices.py
Read: docs/architecture/build/ideation/ide-16.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-09, IDE-11, IDE-13.
**Requirement:** [slice](../../../business-requirements/ideation/delivery.md).
**Architecture / data:** [slice](../../components/ideation/handoff.md).


## Contract
Create typed draft ops, isolated wiki branch/PR, validate candidate, submit immutable hash; split Git writer if scope grows. Never approve automatically.

## Acceptance
Retry idempotent; no secrets/unsafe paths; submitted immutable; orphan PR reconciliation; no ticket created.
Focused test target (proposed): `host/board/tests/test_ideation_16.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
