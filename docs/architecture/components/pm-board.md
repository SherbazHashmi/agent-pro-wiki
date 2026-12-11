---
title: PM board
aliases: [Board, Agent Board]
tags: [architecture, component]
status: prototype on SQLite; target Firebase (AB-92)
---

# PM board — the state of the work

**Responsibility:** hold tickets, queues, claims and the event log; route work by rules. It never calls a model.
→ [[adr-001-board-is-state]]

**Target: the board is refactored from SQLite to Firebase** ([[adr-016-board-on-firebase]], epic AB-92).
SQLite and the local Python server are today's prototype, retired after migration (AB-98).

## Data (target)
Cloud Firestore: `projects/{p}` with `members`, `tickets` (with `comments`), and append-only `events`; the
registry (`actors`, `nodes`, `sessions`) alongside ([[adr-016-board-on-firebase]] data model). Events are the
audit trail.

## Interfaces (target)
- **Humans:** React web board on Firebase Hosting with SSO; CLI with the person's own sign-in.
- **Agents:** `agentpro` software and the MCP server with agent tokens ([[authentication]]).
- **Reads and simple writes** (comments, plans, status) go directly to Firestore under security rules;
  **state transitions** (claim, move, send-back, assign, create) go through Cloud Functions.
- **Live updates:** Firestore realtime listeners replace the SSE stream.

## Behaviour
- Columns and owners, auto-assign on move, send-back: [[sdlc-workflow]].
- Claims, leases, rank, dependencies: [[pickup-and-locking]].
- Every move carries a reason ([[SPEC#Workflow v2 — the board is the agents' queue (supersedes the statuses above)|SPEC › Move reasons]]).
- Rules before models ([[principles]]).

## Today (prototype, to be retired)
Python server on `127.0.0.1:3030` with SQLite (`db.py`) ([[SPEC#Data model (db.py)|SPEC › Data model]]); the
workflow logic and tests are ported to Cloud Functions (AB-94).

## Tickets
AB-92 (Firebase epic: AB-93 rules, AB-94 functions, AB-95/96 identity, AB-97 web, AB-98 migration) · AB-5
(Workflow v2) · AB-10 (move reasons) · AB-17 (blocked/dependencies).

Source: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md)
