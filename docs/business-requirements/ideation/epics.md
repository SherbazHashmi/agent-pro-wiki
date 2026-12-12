---
title: "IDE-BR-01 — Epic organisation and dependencies"
tags: [business-requirements, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-BR-01 — Epic organisation and dependencies

As a product owner I can create epics and associate existing tickets directly, including operational work without a story. I can browse/filter by epic, inspect linked work and ungrouped work, and see simple ticket counts. Linking is reversible and audited; it does not alter claims, assignments, grades, status or existing parent relationships. An epic is not itself an executable ticket. Existing tickets continue unchanged.


As a product owner I can specify multiple same-project ticket prerequisites independently of epic grouping. Agents cannot claim unfinished dependent work; completing prerequisites restores eligibility under existing workflow rules. I can inspect dependencies, reverse dependents and blockers. Reject invalid or cyclic edges; preserve manual blocks. Reopened prerequisites make unstarted direct dependents ineligible and flag active/completed and transitive impact for review without silently discarding work. All edits authorised and audited.

[Requirements overview](../ideation-mode.md)
