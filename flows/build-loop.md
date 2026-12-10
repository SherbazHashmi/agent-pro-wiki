---
title: "Flow: build loop"
aliases: [Build, Feedback loop, Escalation]
tags: [architecture, flow]
updated: 2026-12-10
---

# Flow: build loop — pick up, raise early, hand over, chase, stop

**Goal:** a cheap actor builds from written context, speaks up early, hands work to whoever can fix it, and
never wastes effort on a ticket that is no longer its own.

```mermaid
flowchart TB
  CL[Claim] --> CTX[Read ticket, comments, spec, wiki]
  CTX --> PL[Post plan] --> ST[Next step: edit / test / PR]
  ST --> IN{Check inbox:<br/>still mine?}
  IN -- removed or stop --> STOP[Stop, note progress, release]
  IN -- yes --> OK{Problem?}
  OK -- no, more steps --> ST
  OK -- no, done --> QA[Move to QA with reason]
  OK -- question --> CM[Comment + tag] --> ST
  OK -- stuck / wrong spec / needs a human --> HO[Hand over] --> NEXT[Take another ticket]
  QA -- send back --> CL
```

## 1. Claim
Atomic claim with a lease ([[pickup-and-locking]]).

## 2. Read context
- **Board:** the ticket, comments, history, linked tickets, previous attempts' failures.
- **Wiki:** linked spec sections and decisions. The run records the wiki commit it read (run evidence).

## 3. Plan, build, comment
Plan first; comment progress and decisions. Tests, a stall watchdog and rollback run locally and cost nothing.

## 4. Raise early
A doubt goes in a comment immediately, with `@` mentions. If work can continue safely on other parts, it does;
if not, the agent hands the ticket over rather than guess.

## 5. Hand over — escalation pathing
Handing over is one action (`board.handOver`) that **tags** (the ticket waits on someone) or **reassigns**
(someone else now owns it), always with a reason.

| Level | Trigger | Goes to | What they do |
| --- | --- | --- | --- |
| 0. Self | Test failure | Same agent | Retry with the failure in context, rollback between attempts |
| 1. Scrum master | Attempts used up, a routing question | Scrum master | Clarify, split, or re-route |
| 2. Supervisor | Technically stuck, 3 bounces, risk label | Supervisor (gold) | Instruct, re-spec, reassign up, or do it |
| 2s. Architect | Spec wrong or unclear | Back to Spec | Amend the spec |
| 3. Human | Scope, design decision, access, budget, supervisor can't resolve | A named human | Decide ([[design-decisions]]), re-scope, or take it |

## 6. Chase
Anything with `waitingOn` set is chased by the scrum master: a nudge after `chaseAfter` (default: agents 30
minutes, humans 1 working day), and after `maxChases` (default 2) it is reassigned, or for a human, passed to
their fallback ([[notifications]]).

## 7. Stop when removed
Before every step the agent drains its inbox ([[adr-020-actor-inbox]]). On `claim_revoked` or `stop` it ends
the run, pushes its branch, comments where it got to, records the run (cost still counted) and takes other work.

## Data ([[firestore-data-model]])
| Step | Writes |
| --- | --- |
| Plan | `tickets/{n}/plans/{v}` |
| Comment / tag | `tickets/{n}/comments`, inbox items for mentions |
| Hand over | `tickets/{n}` (`assignee`, `waitingOn`), `events`, inbox, ledger `escalation` |
| Chase | `tickets/{n}.waitingOn.chases`, `events`, inbox `nudge` |
| Run ends | `tickets/{n}/runs`, ledger `run`, `costLedger`, `stats` |
| Accept / send back | ledger `outcome`, `stats`, `metrics` |

Related: [[sdlc-workflow]] · [[actors]] · [[manifesto#The loop every actor runs|manifesto › The loop every actor runs]]
