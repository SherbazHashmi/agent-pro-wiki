---
title: "ADR-001: The board is state, not intelligence"
tags: [adr]
status: accepted
---

# ADR-001: The board is state, not intelligence

**Context.** Orchestrator-agent designs put a model at the centre: expensive, opaque, a single point of failure.
**Decision.** The [[pm-board]] stores state and applies deterministic rules only. All intelligence lives in
replaceable actors ([[actor-runtime]]).
**Consequences.** Cheap and auditable routing; any model can be swapped; the board must be very reliable
([[operations]]). Coordination quality depends on good rules and written specs.
