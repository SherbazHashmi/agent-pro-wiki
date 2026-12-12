---
title: "Flow: ideation to knowledge base"
tags: [architecture, flow, ideation]
status: proposed
updated: 2026-12-12
---

# Flow: ideation to knowledge base and backlog
1. Human starts conversation in compatible MCP client; agent retrieves focused project slice and trace.
2. Discuss and propose small requirement, journey, epic, architecture and story notes in existing wiki; assemble structured links and candidate tickets. No raw transcript required; recording requires consent if introduced.
3. Host validates draft, prepares wiki PR, pins candidate revisions and submits immutable proposal.
4. Human reviews, edits, rejects, parks or approves exact manifest; Git and database consistency checked. No build from unapproved scope.
5. Authorised release creates existing board backlog tickets once, with epic link, acceptance, grade, dependencies and explicit context manifest. Existing release/claim rules apply.
6. Build agent sees all applicable slice references, loads minimum sufficient pinned bodies and records evidence; existing QA/supervisor validate. New scope or contradiction returns as a proposal.
7. Progress shows specification, delivery, verification; future QA exploration uses same graph.
Related: [[ideation-agent]] · [data model](../design/ideation-data-model.md) · [[build-loop]].
