---
title: Projects
aliases: [Project, Workspace]
tags: [architecture, component]
status: proposed
---

# Projects — separate entities

**Responsibility:** isolate each product so it has its own board, wiki, team, repositories, budget and
roadmap, while actors and blueprints can be shared across projects.

## A project owns
| Part | Notes |
| --- | --- |
| Board | Its own tickets, columns/owners, queues, ticket keys (e.g. `AP-12`, `WEB-3`) |
| Wiki | Its own specs, ADRs and docs; may link to shared pages and blueprints |
| Team | Membership with a role and grade **per project**; one actor can be in many projects |
| Repositories | One or more repos agents may branch and open PRs in |
| Budget | Token and human-hour caps; cost per accepted outcome reported per project |
| Roadmap | Phases and epics (AB-69) |
| Blueprints used | Which [[solution-blueprints]] (and versions) it was started from |

## Isolation rules
- A board token is scoped to one project and one role; claims, queues and events never cross projects.
- Context given to an agent comes only from its project's wiki plus explicitly shared pages.
- Projects can be archived; the archive keeps board, wiki and events for audit.

## Creating a project
`board project create NAME --from-blueprint web-static-free` → board, wiki skeleton, default column owners, a
scrum master, and starter tickets from the blueprint.

## Hub fit
One hub serves many projects ([[network-topology]]); projects are partitions of the hub's state, not separate
servers. A project may later move to its own hub.

Today: the board is single-project (keys `AB-n`). Related: [[pm-board]] · [[wiki]] · [[actors]]
