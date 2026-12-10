---
title: "ADR-011: A project is a fresh, self-contained unit"
aliases: [Project isolation, Fresh project]
tags: [adr]
status: accepted
---

# ADR-011: A project is a fresh, self-contained unit

**Decision.** Every project starts fresh with its own four parts, and shares none of them with other projects:

| Part | Fresh means |
| --- | --- |
| **Board** | Its own state, event log, ticket numbering from 1 (`<KEY>-1`), workflow and column owners, persistent actors |
| **Wiki** | Its own `<project>-wiki` repo ([[adr-009-project-wiki-and-code-repos]]) |
| **Code base** | Its own `<project>` repo |
| **Contributors** | Its own members: platform-registered actors granted a membership with a project role and grade ([[adr-012-platform-and-project-layers]]) |

**What may be shared across projects:** the hub machine that hosts the boards ([[network-topology]]), solution
blueprints, which are *copied* into a project at creation ([[solution-blueprints]]), and the person or machine
behind an actor. Identity is registered once at the platform; bob's role, grade and claims are separate in each project.

**Grades.** A contributor's grade is calibrated per project. Track records from other projects can inform the
starting grade (owner's choice) but never carry permissions across.

**Consequences.**
- No cross-project leakage of context, claims, tokens or history; archiving or exporting a project is
  self-contained (board events + two repos).
- One hub may host many boards, but each board is logically its own store; it can be moved to its own hub.
- Cross-project work (a shared library) is done by linking tickets between projects, not by sharing a board.

Related: [[projects]] · [[adr-008-state-behind-hub-controller]]
