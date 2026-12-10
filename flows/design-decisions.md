---
title: "Flow: design decisions with human intervention"
aliases: [Design decisions, Human intervention]
tags: [architecture, flow]
---

# Flow: design decisions with human intervention

**Goal:** agents do the legwork of a decision (options, trade-offs, a recommendation); named humans decide;
the decision is recorded once and every later ticket can cite it.

```mermaid
flowchart TB
  T{Trigger} --> DR[Decision ticket: question, options, recommendation, deciders]
  T1[Architect finds an open question] --> T
  T2[Engineer challenges the spec] --> T
  T3[Supervisor escalates a trade-off] --> T
  T4[Human raises it] --> T
  DR --> N[Notify deciders] --> D{Humans decide}
  D -- decided --> ADR[(ADR in the wiki)] --> U[Spec updated, linked tickets unblocked]
  D -- need more --> R[Agent researches / prototypes] --> DR
```

## Triggers
- **Open question while specifying** (architect).
- **Spec challenge:** an actor finds the spec wrong or contradictory and sends the ticket back to Spec,
  assigned to a human, with the problem and a proposed amendment
  ([[manifesto#The loop every actor runs|manifesto › The loop every actor runs]]).
- **Escalated trade-off** from the supervisor ([[build-loop#5. Hand over — escalation pathing|escalation pathing]]).
- **Raised by a human** (cost, risk, scope).

## Mechanics
- A decision ticket names the **deciders** (e.g. AB-71: Java, Andrew, Sherbaz), the options with
  trade-offs, and the agent's recommendation.
- Tickets that depend on it are **blocked on it** and unblock automatically when it is Done
  ([[SPEC#Dependencies and blocked work (AB-17, absorbs AB-64)|SPEC › Dependencies]]).
- Deciders are notified ([[notifications]]); stale decisions escalate to the next human.
- The outcome is written as an ADR under `decisions/` and the spec is amended; the ticket links both.

Examples: [[adr-005-public-access-basic-auth]] (decided), [[adr-006-notification-channels]] (open).

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `projects/{p}.deciders`, `tickets` | Decision `tickets` (`type: decision`, `waitingOn` the deciders), inbox items, `decisions` index, ADR in the wiki |
