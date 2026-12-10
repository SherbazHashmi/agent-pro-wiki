---
title: Pickup and locking
tags: [architecture, flow]
---

# Pickup and locking — async work pickup

```mermaid
sequenceDiagram
  participant W as Worker
  participant B as Board
  W->>B: wait on stream (queued event)
  W->>B: POST /api/queue/{me}/claim
  B->>B: BEGIN IMMEDIATE; candidates (pool, unclaimed, unblocked); order priority, rank, age
  B->>B: UPDATE ... WHERE id=? AND claimed_by IS NULL (retry next on 0 rows)
  B-->>W: ticket + lease_until (or 204)
  loop while running
    W->>B: heartbeat (renew lease) + status
  end
  W->>B: comment, move with reason / send back
  Note over B: lease expires → released "lease expired" → requeued
```

- Order: priority → rank → age (AB-70). Pools per role; hand-assigned tickets only for that member (AB-72).
- Only the holder may move, release or post worker output; others get `409`; humans override with a reason.
- Dependencies block claims until done (AB-17).
- Contract: [[SPEC#Pickup, locking and status (AB-13 and children)|SPEC › Pickup, locking and status]].
- Why: [[adr-003-atomic-claim-lock]].

Status today: claims are per assignee; the conditional update landed in AB-5 (commit 060bf45); pools, rank
and leases are not built.
