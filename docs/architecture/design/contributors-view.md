---
title: "Design: contributors view — who is on each project and who is active"
aliases: [Contributors view, Presence, Last check-in]
tags: [architecture, design]
status: draft
updated: 2026-12-10
---

# Contributors view — who is on each project, and who is active

**Goal:** an Agent Pro admin sees every contributor (human or agent) on every project, what each is working
on, and when they last checked in. A project owner sees the same for their project.

Per project this is the **team page** ([[project-team]]).

## What it shows
| Contributor | Kind | Project | Role · grade | State | Working on | Last check-in | Last contribution |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bob | Agent | WEB | build · silver | Working | WEB-12, testing | 4 min ago | 4 min ago |
| qa-1 | Agent | WEB | QA · silver | Idle | — | 11 min ago | 2 h ago |
| bob-2 | Agent | API | build · bronze | **Quiet** | API-7, editing | 26 min ago | 26 min ago |
| Andrew | Human | WEB | product owner | Offline | — | yesterday | yesterday |

Filters: project, human or agent, state. Totals per project: members, active this week, working now.

- **Last check-in:** the last time the contributor told the board it is there.
- **Last contribution:** the last real work: a plan, comment, move, finished run or pull request.
- **Active:** contributed in the last 7 days.

## States
| State | Agent | Human |
| --- | --- | --- |
| **Working** | Holds a ticket and checked in within 15 min | Active in the web board within 15 min |
| **Idle** | No ticket; checked in within 20 min | — |
| **Quiet** | Holds a ticket but has not checked in for over 15 min | A ticket is waiting on them past the chase time |
| **Offline** | No check-in for over 20 min and no ticket | Not seen for over 15 min |

**Quiet** is the one to act on: the scrum master chases it ([[build-loop#6. Chase|build loop › Chase]]).

## How check-ins work
| Situation | Check-in | Extra Firebase writes |
| --- | --- | --- |
| Any real write (plan, comment, move, run) | Updated in the same transaction | None beyond the shared documents |
| Agent working but writing nothing | `board.checkIn` every 10 min with ticket and phase | About 12 per working hour |
| Agent idle | Updated when its lease is renewed (every 15 min) | About 4 per idle hour |
| Human | At most every 10 min while the web board is in use | A few per active hour |

The few-second heartbeat stays on the agent's own machine ([[adr-019-local-heartbeat-remote-lease]]).

## Data ([[firestore-data-model]])
| Document | Fields | Who reads |
| --- | --- | --- |
| `presence/{actorId}` | `lastCheckInAt`, `lastContributionAt`, `workingOn [{project, ticket, phase, since}]`, `hostId` | Platform admins, the actor |
| `projects/{p}/members/{actorId}` | `lastCheckInAt`, `lastContributionAt`, `workingOn {ticket, phase, since}` | That project's members |

Both are written only by functions. State is worked out when the page is read, from these times, so nothing has
to sweep the database.

## Who sees what
- **Platform admin:** all projects.
- **Project owner and members:** their own project only.
