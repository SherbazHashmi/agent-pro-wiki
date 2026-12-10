---
title: "ADR-004: Optimise cost per accepted outcome"
tags: [adr]
status: accepted
---

# ADR-004: Optimise cost per accepted outcome

**Context.** Cheapest-per-call routing can cost more overall through bounces and rework.
**Decision.** Record human hours and agent tokens per ticket; measure cost per feature the product owner
accepts; route by grade history ([[actors]], [[build-loop#5. Hand over — escalation pathing|escalation pathing]]).
**Consequences.** Needs run evidence and cost capture on every run ([[observability]]); grades become data.
