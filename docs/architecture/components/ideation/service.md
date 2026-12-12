---
title: "ARCH-IDE-01 — Host service and MCP"
tags: [architecture, component, ideation]
status: proposed
updated: 2026-12-12
---

# ARCH-IDE-01 — Host service and MCP
Extend host/board with small modules for schema/store, epic grouping, trace, revisions, proposals, context, release and progress. Existing project API + identity checks authoritative; board selects project database. Reuse project wiki/code settings. No host/runner cross-import; shared is HTTP client only.
Proposed API namespace /api/v1/projects/{slug}/knowledge (list/detail/trace/context/proposals/review/release/progress); epic API may follow existing board routing, explicit project in MCP. Use bounded pagination and validation. All mutations audit actor from authenticated caller. Require authenticated project scope for ideation writes; fail closed on legacy unsigned access. Agent/MCP can propose, cannot approve/release; only explicitly authorised human may approve. No arbitrary URL, path, shell or direct database access. Test revoked credential, cross-project and oversized request.
Optional local stdio MCP adapter calls host HTTP with scoped credential. No direct Git credentials or DB. Tools: list/search artefacts; get focused slice and trace; draft proposal/artefact/link/task; submit proposal; read progress/status. Review/release through host human UI/API, not model. Remote transport/client voice compatibility later, after auth/security review. No native chat/voice UI needed.
