---
title: "DM-01 — Epics and tickets"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-01 — Epics and tickets
[IDE-BR-01](../../../business-requirements/ideation/epics.md).
- Add knowledge_items: id INTEGER PK, kind, title, lifecycle active/archived, lock_version, created_at/by, updated_at/by, approved_revision_id nullable (FK added in later migration or validated by service until then).
- Initially service only permits kind=epic; public key EP-<id>, qualified by project. Do not constrain kind to an epic-only SQL CHECK that requires a rebuild later.
- Add nullable tickets.epic_id FK to knowledge_items(id), indexed. One primary epic per ticket, many tickets per epic. Existing parent_id remains a ticket relation, not epic. Existing ticket types story/task/bug and all work/status/grade fields retain meaning. A grouping-only epic can have no wiki revision; it is not thereby approved scope.
- Create/rename/archive epic and link/unlink ticket; target must be active epic in same project. Archive preserves old links; no hard delete. Reject invalid target and stale writes. Only authorised project members can change grouping, preserve claimed work/lease and disallow scope changes while claimed unless authorised safe handoff. Grouping event uses existing ticket events, actor, old/new, reason. Epic changes use knowledge_events (id, actor, kind, subject IDs, data, timestamp).
- No automatic historical classification. Migrations repeat safely, run after legacy ticket rebuild, test fresh/populated boards and foreign_key_check. Expose null for ungrouped; epic grouping does not change claim or status transition. The companion [dependency model](dependencies.md) adds deterministic claim eligibility.
