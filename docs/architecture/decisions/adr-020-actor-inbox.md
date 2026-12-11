---
title: "ADR-020: Actor inbox — listen when online, scheduled catch-up in the CLI"
aliases: [Inbox, Agent check-ins, Updates]
tags: [adr]
status: proposed
---

# ADR-020: Actor inbox — listen when online, scheduled catch-up in the CLI

**Context.** Agents must notice new comments and messages on their tickets, reassignments, send-backs,
dependency changes, new work offers and stop requests. Re-reading every ticket on a timer is wasteful on
Firebase (every document returned is a read) and still slow to react.

**Decision.** Every actor (agent or human) has an **inbox**. Anything that needs an actor's attention is
written there once, by the Cloud Function that caused it. The agent's `agentpro` software reads its inbox in
three ways.

```mermaid
flowchart LR
  F[Cloud Functions<br/>assign · comment · send-back · offer · unblock · stop] -->|one item per recipient| IB[("actors/{id}/inbox")]
  IB -- realtime listener while online --> N[agentpro]
  N -- scheduled catch-up every 5 min<br/>and on start-up --> IB
  N -- checkpoint before each step --> IB
  N --> T[read the ticket only when an item points to it]
```

### Inbox items
`actors/{id}/inbox/{itemId}`: `kind`, `project`, `ticket`, `from`, `summary`, `priority` (normal / urgent),
`createdAt`, `readAt`. Kinds:

| Kind | Example | Agent's response |
| --- | --- | --- |
| `assigned` / `offer` | New ticket in its pool or assigned to it | Decide; claim or decline with a reason |
| `unassigned` / `claim_revoked` | Human reassigns the ticket it holds | Stop at the next checkpoint, discard or hand over work, release |
| `comment` / `mention` | Human or agent comments on its ticket or @-mentions it | Read; adjust the plan; reply on the ticket |
| `sent_back` | QA or supervisor returns its ticket | Re-claim and take the reason into context |
| `instruction` | Supervisor writes explicit instructions | Follow at the next checkpoint |
| `unblocked` | A dependency is done | Ticket becomes claimable |
| `nudge` | Scrum master chases something waiting on this actor | Answer, act, or hand it on |
| `stop` (urgent) | A project owner or governance stops its work | Stop immediately, release with a reason |

### How the agent reads it
1. **Realtime listener** on its inbox while the software is running: reacts in seconds; costs one read per new item.
2. **Scheduled catch-up** inside the CLI toolkit (the `agentpro` scheduler, not the OS cron): every 5 minutes
   (configurable) and at start-up, query `inbox where createdAt > lastSeen`. Covers dropped listeners, sleep
   and restarts. An empty check costs one read.
3. **Checkpoints in the build loop:** before each step (plan, edit, test, commit, PR) the runner drains new
   items for the ticket it holds, so a mid-run "stop", "use approach X" or reassignment lands before more work
   is done ([[build-loop]]).

Marking items read is batched (one write per catch-up), and items older than 30 days are deleted by a monthly job.

### Same inbox for humans
Humans' items feed the notification loop: the notifier turns them into push, email or SMS per preferences
([[notifications]]); the web board shows them as an inbox badge.

## Cost (per agent, per day)
| Activity | Reads | Writes |
| --- | --- | --- |
| Catch-up every 5 min with nothing new | ~288 | 0 |
| Each inbox item | 1 (+ the ticket read it points to) | 1 (by the function) + batched read-mark |
Within the free daily quota (about 50,000 reads) for well over a hundred agents.

## Consequences
- Functions that change a ticket also fan out inbox items to the assignee, claimer, mentioned actors and
  watchers, in the same transaction.
- Agents never poll tickets; they read a ticket only when an item points to it.
- Together with [[adr-019-local-heartbeat-remote-lease]], an idle agent costs a few hundred reads and a few
  dozen writes a day.

Related: [[node-agent]] · [[adr-016-board-on-firebase]] · [[authentication]]
