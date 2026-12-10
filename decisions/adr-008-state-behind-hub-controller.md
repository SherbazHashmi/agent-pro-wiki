---
title: "ADR-008: Shared state only through the hub controller; pluggable store (SQLite or Firebase)"
aliases: [Hub controller, State store, Firebase]
tags: [adr]
status: superseded by ADR-016
---

> **Superseded** by [[adr-016-board-on-firebase]]: the board moves to Firestore, clients access it directly with
> their own identity, and invariants move into security rules and Cloud Functions.

# ADR-008: Shared state only through the hub controller; pluggable store

**Context.** The board is the swarm's persistent shared state. Every invariant (atomic claims, leases, move
reasons, column owners, project isolation, audit events) is enforced in one place today: the board server.
Two ways to keep that state were proposed: only via a hub controller, or stored in Firebase.

**Decision (proposed).** Both, layered:

1. **The hub controller is the only door.** No actor, human or agent, reads or writes state directly. Every
   request goes through the controller's API, which authenticates, authorises (project, role), applies the
   rules and appends the event.
2. **The store behind it is an adapter.** `StateStore` interface with two implementations:
   - **SQLite on the hub** (today): free, local, simple; durability via backups ([[operations]], AB-67).
   - **Firebase (Cloud Firestore)**: managed, replicated storage with point-in-time recovery; lets the
     controller be stateless, so it can restart elsewhere or run as a stand-in.
3. Clients never receive Firebase credentials. Only the controller holds the service account.

```mermaid
flowchart LR
  H[Humans] --> C
  A[Agents] --> C
  P[Persistent actors] --> C
  C[Hub controller<br/>auth · rules · claims · events · stream] --> S{StateStore}
  S --> L[(SQLite on hub)]
  S --> F[(Firestore)]
```

**Why not let clients use Firebase directly?** Security rules can check fields, but the board's logic (pick the
next ticket by priority and rank, skip blocked ones, auto-assign owners, require reasons, emit events, enforce
budgets) would have to be duplicated in every client or in Cloud Functions, and an agent with a Firebase token
could bypass it. One controller keeps one set of rules and one audit trail.

## Trade-offs
| | SQLite on hub | Firestore behind controller |
| --- | --- | --- |
| Cost | Free | Free tier has daily read/write quotas; heartbeats and status every 15–30 s per agent can exceed them, so batch or move heartbeats to memory |
| Durability / DR | Backups + restore drill | Managed replication, point-in-time recovery |
| Hub failure | Board down until restored | Controller restarts anywhere with the state intact |
| Atomic claim | `BEGIN IMMEDIATE` + conditional update | Firestore transaction on the candidate ticket |
| Event stream | SSE from the controller | SSE from the controller (controller may listen to Firestore) |
| Data location | On the host | Google Cloud region you choose; ticket and wiki text leave the machine |
| Offline / local-first | Works without internet | Needs internet |

## Proposed path
1. Now: introduce the `StateStore` interface in the board server with the SQLite adapter; no behaviour change.
2. Keep leases and heartbeats in the controller's memory with periodic persistence, so a remote store isn't
   written every few seconds.
3. Add the Firestore adapter behind a config switch; run the full test suite against both.
4. Choose per deployment: a single-machine team stays on SQLite; a distributed swarm uses Firestore.

## Open questions
- Is moving ticket and wiki content to Google Cloud acceptable for every project?
- ~~Wiki storage~~ Decided: the wiki is a per-project git repo; the store holds only references ([[adr-009-project-wiki-and-code-repos]]).

Related: [[pm-board]] · [[network-topology]] · [[adr-001-board-is-state]] · [[projects]]
