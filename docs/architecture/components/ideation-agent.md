---
title: "Ideation agent"
aliases: [Ideation Mode, Ideation]
tags: [architecture, component, ideation]
status: proposed
updated: 2026-12-12
---

# Ideation Mode — from intent to verified delivery
**Proposed.** [Business requirements](../../business-requirements/ideation-mode.md) · [Host data model](../design/ideation-data-model.md). Supersedes prior meeting-transcription concept, not [[host-and-runner]].

## Architecture map
```mermaid
flowchart LR
 C[ChatGPT / Claude / MCP client] --> M[Thin MCP adapter]
 U[Existing host web UI] --> H[Host knowledge service]
 M --> H
 H --> D[(Project board.db)]
 H --> W[(Existing GitHub wiki)]
 H --> B[Existing board backlog and queues]
 B --> R[Existing runners]
 R --> G[(Existing GitHub code repo)]
 R --> W
 Q[Future exploratory QA] -. evidence and defects .-> H
```
Knowledge plane: current wiki/code repos and host DB. Control plane: deterministic host services with project scope, approval, traceability and progress. Compute plane: existing independent runners, roles, grade routing, claims, worktrees, QA, supervisors and escalation. No second wiki, database service, orchestrator or native voice UI.

## Composable architecture slices
- [ARCH-IDE-01 — Service and MCP boundaries](ideation/service.md)
- [ARCH-IDE-02 — Context composition and ticket visibility](ideation/context.md)
- [ARCH-IDE-03 — Approval and worker handoff](ideation/handoff.md)
- [ARCH-IDE-04 — Progress and QA integration](ideation/progress.md)

These pages compose the full architecture. Every build sheet links only its required slices. Humans can navigate the whole document via the index. The first increment combines epic-to-ticket linking with structured dependencies enforced by the existing host claim gate; then the data model, then app logic. See [delivery backlog](../build/ideation-backlog.md). Existing ticket QA remains; future QA Mode independently exercises product journeys. Do not change human merge/deploy policies.
