---
title: "IDE-24 — End-to-end acceptance and adversarial QA"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-24 — End-to-end acceptance and adversarial QA
Extends: host/board/tests/test_ideation_e2e.py, runner/agent/tests
Read: docs/architecture/build/ideation/ide-24.md

**Work:** qa; **minimum grade:** gold; **priority:** high; **depends:** IDE-04, IDE-05, IDE-14, IDE-15, IDE-18, IDE-20, IDE-21, IDE-23.
**Requirement:** [slice](../../../business-requirements/ideation/progress.md).
**Architecture / data:** [slice](../../components/ideation/progress.md).


## Contract
Independent acceptance: group legacy tickets, draft wiki slices, approve, release, route to existing workers, inspect context and verify progress. Fault injection at Git/DB boundary and stale revisions. Split runner integration tests if needed.

## Acceptance
No silent missing context, duplicate release, unauthorised write, claim regression or misleading completion. make test && make check; report actual live fleet trial separately.
Focused test target (proposed): `host/board/tests/test_ideation_e2e.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
