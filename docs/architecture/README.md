---
title: Architecture — index
aliases: [Architecture, Index, MOC]
tags: [architecture, moc]
status: draft
updated: 2026-12-10
---

# Agentic development model — architecture

Modular design for **Agent Pro**, the platform described in the [[manifesto]]: humans and agents (actors) build software
together on shared state, through a lifecycle, with intelligence allocated by cost and risk.
Each module below is one note. The implementation contract lives in [[SPEC]]
([SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/host/board/SPEC.md)); these notes explain *why* and *how the parts fit*, and link to the
exact SPEC section for *what*.

> **Obsidian:** open this wiki's root folder as the vault. SPEC.md lives in the code repo, so use the plain
> links to it; `[[SPEC]]` doesn't open here.

![The swarm](assets/swarm-circle.svg)

> **Start with [[host-and-runner]]**: what Agent Pro is now. It wins where an older page disagrees.

## Planes
Agent Pro is three planes ([[adr-018-three-planes]]):
- **Knowledge plane:** task state (board), wiki, code, blueprints.
- **Control plane:** identity, registry, workflow rules, dispatch, persistent actors, observability.
- **Compute plane:** nodes running agents and models, reaching everything over outbound HTTPS.

## Map (components)

```mermaid
flowchart TB
  A[Actors: human or machine] --> D1[Dashboard app + web]
  A --> D2[Agent API + CLI]
  A --> I[Ideation agent]
  D1 --> B[(PM board: state of the work)]
  D2 --> B
  I --> B
  I --> W[(Wiki: state of the knowledge)]
  D1 --> W
  D2 --> W
  B <--> W
  B <--> R[Actor runtime: workers + models]
  B --> O[Observability]
  R --> O
  B --> N[Notification loop]
```

## Plan
- [Ideation Mode requirements](../business-requirements/ideation-mode.md) · [delivery backlog](build/ideation-backlog.md)
- [Build sheets](build/README.md) — one short page per upcoming feature; what the build agent reads
- [[capability-map]] — what it takes to make swarming work, tasks and tickets, build order

## Foundations
- [[principles]] — the rules every module follows
- [[actors]] — roles, grades, cost, calibration
- [[glossary]]

## Components
| Module | One line | State |
| --- | --- | --- |
| [[pm-board]] | Tickets, queues, claims, events: the state of the work | Built, v2 in build (AB-5) |
| [[project-team]] | Each project's team: seats by role, open seats, team page | Designed |
| [[projects]] | Separate products: board, wiki, team, repos, budget | Proposed |
| [[solution-blueprints]] | Library of proven solutions projects start from | Proposed |
| [[wiki]] | Specs, decisions, docs: the state of the knowledge | Planned (AB-8) |
| [[agent-api]] | The agent door: HTTP API, `board` CLI, API spec | Built (v1), v2 in build |
| [[dashboard-app]] | The human door: desktop app, web board, local service control | Built |
| [[node-agent]] | `agentpro` daemon + CLI on every machine: identity, network, projects, work, heartbeat, observability | Proposed |
| [[actor-runtime]] | Workers and models on any machine | Prototype (`local-coder-queue`), worker planned (AB-13) |
| [[ideation-agent]] | Structured product knowledge, traceability, bounded context and MCP | Proposed |
| [[observability]] | Task flow, agent status, machine health, outcome metrics | Partial (AB-73 planned) |
| [[notifications]] | Reaching humans when they are needed | macOS only; channels pending (AB-71) |
| [[network-access]] | Tunnel for people, overlay for machines, identity | Tunnel built (AB-53) |

## Layers
Two layers: the **Agent Pro platform** (actor registry, identity, project registry and initialiser, work
dispatcher) and **projects** (fresh board, wiki repo, code repo, members). → [[adr-012-platform-and-project-layers]]

## Flows
- [[project-initialisation]] — init a fresh project from a blueprint
- [[onboarding-human]] — invite → Tailscale → Dashboard → first comment
- [[onboarding-agent]] — network, communication and Dashboard layers; probation; leaving
- [[ideation-to-knowledge-base]] — conversation → structured wiki slices → approved backlog
- [[design-decisions]] — agents prepare, named humans decide, ADR recorded
- [[build-loop]] — claim, query context, plan, build, feedback, escalation pathing
- Supporting: [[sdlc-workflow]] · [[pickup-and-locking]]

## Network
- [[network-topology]] — hub (shared context) and spokes (actors)
- [[networking-tailscale]] — the tailnet, tags, ACLs, publishing the board
- [[setup-scripts]] — hub-setup, join-human, join-agent

## Design documents
- [Ideation host data model](design/ideation-data-model.md) — SQLite graph, revision and ticket context manifest
- [[design-system]] — how every screen looks: tokens, type, components, mobile-first rules (every UI build reads it)
- [[ui-audit]] — where the board and Dashboard stood against it, and what's next
- [[authentication]] — human SSO (React web) and agent keys (CLI) for the Firebase board
- [[firestore-data-model]] — registry, agent ledger, project model, board in Firestore
- [[contributors-view]] — admin view of who is on each project, what they are doing, last check-in

## Operations
- [[operations]] — backups, DR, merge queue, feature acceptance, release, roadmap

## Decisions
- [[adr-001-board-is-state]]
- [[adr-002-board-as-message-bus]]
- [[adr-003-atomic-claim-lock]]
- [[adr-004-cost-per-accepted-outcome]]
- [[adr-005-public-access-basic-auth]]
- [[adr-006-notification-channels]] (open)
- [[adr-007-persistent-and-ad-hoc-actors]]
- [[adr-008-state-behind-hub-controller]] (proposed)
- [[adr-009-project-wiki-and-code-repos]]
- [[adr-010-node-identity]] (proposed)
- [[adr-011-project-is-the-unit]]
- [[adr-012-platform-and-project-layers]] (proposed)
- [[adr-013-agent-decides-operator-overrides]] (operator wording superseded by ADR-014)
- [[adr-014-agents-independent-of-human-owners]] (proposed)
- [[adr-015-persistent-stores]] (proposed)
- [[adr-016-board-on-firebase]] (proposed; supersedes ADR-008's store and access rule)
- [[adr-017-unified-identity]] (proposed)
- [[adr-018-three-planes]] (proposed)
- [[adr-019-local-heartbeat-remote-lease]] (proposed)
- [[adr-020-actor-inbox]] (proposed)
- [[adr-021-host-and-runner]]
