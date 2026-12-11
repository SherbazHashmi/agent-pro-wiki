---
title: Capability map — what it takes to make swarming work
aliases: [Capability map, Swarm task map]
tags: [architecture, plan]
updated: 2026-12-10
---

# Capability map — what it takes to make swarming work

Organised by plane ([[adr-018-three-planes]]): **knowledge** = board, wiki, code, blueprints; **control** =
identity, persistent state rules, platform layer, governance, observability; **compute** = node software,
models, onboarding of machines, dashboards on each machine. Networking is outbound HTTPS; Tailscale is optional.

Stores: [[adr-015-persistent-stores]] (board, wiki, code per project; blueprints and registry at the platform).
Each capability lists its design and build tasks with their tickets. **New** = filed with this map.

## Foundations (swarm plumbing)
| Capability | Tasks | Tickets |
| --- | --- | --- |
| **Network** | Hub on the tailnet (tag, serve, host allowlist, policy file) · agent nodes join with tagged keys · guest tunnel | AB-76, AB-58, AB-53 |
| **Identity** | Unified identity on Firebase Auth: human SSO, agent custom tokens (ADR-017) · Enrolment codes, node keys, sessions, one active node per agent, epoch fencing · invites | AB-57, **AB-88 (new)** |
| **Persistent state** | Board on Firebase: Firestore model, security rules, functions for transitions, migration (ADR-016) · StateStore + hub controller (superseded) · claim lock, leases, stream · durability, idempotency, replay · backups/DR | AB-79, AB-72, AB-12, AB-11, AB-56, AB-67 |
| **Platform layer** | Registry, project initialiser, dispatcher · projects as units · persistent actors | AB-80, AB-74, AB-78 |
| **Compute** | Node software per OS · worker loop and local-model lock · model providers and cost metering · budgets | AB-81/82/83, AB-13, **AB-87 (new)**, AB-15 |
| **Onboarding** | join-human · join-agent (in node software) · calibration ticket | AB-77, AB-81/82/83 |
| **Dashboards on each machine** | Dashboard card for the node daemon (macOS) · Linux/Windows panel · Team view of nodes online | AB-81, AB-61, AB-7 |
| **Governance** | Suspend/revoke agents, host rights, conduct policy, audit (ADR-014) | **AB-89 (new)** |

## Board capability (humans and agents)
| Task | Tickets |
| --- | --- |
| Workflow v2: columns, owners, queues, send-back, reasons | AB-5, AB-10 |
| Order and dependencies: priority, rank, blocked work | AB-70, AB-17 |
| Plans and status memory | AB-22, AB-73 |
| Human interface: web board, filters, team page, ways of working, roadmap | AB-6, AB-7, AB-9, AB-69 |
| Conversational interface: scrum-master chat | AB-18, AB-14 |
| Agent interface: published API spec and an MCP server so any agent tool can use the board | **AB-84 (new)** |
| Notifications | AB-16, AB-71 |

## Wiki capability (humans and agents)
| Task | Tickets |
| --- | --- |
| Tickets link wiki pages; read-only rendering on the board | AB-8 |
| Run evidence pins the wiki commit read | AB-63 |
| Agent context query (search, fetch sections) and change proposals as PRs; human editing via Obsidian and web | **AB-85 (new)** |
| Ideation agent writes call outcomes | (concept; [[ideation-to-knowledge-base]]) |

## Code capability
| Task | Tickets |
| --- | --- |
| Repo minting from blueprint templates | AB-74 |
| Scoped repo access per project (GitHub App), PR creation, branch protection | **AB-86 (new)** |
| Merge queue, feature acceptance, release | AB-65, AB-66, AB-68 |

## Blueprint store
| Task | Tickets |
| --- | --- |
| Universal blueprint repo, lifecycle, revalidation, first blueprint (free static hosting) | AB-75 |

## Observability
| Task | Tickets |
| --- | --- |
| Agent status, run evidence, machine health | AB-73, AB-63, node software |
| Outcome metrics: accepted outcomes, escaped defects, cost per accepted outcome, per project | **AB-90 (new)** |

## Proof
| Task | Tickets |
| --- | --- |
| End-to-end swarm test: hub + nodes on macOS/Linux/Windows, two projects, failures injected (kill node, partition, duplicate identity) | **AB-91 (new)** |

## Build order (critical path)
0. **Board on Firebase with unified identity (AB-92):** data model and rules → transition functions → human SSO and agent sessions → web board on Hosting → migrate and retire the Python server. Replaces the hub-controller items in steps 2–3 below.
1. **Finish the core on one machine:** AB-5 → AB-72 claim lock → AB-12 leases → AB-11 stream → AB-73 status.
2. **One hub, reachable safely:** AB-76 hub on tailnet → AB-57 identity → AB-88 invites.
3. **Platform layer:** AB-79 StateStore → AB-80 registry/dispatcher → AB-74 projects (+ AB-86 repo access).
4. **Remote compute:** AB-81 macOS node software first (shared core), then AB-82 Linux, AB-83 Windows.
5. **Interfaces:** AB-84 API spec + MCP, AB-85 wiki service, AB-18 chat, AB-16 notifications.
6. **Prove it:** AB-91 swarm E2E test; then AB-90 outcome metrics, AB-75 blueprints, AB-89 governance.
