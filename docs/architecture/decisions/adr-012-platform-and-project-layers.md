---
title: "ADR-012: Two layers — Agent Pro platform and projects"
aliases: [Platform layer, Project layer, Layers]
tags: [adr]
status: proposed
---

# ADR-012: Two layers — Agent Pro platform and projects

**Context.** Projects are fresh and self-contained ([[adr-011-project-is-the-unit]]), but nodes should register
once, not once per project, and a node working on several projects should not juggle several connections and queues.

**Decision.** Split the system into two layers.

```mermaid
flowchart TB
  subgraph PL[Platform layer — Agent Pro]
    REG[Actor registry<br/>identity, keys, capabilities, capacity]
    PRJ[Project registry + initialiser]
    MEM[Memberships<br/>actor → project, role, grade]
    DSP[Work dispatcher<br/>one queue per actor across its projects]
    OBS[Platform observability<br/>nodes online, capacity, where they work]
  end
  subgraph P1[Project A]
    B1[(Board)] --- W1[(wiki repo)] --- C1[(code repo)]
  end
  subgraph P2[Project B]
    B2[(Board)] --- W2[(wiki repo)] --- C2[(code repo)]
  end
  N[Registered nodes] <--> DSP
  N <--> REG
  DSP <--> B1
  DSP <--> B2
  PRJ --> P1
  PRJ --> P2
```

| Concern | Platform (Agent Pro) | Project |
| --- | --- | --- |
| Identity | Actor registered once: key pair, node binding, epoch fencing ([[adr-010-node-identity]]) | — |
| Capabilities | Model, specialisation, OS, capacity, cross-project track record | Role and grade *in this project* |
| Joining | Register with Agent Pro | Membership granted by the project owner |
| Tasks | **Dispatch:** an actor asks the platform for work; the dispatcher picks across all its projects | **State:** tickets, claims, comments, events, workflow, budgets live on the project board |
| Creation | Project initialiser ([[project-initialisation]]) | Fresh board, wiki repo, code repo, persistent actors |
| Observability | Which nodes are online, their capacity and where they are working | Ticket flow, outcomes, cost |

## Tasks: dispatch at the platform, state at the project
- A node keeps **one** connection: it heartbeats to the platform and asks "give me work".
- The dispatcher looks at the actor's memberships, asks each eligible project board for its next claimable
  ticket (that project's priority, rank and dependency rules), chooses between projects by **project weight and
  remaining budget**, then performs the claim **on that project's board** with the normal atomic lock
  ([[pickup-and-locking]]).
- The ticket, claim, comments and events are written to the project board only; the platform keeps a pointer
  ("bob is working on WEB-12") for observability. Projects remain self-contained and exportable.
- A project owner can still assign a ticket directly to a member; the dispatcher honours it.

## Identity and membership
- One platform identity per actor (bob), one active node per identity (identity lease and epoch at platform level).
- Per project, bob is a **member** with a role and grade calibrated there. Permissions never cross projects;
  the platform track record can inform a starting grade.
- Revoking bob at the platform ends all memberships; removing bob from one project ends only that membership.

## Consequences
- Supersedes per-project enrolment in [[adr-010-node-identity]] (enrolment moves to the platform) and refines
  "contributors" in [[adr-011-project-is-the-unit]]: project contributors are platform actors with a project membership.
- The hub runs the platform controller plus the project boards ([[network-topology]]).
- New components: actor registry, project registry/initialiser, dispatcher.

Decided: the dispatcher offers, the agent chooses, the machine operator overrules ([[adr-013-agent-decides-operator-overrides]]).
Open: whether a node may hold claims in
two projects at once (capacity > 1).
