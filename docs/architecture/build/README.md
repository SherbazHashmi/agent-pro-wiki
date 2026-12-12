---
title: Build sheets
tags: [architecture, build]
status: draft
updated: 2026-12-11
---

# Build sheets

One short page per upcoming feature. A ticket links **one** sheet with a `Read:` line, and the build
agent is given that page instead of the whole SPEC. Keep each under about 60 lines.

**Version 1:** someone else can set the platform up, describe an app, and get it built and deployed
with only approvals from them.

| Order | Sheet | What it gives us |
| --- | --- | --- |
| **first** | [[projects]] · [[project-create]] · [[project-viewer]] | Projects: one command makes board, wiki and code; a page above the board |
| 1 | [[live-plans]] | See each agent's steps live |
| 2 | [[scorecard]] | Know how often tickets finish unaided |
| 3 | [[ticket-branches]] | One branch and PR per ticket; needed before a second machine |
| 4 | [[agent-config]] | An agent is a config file |
| 5 | [[model-adapter]] | Any model provider |
| 6 | [[nodes]] | The two GPU machines take work |
| 7 | [[knowledge-base]] | Agents read what was learned |
| 8 | [[deploy]] | Merge → live (needs a decision) |

Built: [[agents-at-work]] (how agents do tickets, and how you see them) · [[queue]] (one agent, many projects)

## Ideation Mode (proposed)
- [Delivery backlog](ideation-backlog.md) — epic linking and structured dependencies first, then host data model, app logic and MCP.
- [Draft ticket payloads](ideation-tickets.json) — Claude Code import after review; not live tickets.

## Rules for tickets built by the local agent
1. At most **one source file and its test file**. Two source files only if one change is a few lines.
2. Prefer a **new small module** over adding to `db.py`, `server.py` or `app.js` (700–1200 lines;
   edits to them are where it fails).
3. The ticket says what to build; the sheet gives the contract. No "see the parent ticket".
4. First line `Extends: <files>`, second line `Read: <sheet path>`.
5. Anything in `runner/dashboard/config/bin/`, security or credentials is a **[lead]** ticket.
6. A ticket that changes a screen also has `Read: docs/architecture/design/design-system.md`. Every sheet's
   UI is built to [[design-system]]: mobile first, tokens only. Known gaps are in [[ui-audit]].

## Later
The Firebase board ([[firestore-data-model]], [[authentication]]) is designed but not split: it needs
a JavaScript test setup the build agent doesn't have, and version 1 doesn't depend on it.
