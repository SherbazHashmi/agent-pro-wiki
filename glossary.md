---
title: Glossary
tags: [architecture, foundations]
---

# Glossary

- **Actor** — a human or agent member of a project. See [[actors]].
- **Claim** — exclusive lock on a ticket by one actor, with a lease. See [[pickup-and-locking]].
- **Lease** — time-limited claim on a ticket or identity (default 30 min), renewed by any real write or a
  half-life renewal; expiry requeues the ticket.
- **Local heartbeat** — the agent's own machine checking the agent every few seconds; never written to the board.
- **Pool** — the set of claimable tickets in a column owned by a role.
- **Rank** — ordinal index within a priority; lower is picked first.
- **Send-back** — returning a ticket to an earlier column with a reason (to Build, or to Spec).
- **Escalation** — routing a ticket to a higher grade after bounces, a stall or a risk flag.
- **Run evidence** — the recorded context of an agent run (spec hash, model, prompt, tools, commit).
- **Status memory** — the agent's published "where am I" record, read without interrupting it.
- **PM board** — the state of the work. **Wiki** — the state of the knowledge.
- **Outcome** — a feature the product owner accepted.
