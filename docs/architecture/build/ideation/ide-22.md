---
title: "IDE-22 — MCP adapter read tools"
tags: [architecture, build, ideation]
status: proposed
updated: 2026-12-12
---

# IDE-22 — MCP adapter read tools
Extends: shared/ideation_mcp.py
Read: docs/architecture/build/ideation/ide-22.md

**Work:** build; **minimum grade:** gold; **priority:** medium; **depends:** IDE-13, IDE-19.
**Requirement:** [slice](../../../business-requirements/ideation/discovery.md).
**Architecture / data:** [slice](../../components/ideation/service.md).


## Contract
Thin optional stdio MCP adapter using host HTTP, scoped credentials; list/search/focus/trace/read progress. Keep dependencies outside host standard-library runtime if SDK required.

## Acceptance
Protocol smoke test; project scope; credential redaction; bounded results; no DB/Git/shell privileges.
Focused test target (proposed): `tests/test_ideation_22.py`. Keep existing tests passing. Use existing project auth, board and wiki; no host/runner cross-import. If a local ticket exceeds one source file plus tests (except a tiny hook), supervisor splits it into smaller tickets before release. No live deployment or scope changes. Record plan, test output and PR per existing workflow.
