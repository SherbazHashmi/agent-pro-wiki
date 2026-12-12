---
title: "DM-04 — Proposals and release"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-04 — Proposals and release
- ideation_proposals(id PK,idempotency_key unique,state draft/submitted/approved/rejected/parked/conflict,author,created/updated,reviewed_by/at,reason,manifest_hash,wiki_base_sha,wiki_head_sha,PR ref,expected_versions). Draft ops may change; submitted manifest immutable.
- proposal_operations(proposal_id FK,sequence,operation_key,kind,target_ref,payload JSON), unique keys within proposal. Typed validated payloads include item/link/revision deltas, task title/description/acceptance/work/grade/priority and manifest refs; not wiki bodies. Allocate IDs on host; draft-local handles resolved transactionally.
- released_tasks(proposal_id,operation_key,ticket_id FK,manifest_hash,released_by/at), unique proposal+operation; idempotent retries.
- Reuse task_dependencies and deterministic claim gating introduced by IDE-01; see [DM-01B](dependencies.md). Do not create a second dependency table or scheduler. Release resolves proposal-local operation keys to actual ticket IDs, persists validated dependencies in the same transaction and uses the existing host gate.
Approval binds exact proposed ops and wiki revisions; human with project authority approves. GitHub and DB are separate transactions: verify commit/path/hash, expected versions, integrated Git candidate and approval; reconcile orphan PR/commit on retry; fail closed if unavailable, divergent or partial. Git merge alone never approves. Changed candidate bytes require new approval. Host transaction commits pointers, edges and audit; no partial approval. Approval is separate from dispatch.
Release creates current board tickets in Backlog with validated fields and manifest, once per key; compose Board.create_ticket transaction (currently commits internally) or equivalent safe transactional path. Explicit authorised release to claimable stage only after dependencies Done. Existing scheduler, role/grade, QA and merge controls unchanged. Never bypass security or mutate another project. Audit events written atomically.
