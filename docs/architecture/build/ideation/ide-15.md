---
title: "IDE-15 — Runner bounded context selection and evidence"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-15 — Runner bounded context selection and evidence
Extends: runner/agent/work.py, runner/agent/context_slices.py
Read: docs/architecture/build/ideation/ide-15.md

**Work:** build; **minimum grade:** gold; **priority:** high; **depends:** IDE-13.
**Requirement:** [slice](../../../business-requirements/ideation/context.md).
**Architecture / data:** [slice](../../components/ideation/context.md).


## Contract
Extend _documents with compact full manifest and mandatory selected bodies; model budget, explicit expansion, exact pinned read, record actual slices. Preserve legacy path.

## Acceptance
No silent mandatory truncation; optional omissions visible; over-budget/missing blocks; two versions concurrent; resume replan; test legacy and no cross-import.
Focused test target (proposed): `runner/agent/tests/test_ideation_15.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
