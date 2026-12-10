---
title: PM board
aliases: [Board, Agent Board]
tags: [architecture, component]
status: built (v1 live), v2 in build (AB-5)
---

# PM board — the state of the work

**Responsibility:** hold tickets, queues, claims and the event log; route work by rules. It never calls a model.
→ [[adr-001-board-is-state]]

## Interfaces
- HTTP API on `127.0.0.1:3030` ([[SPEC#HTTP API (server.py)|SPEC › HTTP API]]), consumed by [[agent-api]] and [[dashboard-app]].
- Event stream (SSE) for workers and the UI ([[SPEC#Architecture — decentralised, event-driven agents|SPEC › Architecture]]).

## Data
Only reachable through the hub controller (the board server); storage is pluggable, SQLite today, Firestore
proposed ([[adr-008-state-behind-hub-controller]]).

SQLite (`db.py`): tickets, comments, events, members, workflow owners
([[SPEC#Data model (db.py)|SPEC › Data model]]). Events are append-only and are the audit trail.

## Behaviour
- Columns and owners, auto-assign on move, send-back: [[sdlc-workflow]].
- Claims, leases, rank, dependencies: [[pickup-and-locking]].
- Every move carries a reason ([[SPEC#Workflow v2 — the board is the agents' queue (supersedes the statuses above)|SPEC › Move reasons]]).

## Constraints
- Binds to localhost only and rejects non-local Host headers (DNS-rebinding guard); remote access goes
  through [[network-access]].
- Rules before models ([[principles]]).

## Tickets
AB-5 (Workflow v2), AB-10 (move reasons), AB-11 (stream), AB-17 (blocked/dependencies), AB-56 (durability,
idempotency, replay).

Source: [SPEC.md](../../../config/board/SPEC.md)
