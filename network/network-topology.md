---
title: Network topology — hub and spoke
aliases: [Topology, Hub and spoke]
tags: [architecture, network]
status: draft
---

# Network topology — hub and spoke

> **Update ([[adr-016-board-on-firebase]], [[adr-018-three-planes]]):** spokes reach the hub over outbound HTTPS only; the hub's shared state moves to Firebase in the cloud. The
> topology is unchanged (actors connect only to the hub, never to each other); the tailnet is no longer needed
> to reach the board.

**The hub is context; the spokes are actors.** Every human and agent connects to one hub that holds the shared
state (board, wiki, event stream). Spokes never connect to each other.

```mermaid
flowchart TB
  subgraph HUB[Hub: shared context]
    B[(PM board<br/>tickets, queues, claims, events)]
    W[(Wiki<br/>specs, ADRs, docs)]
    S[Event stream]
    B --- S
    B --- W
  end
  H1[Human: Dashboard app] <--> HUB
  H2[Human: web board] <--> HUB
  A1[Agent: local model, Mac] <--> HUB
  A2[Agent: Linux box] <--> HUB
  A3[Agent: Windows box] <--> HUB
  A4[Supervisor: hosted model] <--> HUB
  H1 x-.-x A1
```

## Why hub and spoke
| Property | How the topology gives it |
| --- | --- |
| One truth | All state lives at the hub; spokes cache nothing authoritative |
| Ad-hoc membership | Adding a spoke changes nothing for other spokes ([[adr-002-board-as-message-bus]]) |
| Least privilege | Spokes can reach only the hub's API port, not each other's machines |
| Observability | Every exchange passes the hub, so it is logged and replayable |
| Simple networking | N spokes need N links, not N² |

## Hub
- Runs the **platform controller** (actor registry, project registry, dispatcher) and the project boards
  ([[adr-012-platform-and-project-layers]]).
- **Hub controller** is the only door to the shared state; the store behind it is SQLite on the hub or
  Firestore ([[adr-008-state-behind-hub-controller]]). Spokes never touch the store directly.
- Runs the board server, wiki store and stream, bound to localhost and published on the tailnet only
  ([[networking-tailscale]]).
- Holds **no agent logic**: compute stays on the spokes ([[adr-001-board-is-state]]).
- Single point of failure → backups, tested restore, warm replica ([[operations]], AB-67).

## Persistent actors live at the hub
The scrum master, notifier and on-call ideation agent run on or beside the hub as supervised services, so the
project always has someone to talk to even when no spoke is online ([[adr-007-persistent-and-ad-hoc-actors]]).
Ad-hoc development actors are the spokes.

## Spokes
| Spoke | Connects as | Talks over |
| --- | --- | --- |
| Human (Dashboard app / browser) | Tailnet user identity | HTTPS to the board UI + API |
| Agent worker | Tagged tailnet node + board token | HTTPS API + event stream |
| Guest human without Tailscale | Basic-auth tunnel | HTTPS via ngrok ([[adr-005-public-access-basic-auth]]) |

## Spoke behaviour when the hub is unreachable
Workers back off and retry; their leases may expire and tickets requeue; work in progress stays on the spoke's
branch and resumes from the last event seen ([[pickup-and-locking]]).

## Later
- **Multi-project:** one hub can host many fresh project boards, each its own store and membership; a busy
  project moves to its own hub ([[adr-011-project-is-the-unit]]).
- **Federation:** hubs exchanging tickets with each other, still never spoke-to-spoke.

Related: [[networking-tailscale]] · [[setup-scripts]] · [[manifesto#Decentralised, ad-hoc teams|manifesto › Decentralised teams]]
