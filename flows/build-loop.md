---
title: "Flow: build loop"
aliases: [Build, Feedback loop, Escalation]
tags: [architecture, flow]
---

# Flow: build loop — tickets, comments, feedback, context, escalation

**Goal:** a cheap actor builds a ticket from written context, gets fast feedback, and escalates along a
fixed path when it is stuck — never silently spinning.

```mermaid
flowchart TB
  CL[Claim ticket<br/>lock + lease] --> CTX[Query context:<br/>ticket, comments, spec, wiki, related tickets]
  CTX --> PL[Post plan] --> WK[Build: edit + test]
  WK -->|tests pass| PR[PR + comment] --> QA{QA}
  QA -- pass --> HQ[Human QA]
  QA -- send back + reason --> CTX
  WK -->|stuck| ESC{{Escalation path}}
  ESC --> CTX
```

## 1. Claim
Atomic claim with a lease, priority then rank ([[pickup-and-locking]]).

## 2. Query context
The actor reads, never guesses:
- **Board:** the ticket, its comments and history, linked and dependent tickets, previous attempts' failures.
- **Wiki:** linked spec sections, ADRs, docs; it records exactly what it read (run evidence,
  [[SPEC#Run evidence (AB-63, absorbs AB-45)|SPEC › Run evidence]]).
- **Ask, don't interrupt:** questions go as a ticket comment mentioning the owner, or to the scrum-master chat;
  other agents' progress is read from status memory ([[observability]]).

## 3. Plan, build, comment
- Plan first ([[SPEC#Plan before work (applies to every agent)|SPEC › Plan before work]]).
- Comments are the record: progress against plan steps, decisions taken, blockers.
- Automatic checks first: tests, watchdog, rollback of a failed attempt.

## 4. Feedback loop
- Before each step the runner drains the agent's inbox for its ticket: new comments, instructions, a
  reassignment or a stop request take effect at that checkpoint ([[adr-020-actor-inbox]]).
- QA sends back with the failing check and a reason; `bounces` increments.
- The next attempt receives the previous failure as context.
- Humans comment on any ticket at any time; the agent picks comments up at its next step.

## Escalation pathing
| Level | Trigger | Who acts | What they do |
| --- | --- | --- | --- |
| 0. Self | Test failure | Same actor | Retry with failure in context (max N attempts, rollback between) |
| 1. Peer / same grade | Attempts exhausted, or a question | Scrum master | Clarify, split the ticket, or re-route to another actor of the same grade |
| 2. Higher grade agent | 3 bounces, stall (no phase change), risk flag | Supervisor (gold agent) | Write explicit instructions; re-spec; re-assign up; or do the work if cheaper |
| 3. Human | Supervisor can't resolve, budget cap hit, spec challenge, decision needed | Named human (owner/architect) | Decide ([[design-decisions]]), re-scope, or take the ticket |

- Every escalation is a move with a reason and notifies the receiver ([[notifications]]).
- Stuck is detected, not declared: the agent's local heartbeat sees no phase change for N minutes, or its
  remote lease expires ([[adr-019-local-heartbeat-remote-lease]])
  ([[SPEC#Agent status memory (AB-73, extends AB-25/27/31)|SPEC › Agent status memory]]).
- Paid tiers have budget caps; over budget the ticket waits for a human.
- Cost of each level is recorded on the ticket ([[adr-004-cost-per-accepted-outcome]]).

Related: [[sdlc-workflow]] · [[actors]] · [[manifesto#Cheap hands, superior supervision|manifesto › Cheap hands]]
