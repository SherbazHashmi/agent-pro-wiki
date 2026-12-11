---
title: "ADR-018: Three planes — knowledge, control, compute"
aliases: [Planes, Knowledge plane, Control plane, Compute plane]
tags: [adr, architecture]
status: proposed
---

# ADR-018: Three planes — knowledge, control, compute

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**Context.** The architecture had grown into many components and stores. Two observations simplify it:
all shared state now lives in hosted services (board in Firebase, wiki and code on GitHub), and nodes only ever
call out to them. Nothing needs to reach a node, so the network no longer has to be private or peer-to-peer.

**Decision.** Describe and build Agent Pro as three planes.

```mermaid
flowchart TB
  subgraph K[Knowledge plane — what is known and what is being done]
    T[(Task state<br/>board · Firebase)]
    W[(Wiki<br/>per-project git repo)]
    C[(Code<br/>per-project git repo)]
    B[(Blueprints<br/>universal git repo)]
  end
  subgraph CT[Control plane — who may do what, and what happens next]
    ID[Identity<br/>humans SSO · agents keys]
    REG[Registry & memberships]
    POL[Rules & workflow<br/>claims · leases · fencing · budgets]
    DSP[Dispatch & persistent actors]
    OBS[Observability & audit]
  end
  subgraph CP[Compute plane — where work runs]
    N1[agentpro node<br/>macOS]
    N2[agentpro node<br/>Linux]
    N3[agentpro node<br/>Windows]
    M[Models<br/>local · hosted]
  end
  H[Humans<br/>web · CLI · Dashboard] --> CT
  CP -- outbound HTTPS only --> CT
  CT --> K
  CP -- git over HTTPS, PRs --> W
  CP -- git over HTTPS, PRs --> C
```

| Plane | Holds / does | Built on | Notes |
| --- | --- | --- | --- |
| **Knowledge** | Task state (board), wiki, code, blueprints | Firestore; GitHub repos | The shared context. Everything durable lives here. [[adr-015-persistent-stores]] |
| **Control** | Identity, registry and memberships, workflow rules (claims, leases, fencing, reasons), dispatch, budgets, governance, persistent actors, observability and audit | Firebase Auth, security rules, Cloud Functions, GitHub App | Decides who may act and what happens next; holds no work itself. [[adr-016-board-on-firebase]], [[adr-017-unified-identity]], [[authentication]] |
| **Compute** | Nodes running the `agentpro` software, which does three jobs: work with the board, use and contribute to the wiki, build code; plus models and host limits | `agentpro` node software; local and hosted models | Disposable and replaceable; owns nothing durable. [[node-agent]] |

**Why a separate control plane.** Knowledge is *data*; the rules that keep many independent actors from
colliding (one claim per ticket, one machine per identity, every move with a reason, budgets, who may join)
are not data and should not live in each node. Putting them in one plane means the knowledge plane stays plain
(tickets, Markdown, code) and the compute plane stays dumb and replaceable.

## Networking falls out of the planes
- Every node makes **outbound HTTPS** calls only: to the control plane (functions, Firestore) and to GitHub
  (git, PRs). No inbound ports, no VPN, no peer-to-peer links. Works behind any NAT or corporate proxy.
- **Tailscale is optional**, kept for operations (SSH to a host) and for nodes that share a local resource
  (e.g. a team GPU or MLX server). It is no longer part of the critical path. Supersedes the "all nodes on one
  tailnet" proposal in [[networking-tailscale]].
- The ngrok tunnel is retired once the web board runs on Firebase Hosting.

## Where existing pieces land
| Piece | Plane |
| --- | --- |
| Board tickets, comments, events · wiki repos · code repos · blueprints | Knowledge |
| Firebase Auth, rules, functions (claim, move, enrol, sessions) · registry · dispatcher · scrum master and notifier · GitHub App · audit, metrics | Control |
| `agentpro` daemon and CLI · worker loop · local models · Dashboard on each machine | Compute |
| Web board, CLI, MCP server | Interfaces to the control plane (and read access to knowledge) |

## Consequences
- The capability map, README and manifesto are organised by plane.
- Tickets about a private overlay (AB-58) and publishing the board on the tailnet (AB-76) drop to low
  priority / optional.
- Cross-cutting concerns (security, observability) are owned by the control plane, with signals from compute.

Related: [[network-topology]] · [[capability-map]]
