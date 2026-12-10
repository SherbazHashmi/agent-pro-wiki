---
title: Projects — viewer
tags: [architecture, build]
---

# Project viewer: one level above the board

```
Projects            ← new top level
 └─ Agent Pro  →  board, team, ways of working
 └─ My App     →  board, team, ...
```

## API
`GET /api/projects` returns, from `project_store.list_projects(default_root())`:
```json
[{"slug": "agent-pro", "name": "Agent Pro", "key": "AP", "goal": "…", "status": "active",
  "members": 3, "counts": {"backlog": 4, "build": 1, "done": 20}}]
```
`counts` comes from that project's `board.db` (`db.Board(...).list_tickets()`); if the file is
missing, `{}`. Never return folder paths.

## Page (`static/projects.js`)
A "Projects" button showing one card per project: name, goal, status, members, and three numbers:
in progress (`build` + `qa`), waiting for you (`merge` + `human_qa`), done.
Single column at 375px wide. Vanilla JS, no `innerHTML` with data.

## Later (lead)
Clicking a card switches the board to that project: requests carry `?project=<slug>`, the server
keeps one `Board` per project, and a "← Projects" link goes back.
