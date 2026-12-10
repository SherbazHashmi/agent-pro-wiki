---
title: "Flow: project initialisation"
aliases: [Project init, New project]
tags: [architecture, flow]
---

# Flow: project initialisation

**Goal:** from "we want to build X" to a fresh project that registered actors can join and pick work from.

```mermaid
sequenceDiagram
  actor O as Owner
  participant AP as Agent Pro platform
  participant GH as Git host
  participant PB as New project board
  O->>AP: project init NAME --key WEB --blueprint web-static-free
  AP->>O: confirm: repos to create, owners, budget
  O->>AP: approve
  AP->>GH: mint NAME-wiki and NAME repos from blueprint templates (private)
  AP->>PB: create fresh board: workflow, column owners, numbering from 1
  AP->>PB: start persistent actors (scrum master, notifier)
  AP->>PB: starter tickets + links to wiki and code repos
  O->>AP: grant memberships (existing actors: role, grade) / invite new people
  AP-->>PB: members can now be dispatched work
```

## Steps
1. **Init request** (owner): name, ticket key, blueprint, git owner/org, budget, decision makers.
2. **Confirm** what will be created; creating repos is outward-facing, so it needs the owner's approval.
3. **Mint repos** from the blueprint's wiki and code templates ([[adr-009-project-wiki-and-code-repos]]).
4. **Fresh board** with workflow and numbering from 1 ([[adr-011-project-is-the-unit]]).
5. **Persistent actors** started for the project ([[adr-007-persistent-and-ad-hoc-actors]]).
6. **Starter tickets** from the blueprint; the first is usually "ideation / confirm the brief" ([[ideation-to-knowledge-base]]).
7. **Team:** the default seats are created; the creator takes the owner seat, the rest are open ([[project-team]]).
   **Memberships:** registered actors are added with a project role and grade; new humans and nodes first
   register with the platform ([[onboarding-human]], [[onboarding-agent]]).
8. **Ready when** the scrum master answers in the project chat and a member can be dispatched the first ticket.

CLI sketch: `agentpro project init`, `agentpro project add-member bob --role build --grade bronze`,
`agentpro project archive`.

Related: [[adr-012-platform-and-project-layers]] · [[projects]] · [[solution-blueprints]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `blueprints` | `projects/{p}`, `members`, `phases`, starter `tickets`; two git repos |
