---
title: Principles
tags: [architecture, foundations]
---

# Principles

1. **The board is state, not intelligence.** It stores and routes; it never "thinks". Models are replaceable
   workers. → [[adr-001-board-is-state]]
2. **Actors only talk through shared state.** No point-to-point agent calls; a move with a reason is the message.
   → [[adr-002-board-as-message-bus]]
3. **Same state, need-to-know context.** Humans and agents see one truth; each actor receives the context its
   work needs, not everything.
4. **Work from what is written.** Engineers build from spec, docs, ticket and explicit supervisor instructions;
   nothing lives only in an agent's memory. Every run records its context ([[SPEC#Run evidence (AB-63, absorbs AB-45)|SPEC › Run evidence]]).
5. **Plan before work.** A claim becomes work only after a visible plan
   ([[SPEC#Plan before work (applies to every agent)|SPEC › Plan before work]]).
6. **Optimise cost per accepted outcome**, not cost per call. → [[adr-004-cost-per-accepted-outcome]]
7. **Humans decide at the points that matter:** scope, spec challenges, final QA, merge.
8. **Health is outcomes**, not movement: accepted features, escaped defects, cost per feature ([[observability]]).
9. **Rules before models.** If a deterministic rule can decide, no model is called (scrum-master rules,
   routing, leases).
10. **Idempotent and replayable.** Every write can be retried safely; state can be rebuilt from events.

Sources: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md) · [[manifesto]]
