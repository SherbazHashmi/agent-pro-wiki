---
title: "IDE-04 — Epic selector and filtering on current board"
tags: [architecture, build, ideation]
status: reference-only
updated: 2026-12-12
---

# IDE-04 — Epic selector and filtering on current board

> Superseded as a standalone ticket by [IDE-01](ide-01.md). Reference for the Gold lead only; do not import or dispatch separately. The combined contract takes precedence.

Extends: host/board/static/app.js, host/board/static/epics.js
Read: docs/architecture/build/ideation/ide-04.md

**Work:** build; **minimum grade:** silver; **priority:** urgent; **depends:** IDE-03.
**Requirement:** [slice](../../../business-requirements/ideation/epics.md).
**Architecture / data:** [slice](../../design/ideation-data/epics.md).
**UI:** [design system](../../design/design-system.md).

## Contract
Show epic in ticket detail/cards, create/select/unlink and filter by epic or ungrouped; add count view; use existing web design tokens and minimal hook.

## Acceptance
Existing tickets editable; filters work; no claim reset; 390/1440px light/dark; no new UI framework.
Focused test target (proposed): `host/board/tests/test_ideation_04_ui.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
