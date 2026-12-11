---
title: Actors
aliases: [Roles, Grades]
tags: [architecture, foundations]
---

# Actors

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

An **actor** is any member of a project — human or agent — with a **role**, a **specialisation** and a
**grade**. Agents and humans follow the same rules and both have a cost.

## Roles
| Role | Works from | Produces | Hands to | Usually |
| --- | --- | --- | --- | --- |
| Product owner | Goals, feedback, scrum-master chat | Backlog items with the outcome wanted | Architect | Human |
| Architect | Backlog item, specs, docs | Spec: scope, design, acceptance, files, tests | Scrum master | Gold agent or human |
| Scrum master | Specs, queues, skills, load | Split + routed tickets; chases stalls | Engineer | Rules + small local model |
| Engineer (build-agent) | Spec, docs, ticket, supervisor instructions | Plan, then code + tests as a PR | QA | Local model agent |
| QA | Spec, acceptance, PR | Pass, or send-back with reason | Human QA / supervisor | Local model agent |
| Supervisor (advanced-ai-agent) | Escalated tickets | Written instructions, verdict, or the work itself | Engineer / human QA | Gold agent or senior human |
| Documentation | Merged changes, decisions | Updated wiki pages | Everyone | Local model agent |
| Human QA + merge | PR, verdicts | Merge or send back | Done | Human |

Board members and column owners: [[SPEC#Workflow v2 — the board is the agents' queue (supersedes the statuses above)|SPEC › Workflow v2]].

## Persistent and ad-hoc actors
| Kind | Roles | Availability | Runs |
| --- | --- | --- | --- |
| Persistent | Scrum master, notifier, ideation agent (on call) | Always on, always answers | On or beside the hub |
| Ad-hoc | Engineer, QA, supervisor, documentation, specialists | Join and leave at will | Any spoke machine |

Persistent actors hold standing duties and no build work; ad-hoc actors hold one ticket at a time and no
standing duties. → [[adr-007-persistent-and-ad-hoc-actors]]

## Grades and cost
| Grade | Trusted with | Cost unit |
| --- | --- | --- |
| Bronze | Small, fully specified tickets; all work QA'd | Machine time / junior hours |
| Silver | Normal features, QA, splitting work | Some tokens / mid-level hours |
| Gold | Specs, risky changes, supervision, final review | Most tokens / senior hours |

- **Calibrated on entry** (experience, a calibration task, or a known model's record), then **earned**:
  pass rate, bounces and reviewer verdicts move the grade.
- **The agent ledger** records every run, outcome, review, decline, escalation, grade change and host move
  for each actor, with roll-ups for pass rate, bounces and cost per accepted outcome ([[firestore-data-model]]).
- **Cost is on the ticket:** human hours + agent tokens, so cost per accepted feature is visible.
- Routing: cheapest grade that has passed similar work; move up only on signal
  ([[build-loop#5. Hand over — escalation pathing|escalation pathing]]).

Open: grade per skill (capability profiles) was considered and **not adopted** for now.

Sources: [[manifesto]] (Roles; Actor grades and cost) · [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md)
