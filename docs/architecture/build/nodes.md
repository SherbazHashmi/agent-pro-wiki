---
title: Nodes
tags: [architecture, build]
---

# Nodes: more machines on the same queue

Mac (board + 27B model), 4080 Ti machine, 5080 laptop. Each pulls work; the board never pushes.
Needs [[ticket-branches]] first.

## Two stages
1. **Borrow the GPU:** run Ollama on a PC, join Tailscale, point an agent's `model.endpoint` at it.
   No code.
2. **Full node:** the PC runs its own agent (WSL2 on Windows), claims tickets, opens PRs.

## Module `nodes.py` (takes a sqlite3 connection; does not edit db.py)
- `init(conn)`: create table `nodes(name TEXT PRIMARY KEY, max_size TEXT, models TEXT, last_seen TEXT)`.
- `register(conn, name, max_size, models, now)`: insert or update; `models` is a list, stored as JSON.
- `list_nodes(conn, now)`: each node plus `online` (seen in the last 120 seconds).
- `can_take(node, size) -> bool`: `small` < `medium` < `large`.

Times are UTC strings like `2026-12-11T10:00:00Z`.

## API
`GET /api/nodes` lists; `POST /api/nodes/<name>` registers or refreshes.

## Security (lead)
A token per node before the board listens beyond this Mac. Tailscale only, never the public tunnel.

## If a node vanishes
Its ticket lease expires and another node takes it (already built).
