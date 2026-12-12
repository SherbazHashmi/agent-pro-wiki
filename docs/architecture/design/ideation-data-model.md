---
title: "Ideation Mode — host data model"
tags: [architecture, design, ideation]
status: proposed
updated: 2026-12-12
---

# Ideation Mode — host data model
Proposed; follow [[host-and-runner]], not the older Firebase model. [Business requirements](../../business-requirements/ideation-mode.md).

## Sources of truth
- Existing project GitHub wiki: canonical Markdown requirements, journeys, story acceptance, architecture, ADRs, implementation design and test definitions. Small composable pages. Git holds content, not host approval state.
- Existing GitHub code repository: code, tests, commits and PRs.
- Existing host project `board.db`: IDs, graph, immutable revision pointers, approval/release state, tickets, evidence metadata and audit. No wiki page bodies.
- Existing `platform.db`: project registry, membership, identities, agent/model registry and repo configuration. No new registry or DB.
Project isolation is the per-project database returned by `project_boards.get(root, slug)`; external IDs are qualified by project slug.

## Model slices
- [DM-01 — Epics and existing tickets](ideation-data/epics.md)
- [DM-01B — Ticket dependencies](ideation-data/dependencies.md)
- [DM-02 — Knowledge entities and relationships](ideation-data/knowledge.md)
- [DM-03 — Revisions and ticket context manifest](ideation-data/context.md)
- [DM-04 — Proposals, approval and release](ideation-data/delivery.md)
- [DM-05 — Evidence and progress](ideation-data/evidence.md)

All tables live in board.db; use additive idempotent migrations, SQLite foreign keys, parameterised statements, project membership checks, optimistic versions, indexes and audit. New modules rather than large edits to db.py. Back up/restore with existing board. Design reviewed before migration; preserve old runner contract. No schema in runner DB.
