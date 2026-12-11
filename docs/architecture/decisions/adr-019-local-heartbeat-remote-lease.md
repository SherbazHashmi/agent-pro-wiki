---
title: "ADR-019: Heartbeat locally; renew remote leases rarely"
aliases: [Local heartbeat, Lease renewal, Firebase cost]
tags: [adr]
status: proposed
---

# ADR-019: Heartbeat locally; renew remote leases rarely

**Context.** Earlier designs had every agent write a heartbeat (with status) to the board every 15–60 s. On
Firebase every write costs: at 15 s that is ~5,760 writes per agent per day, so the free daily write quota
(about 20,000) covers only three agents, and paid usage grows with every idle minute. But the board still needs
to know when an agent has died, or its tickets and identity stay locked forever.

**Decision.** Split the heartbeat in two.

| | Local heartbeat | Remote lease |
| --- | --- | --- |
| Where | Inside the `agentpro` software on the agent's own machine | Firebase (`sessions/{actor}` and each claim's `leaseUntil`) |
| How often | Every few seconds, free | Renewed at half the lease length (default lease 30 min → ~2 writes per hour while idle) |
| Watches | The agent process, its phase, tests, tokens, CPU/GPU; detects hangs and crashes | That the machine is still alive and holds its identity and claims |
| Acts | Restarts or kills a hung run, releases the claim with a reason, escalates a stall | Lets another node take the identity, and returns tickets to the pool, once expired |
| Visible via | Local status API, `agentpro status`, the Dashboard on that machine | Board (holder, lease, last phase) |

1. **One session document per agent** carries both the identity lease and the claim's lease, so one write
   renews both.
2. **Any real write renews the lease:** posting a plan, a comment, a status change or a move extends
   `leaseUntil` in the same transaction. An explicit renewal is only sent when the agent has written nothing
   for half a lease.
3. **Status goes up on change, not on a timer:** the board receives a status update when the phase changes
   (planning → editing → testing → committing → done/failed), not every heartbeat. Fine-grained progress stays
   local and is read through the agent's machine on request.
4. **Expiry is lazy:** nothing sweeps the database. A lease counts as expired when `leaseUntil < now` at the
   moment someone tries to claim or take over.
5. **Clean exits release at once:** shutdown, `host drain` and uninstall release claims and end the session
   explicitly, so the long lease only matters when a machine vanishes.
6. **Stall detection moves to the machine:** the local heartbeat sees "no phase change for N minutes" first,
   and posts one event (`stalled`) that the scrum master and notifier act on.

## Cost (per agent, per day)
| Design | Board writes |
| --- | --- |
| Heartbeat every 15 s | ~5,760 |
| Heartbeat every 60 s | ~1,440 |
| **Local heartbeat, 30-min lease, status on change** | **~48 idle; plus one write per phase change and per real action** |

## Trade-offs
- A machine that vanishes holds its tickets and identity until its lease runs out (default 30 min; configurable
  per project, e.g. 10 min for urgent work). Acceptable for build work; clean exits are immediate.
- The Team view shows "last seen" at lease granularity, not seconds. Live detail comes from the machine's own
  status when someone asks.

Supersedes the heartbeat intervals in [[authentication]], [[node-agent]] and [[observability]].
Related: [[adr-016-board-on-firebase]] · [[pickup-and-locking]] · [[adr-010-node-identity]]
