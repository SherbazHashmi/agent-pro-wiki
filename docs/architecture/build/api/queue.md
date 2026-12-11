---
title: Host API: project queues, kinds of work and grades
tags: [architecture, build, api]
status: built (PR 15)
updated: 2026-12-11
---

# Project queues, kinds of work and grades (Q1–Q4)

One agent can work on many projects. The **host** keeps the order and hands out tickets; the agent only asks.
There is no AI in the choice: the same records always give the same answer. Code: `host/board/pickup.py`, `grades.py`.

## Which ticket is next
1. A ticket the agent already holds. Reordering never interrupts work.
2. A project passed over `starve_after` times, the most passed over first (default 5; 0 = never).
3. The highest project that is on and has work for it.

Within a project: most urgent, then its own before anybody's, then oldest. Project order beats ticket priority.
Only tickets its seat does, at or below its grade, that nothing blocks.

| Seat | Does when the ticket is its own | Also takes when it is nobody's |
| --- | --- | --- |
| architect | spec, ready, build | ready: architecture, design |
| builder | spec, ready, build | ready: build |
| qa | ready, build, qa, advanced_review | any in qa; ready: qa |
| supervisor | any of these | nothing: it may cost money, so it waits to be asked |

## Q1. `GET /api/v1/agents/{id}/queue`
Caller: P or M, yours. `{version, starve_after, projects: [{project, name, priority, seat, enabled, waiting,
need_higher_grade, passed_over, working_on}]}`, highest first.

## Q2. `PUT /api/v1/agents/{id}/queue`
Caller: P or M, yours. `{version, projects: [{project, enabled}], starve_after}`; leave out what doesn't change.
`409 queue_changed` if someone changed it since `version`. Adding a project is joining it (J2); taking it out is
leaving (J13). Owning a project gives no say over someone else's agent's order.

## Q3. `POST /api/v1/agents/{id}/claim`
Caller: M, its own agent. `{skip: [slugs]}`: projects this machine can't reach just now. → `204`, or `{why, ticket,
links, key, project: {slug, name, goal, context, code_url, wiki_url, seat}}`. The ticket is claimed, by one agent only.

## Q4. `PATCH /api/v1/projects/{slug}`
Caller: O. `board_url`, `code_url`, `wiki_url`, `grades`, `resources`.

## Kinds of work and grades
A ticket's `work` is architecture, design, build or qa. Its `grade` is the lowest that may take it; unset means the
project's grade for that kind of work. Review stages always use the project's qa grade.

| architecture | design | build | qa |
| --- | --- | --- | --- |
| gold | gold | silver | gold |

An agent's grade is chosen when it is added. Suggested: local under 20B bronze, local 20B or more silver, cloud gold.

**Documents.** A ticket's `links` and a project's `resources` are `{title, kind: design|reference, in: wiki|code|web,
at}`; a resource may add `for: [kinds of work]`. The agent is given wiki and code pages; web ones are only named.

## Data
`agents`: `queue_version`, `starve_after`. `agent_projects`: `position`, `enabled`, `skipped`. Board `tickets`: `work`,
`grade`, `links`. Every claim adds a `work.claim` row to `audit` saying why.
