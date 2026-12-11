---
title: Actor runtime
aliases: [Workers, Runtime]
tags: [architecture, component]
status: prototype (local-coder-queue); worker.py planned (AB-13)
---

# Actor runtime — workers and models

**Responsibility:** run an agent actor on some machine: wait for work, claim it, plan, run the model/tool,
report, move or send back.

## Shape
- One process per agent (`worker.py`), config `DIR/agents/<name>.json`
  ([[SPEC#Architecture — decentralised, event-driven agents|SPEC › Workers]]).
- Loop: wait on stream → claim ([[pickup-and-locking]]) → plan → run with heartbeat → comment → move with reason.
- Workers never talk to each other, only to the board ([[adr-002-board-as-message-bus]]).
- Local-model workers share an exclusive MLX lock (AB-36).
- The runner, not the model, publishes status ([[observability]], AB-73) and run evidence (AB-63).

## Today
`runner/agent/bin/local-coder-queue`: a queue of step files run by a local model, with a watchdog, test gate and
per-step rollback. It is the prototype the worker generalises.

## Cost tiers
Rules (free) → local model (free) → paid model only for supervision/review
([[build-loop#5. Hand over — escalation pathing|escalation pathing]], [[adr-004-cost-per-accepted-outcome]]).

Source: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/host/board/SPEC.md)

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `actors/{self}/inbox`, `tickets` | `runs`, ledger `run` entry, `costLedger` |
