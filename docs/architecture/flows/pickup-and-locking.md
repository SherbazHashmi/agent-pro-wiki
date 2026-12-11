---
title: Pickup and locking
tags: [architecture, flow]
updated: 2026-12-10
---

# Pickup and locking — taking work, keeping it, losing it

**Goal:** exactly one actor works a ticket at a time, and an actor that loses it stops at once.

```mermaid
sequenceDiagram
  participant A as Agent (agentpro)
  participant F as Cloud Functions
  participant D as Firestore
  F->>D: ticket enters a pool → inbox item "offer"
  D-->>A: inbox listener / 5-min catch-up
  A->>F: board.claim
  F->>D: transaction: next ticket by priority, rank, age; claim == null; not blocked
  F->>D: write ticket.claim {by, node, epoch, leaseUntil}, session lease, event
  F-->>A: ticket (or "nothing to claim")
  Note over A: local heartbeat; lease renewed by any real write
  F->>D: someone reassigns → claim cleared, inbox "claim_revoked"
  D-->>A: stop at next checkpoint
  A->>F: late write
  F-->>A: refused: not the claim holder
```

## Rules
- **Order:** priority, then rank, then age (AB-70).
- **Pools:** an unassigned ticket is claimable by any member with the column's role; an assigned one only by the assignee.
- **Lock:** the claim is a Firestore transaction, so concurrent claimers cannot both win ([[adr-003-atomic-claim-lock]]).
- **Holder only:** moves, plans and run results are accepted only from the claim holder with the current epoch. Anyone can comment.
- **Blocked** tickets are skipped until dependencies are done (AB-17).
- **Losing a ticket:** reassignment, cancellation or lease expiry clears the claim. The agent learns through its
  inbox ([[adr-020-actor-inbox]]), and the functions refuse its writes even if it has not noticed yet.
- **Lease:** 30 minutes by default; expiry is checked when someone next tries to claim ([[adr-019-local-heartbeat-remote-lease]]).

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `actors/{a}/inbox`, `projects/{p}/tickets` | `tickets/{n}.claim`, `sessions/{a}`, `projects/{p}/events`, inbox items |

Contract today (SQLite prototype): [[SPEC#Pickup, locking and status (AB-13 and children)|SPEC › Pickup, locking and status]].
