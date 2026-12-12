---
title: "IDE-14 — Ticket context panel and CLI"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-14 — Ticket context panel and CLI
Extends: host/board/static/app.js, host/board/static/ticket-context.js, shared/board_cli.py
Read: docs/architecture/build/ideation/ide-14.md

**Work:** build; **minimum grade:** silver; **priority:** high; **depends:** IDE-13.
**Requirement:** [slice](../../../business-requirements/ideation/context.md).
**Architecture / data:** [slice](../../components/ideation/context.md).
**UI:** [design system](../../design/design-system.md).

## Contract
Display all key manifest entries with role, pinned revision, resolution status and links; CLI show manifest. Split UI and CLI into separate child tickets before dispatch if needed.

## Acceptance
All applicable entries visible even if not loaded; pinned link opens selected content; legacy ticket graceful; mobile/desktop and JSON output.
Focused test target (proposed): `host/board/tests/test_ideation_14_ui.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
