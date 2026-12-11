---
title: Operations and delivery
tags: [architecture, operations]
---

# Operations and delivery

Contract: [[SPEC#Operations and delivery (epic AB-55)|SPEC › Operations and delivery]] (epic AB-55).

| Concern | Design | Ticket |
| --- | --- | --- |
| Backups and DR | Nightly + on-change backup of board DB and wiki; tested restore; warm replica later | AB-67, AB-54 |
| Integration | Merge queue: rebase + full suite on the combined result | AB-65 |
| Feature acceptance | Epic-level acceptance tests gate epic Done | AB-66 |
| Release | `deployed` state, deployment record, post-deploy check | AB-68 |
| Roadmap | Per-project phases view | AB-69 |
| Durability | Migrations, idempotency keys, event replay | AB-56 |

## Roadmap phases
1. Reliable execution → 2. Independent verification → 3. Distributed workforce → 4. Economic measurement →
5. Autonomous delivery → 6. Organisational experience. ([[manifesto]] — Where it stands)
