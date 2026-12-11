---
title: SDLC workflow
tags: [architecture, flow]
---

# SDLC workflow

**Step 0, project inception:** create the project → mint `<project>-wiki` and `<project>` repos from a
blueprint, start the persistent actors ([[adr-009-project-wiki-and-code-repos]], [[projects]]). Specs land as
PRs in the wiki repo; builds land as PRs in the code repo.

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
  only after bounces, a risk flag or a stall ([[build-loop#5. Hand over — escalation pathing|escalation pathing]]).
- **Send-back** always carries a reason and increments `bounces`; 3 bounces escalate.
- **Challenge the spec:** an engineer that finds the spec wrong or contradictory sends the ticket back to
  Spec, assigned to a human, with the reason ([[design-decisions]]).
- **Human choice of actor:** a human may assign Build to any actor, overriding the pool (decision B1).
- Every move needs a reason ([[principles]]).

Source: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md) · [[manifesto]] (The SDLC on the board)

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `projects/{p}.workflow` | `tickets/{n}.status`, `events`, inbox items |
