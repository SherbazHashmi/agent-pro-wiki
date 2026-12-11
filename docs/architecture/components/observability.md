---
title: Observability
tags: [architecture, component]
status: designed
updated: 2026-12-10
---

# Observability

All of it is read without interrupting anyone.

| Layer | Question | Source ([[firestore-data-model]]) |
| --- | --- | --- |
| Task | Where is each ticket, who is it waiting on? | `tickets` (`status`, `claim`, `waitingOn`), `events` |
| Agent | What is it doing now? | Locally: `agentpro status`. On the board: phase changes in `runs.phaseHistory` |
| Machine | Is the host healthy? | The machine itself (CLI, Dashboard); not written to Firebase |
| Outcome | Is the team delivering? | `metrics`, `costLedger`, each actor's ledger and `stats` |

## Contributors
Admins and project owners see who is on each project, what they are working on and their last check-in
([[contributors-view]]).

## Agent status
The agent's machine watches it every few seconds and publishes only phase changes
(planning → editing → testing → committing → done/failed) ([[adr-019-local-heartbeat-remote-lease]]). A stall is
detected on the machine and posted once.

## Run evidence
Each run records the model, prompt and tool versions, wiki and code commits, tokens, minutes, cost and result.

## Outcome measures
Accepted outcomes, escaped defects, cost per accepted outcome, idea-to-accepted time, severity-adjusted rework
([[adr-004-cost-per-accepted-outcome]], AB-90).

Related: [[notifications]] · [[manifesto]]
