---
title: "ADR-007: Persistent actors and ad-hoc actors"
aliases: [Persistent actors, Ad-hoc actors]
tags: [adr]
status: accepted
---

# ADR-007: Persistent actors and ad-hoc actors

**Context.** A swarm needs someone always there to talk to and to keep the work moving, but build capacity
should come and go freely with members' machines and budgets.

**Decision.** Two kinds of actor:

| | Persistent actors | Ad-hoc actors |
| --- | --- | --- |
| Examples | Scrum master; notifier; ideation agent (on call) | Engineers (build), QA, supervisors, specialists |
| Availability | Always on, per project; answers chat at any time | Join and leave at will; no promise to be there |
| Where they run | On or next to the hub, supervised by the hub's Dashboard (restart on crash) | On any spoke machine |
| Responsibility | Standing duties: routing, chasing stalls, escalation, standups, answering "where are we?" | One claimed ticket at a time; nothing between tickets |
| State | No private state: memory is the board and wiki, so a restart or replacement loses nothing | Stateless between tickets; work in flight protected by leases |
| Cost | Rules first, small local model for language; cheap enough to run 24/7 | Paid per ticket (tokens or hours), by grade |
| Failure | Health-checked; a stand-in takes over the same role from board state | Lease expires, ticket requeues to the pool |
| Identity | Project-scoped member with a fixed role (`persistent: true`) | Member with role, grade and capacity; may hold several projects |

**Rules.**
1. Every project has at least one persistent actor: the scrum master. A project without one is paused.
2. Persistent actors never hold build work; they route it. Ad-hoc actors never hold standing duties.
3. Humans talk to the project through the persistent actor (chat, notifications) and act on tickets directly.
4. A persistent actor's "always available" is measured: chat response time and uptime are shown in [[observability]].

**Consequences.** Humans always have someone to ask; capacity scales by adding spokes; losing any ad-hoc
actor costs at most one lease. The hub must host and supervise the persistent actors ([[network-topology]]).
