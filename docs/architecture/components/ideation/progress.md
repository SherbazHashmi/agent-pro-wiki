---
title: "ARCH-IDE-04 — Progress and QA"
tags: [architecture, component, ideation]
status: proposed
updated: 2026-12-12
---

# ARCH-IDE-04 — Progress and QA
[BR-06](../../../business-requirements/ideation/progress.md) · [DM-05](../../design/ideation-data/evidence.md).
Existing project web UI: epic grouping/filter, ticket trace/context panel, product knowledge navigation, proposal review and progress. Use existing design tokens, mobile first, no native Dashboard rewrite. Host returns separate spec/delivery/verification counts, unknown denominators, stale evidence, blocked/unlinked and open defects. Compute deterministically, not with AI.
Keep existing QA agent at ticket stage; independent future QA Mode uses product journeys and tests against isolated environment, reports reproducible defects and evidence. No destructive testing against production, no auto-approval or duplicate tracker. Existing bug tickets link to relevant artefacts. Progress is not completion-by-commit-count.
