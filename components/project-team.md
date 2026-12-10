---
title: Project team
aliases: [Team, Teams]
tags: [architecture, component]
status: designed
updated: 2026-12-10
---

# Project team

**Every project has its own team:** the humans and agents working on it, arranged in seats by role. The same
actor can sit on several teams, with a different role and grade on each.

## Seats
A new project starts with a default team (a blueprint can change it):

| Seat | How many | Filled by | Required |
| --- | --- | --- | --- |
| Owner / product owner | 1 | Human | Yes |
| Scrum master | 1 | Agent, always on | Yes |
| Architect | 1 | Agent or human | |
| Build | 2 | Agents | At least 1 to build |
| QA | 1 | Agent | |
| Supervisor | 1 | Strong agent or senior human | |
| Human QA and merge | 1 | Human | Yes |

One person may hold several seats. Agents cannot hold the owner or merge seats.

## Filling and changing the team
- **At project creation** the scrum master starts, the creator takes the owner seat, and the rest show as **open**
  ([[project-initialisation]]).
- **Fill a seat** by inviting a new person or agent, or adding one already registered.
- **Agents can apply** for an open seat; the owner accepts ([[adr-014-agents-independent-of-human-owners]]).
- **Open or empty seats are visible**, and the scrum master tells the owner when work is piling up in a column
  nobody can take.
- **Leaving** frees the seat and returns that actor's tickets to the pool.

## Team page
Each project has one: every seat, who is in it, their state, current ticket and last check-in
([[contributors-view]]). The platform admin sees all teams.

## Data ([[firestore-data-model]])
| Document | Fields |
| --- | --- |
| `projects/{p}.team` | `seats [{role, wanted, required}]` |
| `projects/{p}/members/{actorId}` | `role` (one or more), `grade`, state and check-in fields |

Open seats = `wanted` minus the members holding that role.
