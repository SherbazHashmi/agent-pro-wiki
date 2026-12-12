---
title: "DM-05 — Evidence and progress"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-05 — Evidence and progress
- verification_evidence(id PK,test_case_id FK,target_item_id FK,target_revision_id FK,test_revision_id FK,code_commit,environment,result pass/fail/error,observed_by/at,evidence_uri,digest); append only. Revision IDs must belong to their targets. Evidence link must refer to configured repo or authorised attachment, no arbitrary fetch.
- knowledge_events(id,actor,kind,subject refs,operation_id,before/after metadata,created_at) append-only; mutation and audit same transaction. Existing ticket events have ticket_id NOT NULL, keep them for ticket events.
- Scope is distinct active approved linked IDs. Drafts reported separately. Specification: approved required artefacts / identified required artefacts; report missing mandatory artefacts separately. Delivery: distinct Done tickets / approved planned tasks + directly linked legacy/operational tickets, count unreleased planned tasks outstanding; deduplicate by operation/ticket identity. Verification: approved verifiable targets with required test set passing at exact target/test revisions and selected code baseline / in-scope verifiable targets. Missing tests/evidence, newer failed results, open blocking defects or changed baseline mean not verified. Exact baseline conservative v1; later impact policy explicit. Empty denominator is unknown, not 100%.
- Show counts, blocked/unlinked work, stale coverage; aggregate unique IDs not averages. Independent QA later writes evidence and existing bug tickets with links; ticket QA remains.
