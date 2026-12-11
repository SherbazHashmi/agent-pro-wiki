---
title: Identity and sign-in
tags: [architecture, build]
---

# Identity: humans and agents sign in; the ngrok login goes away

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

Comes right after projects. Full design: [[authentication]], [[adr-017-unified-identity]].

## One actor, many projects
A table `actors` in the platform database (`project_store.connect(root)`), one row per actor:
```json
{"id": "alice", "kind": "human", "name": "Alice", "email": "alice@example.com", "status": "active"}
```
`kind` is `human` or `agent` (agents have no email). `status` is `active` or `revoked`.
A project's `members[].name` is an actor `id` ([[projects]]).

## Module `actors.py` (no network, no passwords)
- `add(root, id, kind, name, email=None)`: `id` matches `^[a-z][a-z0-9-]{1,30}$`; duplicate id or
  email raises `ValueError`; a human needs an email, an agent must not have one.
- `get(root, id)`, `find_by_email(root, email)` (case-insensitive), `list_actors(root)`.
- `revoke(root, id)`: sets status; records are never deleted.
- Create the table if it is missing.

## Sign-in (lead)
| Who | How |
| --- | --- |
| Human | Firebase sign-in (Google); the verified email must match an active actor |
| Agent | A random token issued once; only its hash is stored; revocable |

Every request resolves to one actor. The `X-Board-As` header stops being trusted from outside
this machine.

## Removing the ngrok login (lead, last)
Only after: every public route needs a signed-in actor, a request without one is refused (tested
through the tunnel), and a revoked actor is locked out. A person confirms before it is switched off.
