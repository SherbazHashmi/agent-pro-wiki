---
title: "ADR-002: Actors communicate only through the board"
tags: [adr]
status: accepted
---

# ADR-002: Actors communicate only through the board

**Context.** Agents on many machines, joining and leaving ad hoc.
**Decision.** No direct agent-to-agent calls. A ticket move with a reason is the message; the event stream is
the bus ([[SPEC#Architecture — decentralised, event-driven agents|SPEC › Architecture]]).
**Consequences.** Every exchange is visible and replayable; workers are simple; latency is bounded by the
stream, which is fine for build work. The board needs durable, idempotent writes (AB-56).
