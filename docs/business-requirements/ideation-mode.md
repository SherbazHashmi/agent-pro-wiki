---
title: "Ideation Mode — business requirements"
tags: [business-requirements, ideation]
status: proposed
updated: 2026-12-12
---

# Ideation Mode — business requirements
## Vision
One person can direct a persistent distributed engineering workforce by discussing product intent, refining requirements and approving a plan. The conversation becomes durable, structured, traceable knowledge and executable work. Ideation complements Build Mode and future independent QA Mode; it does not replace existing ticket QA.

## Requirement slices
This is the overview, not the prompt for every worker. Each stable requirement ID links to a standalone, small Markdown slice. The overview and its slices compose the full requirements document.
- [IDE-BR-01 — Epic organisation and dependencies](ideation/epics.md)
- [IDE-BR-02 — Product discovery and knowledge](ideation/discovery.md)
- [IDE-BR-03 — Traceability](ideation/traceability.md)
- [IDE-BR-04 — Context slices](ideation/context.md)
- [IDE-BR-05 — Approval and delivery](ideation/delivery.md)
- [IDE-BR-06 — Progress and QA](ideation/progress.md)

## Scope
Reuse the existing host, project board, GitHub wiki and GitHub code repository. Initial clients may be ChatGPT, Claude or other compatible MCP clients. Native voice UI, meeting recording, separate wiki, new orchestrator, Firestore migration and continuous exploratory QA runtime are not initial scope. Existing reliability, grade allocation and unsupervised merge validation remain foundational; no broad onboarding work is required.
## Delivery order
1. Epic linking and structured ticket dependencies together for current build tickets, including existing unclassified backlog. Host enforces dependency eligibility before claim.
2. Product knowledge data model in host SQLite and Git revision references.
3. Application logic, context manifests, approvals, progress and MCP.
4. Future QA exploration against the same knowledge graph.
Related: [architecture](../architecture/components/ideation-agent.md), [data model](../architecture/design/ideation-data-model.md), [delivery backlog](../architecture/build/ideation-backlog.md).
