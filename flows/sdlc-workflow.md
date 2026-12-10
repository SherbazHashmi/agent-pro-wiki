---
title: SDLC workflow
tags: [architecture, flow]
---

# SDLC workflow

```mermaid
flowchart LR
  BL[Backlog] --> SP[Spec<br/>architect] --> RD[Ready<br/>scrum master] --> BU[Build<br/>engineer] --> QA[QA<br/>qa-agent]
  QA -- pass --> HQ[Human QA] --> MG[Merge] --> DN[Done]
  QA -- send back + reason --> BU
  QA -. escalate .-> AR[Advanced Review<br/>supervisor]
  AR -- verdict --> HQ
  AR -- send back --> BU
  BU -. challenge spec .-> SP
```

- Columns, owners and auto-assign:
  [[SPEC#Workflow v2 — the board is the agents' queue (supersedes the statuses above)|SPEC › Workflow v2]].
- **Advanced Review is escalation-only:** a QA pass goes straight to Human QA; the supervisor sees a ticket
  only after bounces, a risk flag or a stall ([[build-loop#Escalation pathing|escalation pathing]]).
- **Send-back** always carries a reason and increments `bounces`; 3 bounces escalate.
- **Challenge the spec:** an engineer that finds the spec wrong or contradictory sends the ticket back to
  Spec, assigned to a human, with the reason ([[design-decisions]]).
- **Human choice of actor:** a human may assign Build to any actor, overriding the pool (decision B1).
- Every move needs a reason ([[principles]]).

Source: [SPEC.md](../../../config/board/SPEC.md) · [[manifesto]] (The SDLC on the board)
