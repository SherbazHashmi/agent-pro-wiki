---
title: "IDE-23 — MCP proposal tools and client smoke test [lead]"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-23 — MCP proposal tools and client smoke test [lead]
Extends: shared/ideation_mcp.py
Read: docs/architecture/build/ideation/ide-23.md

**Work:** build; **minimum grade:** gold; **priority:** medium; **depends:** IDE-16, IDE-17, IDE-22.
**Requirement:** [slice](../../../business-requirements/ideation/delivery.md).
**Architecture / data:** [slice](../../components/ideation/service.md).


## Contract
Add draft/propose/link/revise/submit operations only; document Claude Code local MCP setup and compatible clients, no claim of voice support. No approval/release tools.

## Acceptance
Tool schema validation; draft to submitted flow; agent cannot approve/dispatch; smoke test with compatible client or explicit limitation.
Focused test target (proposed): `tests/test_ideation_23.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
