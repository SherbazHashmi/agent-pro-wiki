---
title: "IDE-07 — Typed knowledge graph service"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-07 — Typed knowledge graph service
Extends: host/board/knowledge_store.py
Read: docs/architecture/build/ideation/ide-07.md

**Work:** build; **minimum grade:** silver; **priority:** high; **depends:** IDE-06, IDE-12.
**Requirement:** [slice](../../../business-requirements/ideation/traceability.md).
**Architecture / data:** [slice](../../design/ideation-data/knowledge.md).


## Contract
Implement project-local typed CRUD and trace queries, approved vs draft boundary, archive and reverse lookup.

## Acceptance
Reject bad edge type, cycles, primary epic contradiction and cross-project access; deduplicate reverse reads; no raw wiki body.
Focused test target (proposed): `host/board/tests/test_ideation_07.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
