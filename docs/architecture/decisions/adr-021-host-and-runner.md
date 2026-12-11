---
title: "ADR-021: Host and runner, on SQLite for now"
aliases: [Host and runner decision]
tags: [adr]
status: accepted
updated: 2026-12-11
---

# ADR-021: Host and runner, on SQLite for now

**Context.** One repo mixed the board, the agents and the desktop app, and the design assumed Firebase. sherbaz wants
other people's machines to join soon.

**Decision.** Split the repo into `host/` and `runner/`, as in [[host-and-runner]]. The host is one Mac with SQLite.
Runners reach it over Tailscale.

**Why not Firebase first** (sherbaz, 2026-12-11): a tightly coupled Tailscale setup is more feasible for a first pass,
and there may be a lot of stored data that isn't worth paying a cloud for. Distributed on Firebase can come later.

| Earlier decision | Now |
| --- | --- |
| Board on Firebase ([[adr-016-board-on-firebase]], [[firestore-data-model]], [[authentication]]) | SQLite on the host. Firebase waits |
| Tailscale optional ([[adr-018-three-planes]], [[node-agent]]) | The way runners reach the host |
| Google sign-in ([[adr-017-unified-identity]]) | GitHub sign-in |
| Grade comes from results ([[actors]]) | Chosen when the agent is installed |
| The host machine's owner doesn't steer the agent ([[adr-013-agent-decides-operator-overrides]], [[adr-014-agents-independent-of-human-owners]]) | They can reorder its tickets, switch its model and turn it off |
| `agentpro` as one Rust program ([[node-agent]]) | Python for the CLI and worker, with today's Dashboard app |

**Words.** "Host" now means the machine running the board. Older pages also use it for whoever provides an agent's
machine; that is the runner's owner.

**Consequences.** The host is a single point of failure, so backups matter (AB-54, AB-67). Firebase tickets stay in
the backlog.
