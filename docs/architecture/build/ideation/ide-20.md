---
title: "IDE-20 — Knowledge and proposal web views"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-20 — Knowledge and proposal web views
Extends: host/board/static/ideation.js, host/board/static/index.html
Read: docs/architecture/build/ideation/ide-20.md

**Work:** build; **minimum grade:** silver; **priority:** medium; **depends:** IDE-13, IDE-17, IDE-18.
**Requirement:** [slice](../../../business-requirements/ideation/delivery.md).
**Architecture / data:** [slice](../../components/ideation/handoff.md).
**UI:** [design system](../../design/design-system.md).

## Contract
Existing web UI browse artefacts/trace, review exact proposal/diff, explicit approve and release actions. Split into focused UI tickets before dispatch.

## Acceptance
Draft vs approved clear; review/dispatch separate; permission denied visibly; mobile/desktop design tokens.
Focused test target (proposed): `host/board/tests/test_ideation_20_ui.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
