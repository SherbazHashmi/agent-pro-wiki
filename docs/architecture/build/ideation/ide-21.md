---
title: "IDE-21 — Progress web view"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-21 — Progress web view
Extends: host/board/static/ideation-progress.js
Read: docs/architecture/build/ideation/ide-21.md

**Work:** build; **minimum grade:** silver; **priority:** medium; **depends:** IDE-19.
**Requirement:** [slice](../../../business-requirements/ideation/progress.md).
**Architecture / data:** [slice](../../components/ideation/progress.md).
**UI:** [design system](../../design/design-system.md).

## Contract
Expose existing project UI spec/delivery/verification counts, missing links/tests, blocked/stale evidence.

## Acceptance
No conflation of Done with verified; correct distinct totals; empty unknown; responsive accessible view.
Focused test target (proposed): `host/board/tests/test_ideation_21_ui.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
