---
title: "DM-01B — Ticket dependencies"
tags: [architecture, data-model, ideation]
status: proposed
updated: 2026-12-12
---

# DM-01B — Ticket dependencies and claim eligibility
[Requirements](../../../business-requirements/ideation/epics.md) · [Epic model](epics.md).

- Existing per-project board.db: task_dependencies(ticket_id INTEGER FK tickets(id), requires_ticket_id INTEGER FK tickets(id), PRIMARY KEY(ticket_id,requires_ticket_id)), CHECK distinct IDs, reverse index on requires_ticket_id. Same-project only; no new status or queue.
- Ticket API exposes depends_on list of actual IDs, reverse dependents and derived unmet_dependencies; omitted leaves unchanged, [] clears. Validate unknown/self/cycle/malformed IDs in the same serialised SQLite write transaction as replacing edges and audit. Reject or consistently deduplicate duplicates. Failed mutation preserves original graph. Authorised human edits only; agents cannot clear gate. Reject ordinary changes on claimed work until safe handoff.
- Add correlated NOT EXISTS unfinished prerequisite (status != done) to Board._claimable, queue counts, SELECT and conditional claim UPDATE. All paths including reply priority and direct assignment use same predicate. Independent eligible work continues. Existing Backlog release, manual blocks, grade, needs, priority, assignment and leases remain. No AI or polling to compute eligibility.
- On reopen: direct unclaimed dependents ineligible immediately. Flag active or Done work and transitive impacts for review, do not silently discard/reopen work. Preserve existing lease/branch; recheck before automated stage advancement or merge; hold until prerequisites satisfied and affected work reviewed/replanned. External Git merge race is reconciled and surfaced, not auto-rolled back. Direct eligibility uses prerequisite Done; completed intermediates stay Done until human review.
- Web/CLI/API show epic, depends_on, dependents, unresolved prerequisite IDs/title/status, and manual block separately. Audit old/new IDs, actor and reason. Existing tickets null epic and empty deps. New routes use current authenticated project scope.
- Tests: linear and diamond graphs, cross-epic, invalid/self/cycle, concurrent edits and claim/reopen, invalid replacement rollback, priority replies and lease recovery, manual blocks, independent work, migration/restart, active/Done impact, existing regression suite.
