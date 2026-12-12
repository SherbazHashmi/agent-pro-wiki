---
title: "DM-03 — Revisions and ticket slices"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-03 — Revisions and ticket slices
[IDE-BR-04](../../../business-requirements/ideation/context.md).
- knowledge_revisions(id PK,item_id FK,revision_no unique per item,wiki_commit full SHA,wiki_path,heading nullable,sha256,created_at/by); immutable, repository implied by project wiki. approved_revision_id references exact row of same item. Git merge alone is not approval. Optional immutable wiki composition index is a normal Markdown page.
- One logical artefact may have multiple small slices: knowledge_revision_slices(id PK,revision_id FK,slice_key,role,path,heading nullable,sha256,position,required), unique revision+slice_key. Full revision manifest is immutable; every slice belongs to same registered repo and commit. Prefer one short Markdown page per slice; section anchors only when necessary. No page bodies in DB.
- Extend existing ticket model with context_manifest_id nullable (FK to ticket_context_manifests), and expose epic_id, knowledge_links and context_manifest through ticket read API, CLI and UI. Legacy tickets may have null. Manifest(id,ticket_id FK,version,hash,created_at/by,source_proposal_id nullable); entries(manifest_id,revision_slice_id,role,required,position), unique manifest+slice. Role: requirement, epic_architecture, journey, story_acceptance, implementation_design, task_contract, test_expectation, constraint. Existing ticket title/description/acceptance are the executable task contract and visible alongside manifest; optional wiki task build sheet is a task_contract slice. Manifest is immutable; current pointer changes only under authorised revision/handoff. Required roles depend on task type, not all tickets require journey/story. Each applicable key slice is listed, even if not eagerly loaded.
- Ticket exposes per-entry stable item/revision/slice ID, title, role, repo/path/heading, full commit, digest, required flag and resolution status. Existing links remain valid; grades.clean_links currently cannot express headings/commit, so do not overload it.
- Store per-run manifest hash, exact slices actually loaded, digests and code baseline in evidence/ticket events. Resolve by Git object at exact SHA, not current checkout; validate repo/path/anchor/hash. Explicit extra slice fetch must record the additional pinned revision. Missing mandatory content or over-budget slice must block/escalate or split, never truncate silently. No entire epic/doc in prompt; optional context paged and authorised.
