---
title: Projects — model and storage
tags: [architecture, build]
---

# Projects: model and storage

Everything belongs to a project: its own board, wiki repo and code repo ([[adr-011-project-is-the-unit]]).

## Naming (one slug gives every name)
Slug: `^[a-z][a-z0-9-]{1,30}$`, not ending in `-`, no `--`.

| Thing | Name for slug `agent-pro` |
| --- | --- |
| Code repo | `agent-pro` |
| Wiki repo | `agent-pro-wiki` |
| Folder | `<root>/agent-pro/` |
| Ticket key | `AP` (first letter of each word, upper case; one word: its first 3 letters) |

## Record: `<root>/<slug>/project.json`
```json
{"slug": "agent-pro", "name": "Agent Pro", "key": "AP", "goal": "one line",
 "context": "what every agent should know, max 2000 characters",
 "status": "initialising",
 "members": [{"name": "alice", "role": "owner"}, {"name": "scrum-master", "role": "scrum-master"}],
 "board_data": "<root>/agent-pro/board",
 "code_repo": {"name": "agent-pro", "path": "<root>/agent-pro/code", "url": null},
 "wiki_repo": {"name": "agent-pro-wiki", "path": "<root>/agent-pro/wiki", "url": null},
 "created": "2026-12-11T10:00:00Z"}
```
`status` is `initialising` or `active`.

## Module `project_model.py` (pure, no files)
- `names(slug) -> {"code", "wiki", "key"}`; bad slug raises `ValueError`.
- `new_record(root, slug, name, goal, owner, context="", now=None) -> dict` as above.
  Context over 2000 characters raises `ValueError` saying to put it in the wiki.

## Module `project_store.py`
- `default_root()`: env `BOARD_PROJECTS_ROOT`, else `~/Dashboard-Workspace/projects`.
- `save(root, record)`: write `project.json` atomically (temp file, then rename).
- `load(root, slug) -> dict`; unknown slug raises `KeyError`. Validate the slug first.
- `list_projects(root) -> list`, sorted by name; missing root gives `[]`; skip unreadable records.

Python 3.9 standard library only.
