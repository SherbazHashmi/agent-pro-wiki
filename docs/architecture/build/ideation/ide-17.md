---
title: "IDE-17 — Human review and atomic approval [lead]"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-17 — Human review and atomic approval [lead]
Extends: host/board/ideation_approval.py
Read: docs/architecture/build/ideation/ide-17.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-16.
**Requirement:** [slice](../../../business-requirements/ideation/delivery.md).
**Architecture / data:** [slice](../../design/ideation-data/delivery.md).


## Contract
Human-only review exact manifest, verify Git and optimistic versions, commit graph/pins/audit atomically. API integration minimal, split if large.

## Acceptance
Agent approval denied; changed candidate requires review; Git failure/DB rollback no baseline change; conflict explicit; replay safe.
Focused test target (proposed): `host/board/tests/test_ideation_17.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
