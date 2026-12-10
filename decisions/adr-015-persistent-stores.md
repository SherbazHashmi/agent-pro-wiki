---
title: "ADR-015: Persistent stores — three per project, two at the platform"
aliases: [Stores, Persistent stores]
tags: [adr]
status: proposed
---

# ADR-015: Persistent stores — three per project, two at the platform

| Level | Store | Holds | Kind | Interfaced by |
| --- | --- | --- | --- | --- |
| Project | **Board** | Tickets, claims, comments, events, workflow, budgets, status | Cloud Firestore, rules for reads, functions for transitions ([[adr-016-board-on-firebase]]) | Humans: web board, Dashboard, chat · Agents: API, CLI, MCP |
| Project | **Wiki** | Specs, ADRs, docs, worklogs, call notes | Git repo `<project>-wiki` ([[adr-009-project-wiki-and-code-repos]]) | Humans: Obsidian, web view, PRs · Agents: query API, change PRs |
| Project | **Code** | Product source, tests, CI | Git repo `<project>` | Humans: review, merge · Agents: branches, PRs |
| Platform | **Blueprints** (universal) | Proven solutions: write-up, decisions, spec template, starter tickets, checks, wiki and code templates | Git repo `agentpro-blueprints`, versioned, curated ([[solution-blueprints]]) | Humans: curate, approve · Agents: search, propose candidates |
| Platform | **Registry** | Actors, node keys, sessions/epochs, hosts, the **agent ledger** and stats, governance actions ([[firestore-data-model]]) | Cloud Firestore, written by functions only ([[adr-016-board-on-firebase]]) | Platform controller only |

Not shared stores: each node's local state (keys in the keychain, host limits, workspaces, caches) and transient
state in the controllers (leases and heartbeats in memory, [[adr-008-state-behind-hub-controller]]).

**Rules.**
- Board and registry: every caller uses its own identity ([[adr-017-unified-identity]]); state transitions go through functions.
- The board stores references to wiki and code (paths, commit hashes), never their contents.
- Blueprints are copied into a project at creation and recorded with their version; projects never edit the
  universal store, they propose changes back to it.
- Each store has its own backup and restore ([[operations]]); git stores are backed up by their remotes plus mirrors.

Related: [[capability-map]]
