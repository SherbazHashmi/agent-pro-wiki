---
title: "IDE-01 — Epic linking and structured ticket dependencies"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-01 — Epic linking and structured ticket dependencies [lead]
Extends: host/board/db.py, host/board/server.py, host/board/api_v1.py, host/board/static/app.js, shared/board_cli.py, host/board/supervisor_merge.py, runner/agent/work.py
Read: docs/architecture/build/ideation/ide-01.md
Read: docs/architecture/design/design-system.md

**Type:** task · **Work:** build · **Grade:** gold · **Priority:** urgent · **Status:** backlog · **Depends on:** none.
**Requirements:** [IDE-BR-01](../../../business-requirements/ideation/epics.md).
**Architecture:** [epic model](../../design/ideation-data/epics.md) · [dependency model](../../design/ideation-data/dependencies.md).

## Objective
Enable the existing Build Mode to organise and sequence work before Ideation Mode. Add nullable epic_id and structured depends_on to the current ticket model/API backed by host SQLite. One primary epic, many prerequisites, distinct from parent_id and blocked_on.

## Contract
- Existing Board._claimable and claim_ticket must enforce dependencies deterministically; no new scheduler or model call. Preserve existing grades, leases, queues, QA and supervisor controls.
- Add epic management, dependency editing, filtering and visible blockers to existing web board and shared CLI. Use existing project authentication and design tokens.
- Keep migrations additive and old clients compatible. Use focused commits and small new modules with thin hooks. This is one Gold/Claude Code lead ticket; IDE-02–05 remain reference slices, not separate tickets.
- Owner reviews grouping and release of existing backlog. Do not automatically classify or release it.

## Acceptance
- Existing tickets migrate with epic_id=null and depends_on=[]; restart is idempotent; IDs, status, grade, assignee, lease and history preserved.
- Create/rename/archive epics; link/unlink existing tickets; filter by epic or ungrouped and display counts. Epics are not executable tickets.
- Set multiple prerequisites across epics; show reverse dependents and unmet reasons. Reject unknown, cross-project, self and circular links atomically, including concurrent opposite edits.
- Unfinished prerequisites prevent new claims and queue counts, including directly assigned and reply-priority work; atomic claim rechecks eligibility. Done prerequisites restore eligibility without overriding Backlog, manual block, grade or priority.
- Reopened prerequisites block unclaimed direct dependents; flag active/completed and transitive impacted work for review. Preserve branch/lease/history; prevent further automated advancement/merge until resolved; no silent rollback or reopen.
- Authenticated, project-authorised edits and audit; agents cannot remove dependencies to bypass gate. Existing UI and CLI show epic, prerequisites, dependents and unmet reason separately from manual blocks.
- Regression tests cover migration, graph, API, concurrency, reopen, grade/lease and UI; make test && make check pass. No live deployment without approval.

Out of scope: broader knowledge graph, context manifests, MCP, user stories, onboarding, new wiki/database service. Plan first; open implementation PR via existing workflow.
