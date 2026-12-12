---
title: "ARCH-IDE-03 — Approval and worker handoff"
tags: [architecture, component, ideation]
status: proposed
updated: 2026-12-12
---

# ARCH-IDE-03 — Approval and worker handoff
[DM-04](../../design/ideation-data/delivery.md). External conversational assistant explores scoped project context, proposes small artefact pages and links, creates a wiki branch/PR via host-authorised narrow writer, submits immutable manifest. Host checks Git candidate and expected versions. Human reviews exact scope, diffs, acceptance, task grade and dependencies. Changes invalidate prior approval; conflicts are explicit. No native conversational interface required.
Approval advances host baseline only after verified Git content, audit in same transaction. Release separately materialises idempotent board tickets in Backlog; no claimable work until authorised and dependencies satisfied. Existing ticket title/description/acceptance, work/grade, priority, links, status/rank and needs remain authoritative. Manifest extends ticket, not new work queue. Workers claim via existing flow; ticket QA and supervisor run as before, including configurable unsupervised merge. Unsupervised execution never grants scope approval.
A worker that finds contradictory/missing intent raises ticket evidence and proposal; do not silently change requirements or approved slice revision. Human can approve new baseline and replan affected work. Future QA may propose linked fixes. Git writes use isolated branch/worktree, no shared checkout writes, no secret data or automatic raw transcript retention. Git/DB failure reconciliation is explicit.

The proposal authoring API must accept one artefact slice at a time, typed metadata and links, then generate/update the overview index from those references. Validate slice size, title/ID, dependencies, required sections and graph completeness before submission. A submitted manifest enumerates all constituent slice revisions; approvals cover that manifest, not just the overview Markdown. Reuse existing wiki PR flow; no hidden second document store.
