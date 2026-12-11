---
title: Live plans
tags: [architecture, build]
---

# Live plans

An agent publishes its plan and ticks steps off as it goes, so a person can watch.

## What exists
- `POST /api/tickets/<id>/plan` with `{"markdown": "..."}` and header `X-Board-As` (server.py).
- `Board.post_plan(actor, ticket_id, markdown)` writes `tickets.plan` and `members.now` (db.py).
- The Plan tab and the "now" line on cards already display them.
- The build agent does **not** call it; it only posts a comment.

## Contract
- **Migration:** `Board._migrate` adds any missing column: `tickets.plan`, `tickets.lease_until`,
  `tickets.plan_required_at`, `members.now` (all `TEXT`), the same way `blocked_on` is added.
  An old database must open and accept `create_ticket` and `post_plan`.
- **CLI:** `board plan AB-5` reads Markdown from stdin and posts it. Empty stdin is an error.
- **Progress format:** steps are a Markdown checklist, `- [x] done`, `- [ ] to do`, the current
  one ending with ` ⏳`. Each update posts the whole plan again.
- **Finish:** the "now" line is cleared when the ticket leaves `build`.

## Out of scope
Percent-complete, timing estimates.
