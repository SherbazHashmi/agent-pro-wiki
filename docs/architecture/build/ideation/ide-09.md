---
title: "IDE-09 — Pinned wiki slice resolver [lead]"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-09 — Pinned wiki slice resolver [lead]
Extends: host/board/wiki_slices.py
Read: docs/architecture/build/ideation/ide-09.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-08.
**Requirement:** [slice](../../../business-requirements/ideation/context.md).
**Architecture / data:** [slice](../../components/ideation/context.md).


## Contract
Read registered wiki commit/path/heading, validate digest/size and project; compose overview via ordered references. Safe argv and isolated read-only Git access.

## Acceptance
Different commits resolve correctly; traversal/symlink/foreign repo rejected; missing/digest mismatch explicit; no shared checkout reset.
Focused test target (proposed): `host/board/tests/test_ideation_09.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
