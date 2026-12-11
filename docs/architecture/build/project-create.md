---
title: Projects — creation
tags: [architecture, build]
---

# Creating a project

One command makes the board, wiki repo and code repo with matching names.
`project_model.py` and `project_store.py` already exist (see [[projects]]).

## Module `project_create.py`
`create(root, slug, name, goal, owner, context="") -> record`

Steps, in order. **Each is skipped if already done**, so running again finishes a half-made project
without duplicates.
1. Record: `project_store.load`, or `new_record` + `save` with status `initialising`.
2. Board: `os.makedirs(<board_data>, exist_ok=True)`, then `db.Board(<board_data>/board.db)`; add member `owner` (kind `human`) and
   `scrum-master` (kind `agent`) if missing.
3. Wiki: folder `wiki/` with `README.md` (name, goal) and `kb/project.md` (context); `git init`, commit.
4. Code: folder `code/` with `README.md` (name, goal, link to the wiki) and `.gitignore`; `git init`, commit.
5. Set status `active` and save.

Run git with argv lists (no shell). Pass `-c user.name=agent-pro -c user.email=agent-pro@localhost`
to commits so they work on a fresh machine.

## CLI (`board_cli.py`)
```
board project create SLUG --name "My App" --goal "one line" [--context TEXT]
board project list
```
These call the modules directly; the server need not be running. The owner is `--as` / `BOARD_AS`.

## Not here
GitHub repos (lead): created **private**, only after the owner confirms.
