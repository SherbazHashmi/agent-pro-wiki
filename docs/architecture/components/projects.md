---
title: Projects
aliases: [Project, Workspace]
tags: [architecture, component]
status: proposed
---

# Projects — separate entities

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**Responsibility:** every product is a fresh, self-contained project: its own **board, wiki, code base and
contributors**, plus budget and roadmap. Nothing is shared between projects except the hosting hub and
blueprints copied in at creation ([[adr-011-project-is-the-unit]]).

## A project owns
| Part | Notes |
| --- | --- |
| Board | Fresh board: own state and event log, numbering from 1 (`WEB-1`), columns/owners, queues, persistent actors |
| Wiki repo | `<project>-wiki`, minted at creation: specs, ADRs, docs ([[adr-009-project-wiki-and-code-repos]]) |
| Contributors | Fresh membership: each actor is enrolled into the project with a project-scoped identity, role and grade; the same machine or person can contribute to several projects as separate members |
| Code repo | `<project>`, minted at creation; agents branch and open PRs, humans merge |
| Budget | Token and human-hour caps; cost per accepted outcome reported per project |
| Roadmap | Phases and epics (AB-69) |
| Blueprints used | Which [[solution-blueprints]] (and versions) it was started from |

## Data
Modelled in Firestore under `projects/{p}`: project document (repos, blueprint, workflow, policy, budget,
weight), members, roadmap phases, tickets with comments, plans and runs, events, decisions index, cost ledger
and metrics ([[firestore-data-model]]).

## Isolation rules
- A board token is scoped to one project and one role; claims, queues and events never cross projects.
- Context given to an agent comes only from its project's wiki plus explicitly shared pages.
- Projects can be archived; the archive keeps board, wiki and events for audit.

## Creating a project
`board project create NAME --from-blueprint web-static-free` (owner approves) → mints the wiki repo and code
repo from the blueprint's templates, creates the board partition, default column owners, the persistent actors
(scrum master, notifier) and starter tickets.

## Hub fit
One hub can host many project boards ([[network-topology]]), but each board is logically its own store and can
move to its own hub.

Today: the board is single-project (keys `AB-n`). Related: [[pm-board]] · [[wiki]] · [[actors]]
