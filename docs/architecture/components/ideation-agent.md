---
title: Ideation agent
aliases: [Ideation Mode, Ideation]
tags: [architecture, component]
status: proposed
updated: 2026-12-12
---

# Ideation Mode — from intent to verified delivery

## Vision

Agent Pro should let a human act as product owner and architect for a persistent, distributed engineering workforce. A conversation about an idea should become durable, structured product knowledge, an agreed solution design and traceable engineering work that the existing Build Mode can execute.

Ideation Mode performs the product discovery, business analysis and specification work before build. It is not another coding agent or a replacement for the board. The aim is to reduce the human effort needed to turn intent into well-specified, independently executable work across projects.

## Operating model

- **Ideation Mode:** discover requirements, model user journeys, define epics, develop architecture and implementation specifications, and propose work for approval.
- **Build Mode:** existing board, workers, supervision and ticket-level QA; implement approved work, test and review it under the existing delivery rules.
- **QA Mode (future):** independently exercise the running product against user journeys, discover and reproduce defects, attach evidence and propose linked remediation work. This complements, not replaces, ticket-level QA.

All three modes share the same product knowledge and traceability model. Build and QA findings can propose changes to the knowledge base; they must not silently rewrite approved intent.

## Product knowledge model (conceptual)

| Entity | Responsibility |
| --- | --- |
| Product / project | Vision, objectives, boundaries and shared context |
| Epic | Coherent capability or business outcome, scope and solution architecture |
| User journey | End-to-end user experience, steps and expected outcomes; may span epics |
| User story | Functional or non-functional requirements, acceptance criteria and implementation-level design |
| Engineering task | Existing board ticket, executable scope, dependencies, required actor capability and delivery state |
| Architecture document / decision | Product- or epic-level design, constraints, interfaces and decisions; references story-level implementation detail |
| Test case / evidence | Verification of requirements, stories and end-to-end journeys |
| Defect | Observed failure, reproduction steps, severity, evidence and links to affected requirements and remediation tickets |

The wiki is the human-readable knowledge view, not a collection of disconnected Markdown pages. The structured model provides stable identifiers, explicit relationships, lifecycle states, history and approval metadata. Detailed narrative and diagrams may remain in versioned wiki documents linked from structured records; do not duplicate canonical facts.

Conceptual relationships (not a physical schema):

- A project owns epics, journeys and its knowledge records.
- An epic has stories, architecture references and engineering tasks.
- A journey can span multiple epics and reference multiple stories.
- A story can require multiple tasks; tasks may support multiple stories where necessary.
- Existing tasks must be linkable directly to an epic before the story layer exists. Operational tasks need not have a user story.
- Architecture and decisions constrain the relevant epics and stories.
- Tests verify acceptance criteria, stories or journeys; defects trace to affected entities and remediation tickets.
- Relationships must be navigable in both directions, with project isolation and stable identity.

## Interface and integration

Build an **Ideation MCP server** as an interchangeable client interface to Agent Pro's product knowledge services. The initial conversational clients may be ChatGPT, Claude or any compatible MCP client. A native voice/chat interface is not required for the MVP; external clients' voice and tool support may vary.

Expose narrowly scoped read, propose, link, revise and review operations through the service; do not allow clients to bypass board permissions, approval gates or write directly to storage. Reuse the existing project identity, board and wiki where practical. Authentication, project scope, validation, audit history and concurrent update handling belong to Agent Pro, not the model.

A human and ideation agent should be able to retrieve existing context, explore options, record decisions, draft an epic and architecture, derive stories and acceptance criteria, decompose implementation tasks, and submit the resulting plan for approval. Only authorised, approved work enters the executable backlog. The existing worker lifecycle remains authoritative for task execution.

## Traceability and progress

The system should answer, in both directions: why does this task exist, which requirements does it implement, what architectural constraints apply, and how do we know the outcome works?

Expose progress separately for specification/approval, implementation and verification at story, journey, epic and project levels. Derive progress from linked records and evidence; a closed ticket is not proof that a requirement works. Surface unlinked work, missing tests, blocked work, open defects and outdated evidence when approved requirements change. Define denominators and aggregation rules explicitly; avoid double counting shared tasks and show unknown/unassessed coverage.

## Delivery sequence

1. **First design ticket:** define the high-level product lifecycle data model, ownership, cardinalities, lifecycle and approval states, traceability, progress semantics and migration of existing board tickets. Review the logical design before selecting the physical schema or storage approach.
2. Implement epic identity and direct task-to-epic linking on the existing board; use an Ideation Mode epic to organise its own delivery.
3. Add architecture references, journeys, stories and their relationships; preserve existing task links and history.
4. Add structured proposal, revision and approval operations and approved story-to-ticket decomposition.
5. Expose the knowledge service through MCP and connect external conversational clients.
6. Add wiki navigation and progress/coverage views, with tests for linkage, authorisation, consistency and regression.
7. Extend verification evidence and defect traceability to support future QA Mode.

The order is proposed, not a mandate to create tickets or implement immediately. Keep build tickets small and follow the [build sheets](../build/README.md) and existing worker rules. Prioritise proving agent reliability, grade-based routing and unsupervised execution before substantial Ideation Mode implementation; the first data-model design and epic-linking work can establish its foundation.

## Acceptance of the capability

- A product owner can use a compatible conversational client to create and refine an epic, journeys, architecture and stories in the correct project.
- Proposed engineering work remains distinct from approved executable work, and workers receive enough context to implement approved tasks.
- A worker can trace a task back to its epic, relevant story, architecture and acceptance criteria; the owner can navigate from intent to implementation and evidence.
- Existing tickets continue working; links, revisions and approvals are auditable and protected from unauthorised mutation.
- Progress distinguishes specification, implementation and verification; incomplete or stale evidence is visible.
- The design accommodates independent QA discovery without changing the existing ticket-level QA and delivery contract.

## Boundaries and open decisions

No native conversational UI, automatic meeting recording, new execution engine or standalone autonomous QA runtime is required for the initial scope. Recording still requires participant consent if introduced. Physical schema, storage strategy, relationship cardinalities, exact progress formula, MCP transport and approval mechanisms are design decisions for the first architecture ticket. Preserve the existing board as the state of the work, the wiki as the state of knowledge, and current human merge/deployment authority until explicitly changed.

Related: [[ideation-to-knowledge-base]] · [[wiki]] · [[pm-board]] · [[projects]] · [[design-decisions]] · [[build-loop]] · [[manifesto]].
