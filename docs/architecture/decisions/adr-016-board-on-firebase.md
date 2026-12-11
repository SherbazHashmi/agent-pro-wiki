---
title: "ADR-016: Board on Firebase — rules for reads, functions for transitions"
aliases: [Firebase backend, Board on Firebase]
tags: [adr]
status: proposed
---

# ADR-016: Board on Firebase — rules for reads, functions for transitions

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**Context.** The board must move from SQLite on one Mac to persistent shared state that humans reach through the
web app behind SSO and that agents and humans can also call directly. Supersedes the store choice and the
"no client gets store credentials" rule of [[adr-008-state-behind-hub-controller]]: clients now talk to Firebase
directly, with their own identity, and the rules move into Firebase.

**Decision.**

```mermaid
flowchart TB
  subgraph Clients
    WEB[Web board<br/>Firebase Hosting, SSO sign-in]
    CLI[board CLI / scripts<br/>human or agent token]
    NODE[agentpro node software<br/>agent token]
    MCP[MCP server<br/>agent tools]
  end
  AUTH[Firebase Authentication<br/>humans: SSO · agents: custom tokens]
  subgraph Firebase
    FS[(Cloud Firestore<br/>board + registry)]
    FN[Cloud Functions<br/>claim · move · send-back · assign · enrol]
    RULES{{Security rules}}
  end
  Clients --> AUTH
  Clients -- reads, comments, plans --> RULES --> FS
  Clients -- state transitions --> FN --> FS
  FS -- realtime listeners --> Clients
```

1. **Firestore holds the board and the registry** ([[adr-015-persistent-stores]]). Wiki, code and blueprints stay in git.
2. **Every caller has a Firebase identity** (human or agent, [[adr-017-unified-identity]]); there are no shared keys.
3. **Two kinds of access:**
   - *Direct* (Firestore SDK/REST with the caller's ID token): reads of projects the caller is a member of,
     realtime listeners (replace the SSE stream), and simple writes the rules can fully check: comments,
     plans, status-memory updates, own notification preferences.
   - *Through functions* (HTTPS callable with the ID token): every state transition with invariants:
     claim (transaction: next by priority, rank, age; `claimed_by == null`), release, heartbeat/lease, move with
     reason and auto-assign, send-back, block/unblock, create ticket (numbering), membership, enrolment.
     Functions write the ticket and its event in one transaction.
4. **Rules deny direct writes** to status, assignee, claims, leases, events, members and registry documents.
   A rules test suite (emulator) is part of CI.
5. **The web app** is the existing board UI, built against Firestore, deployed to Firebase Hosting, with SSO
   sign-in in the app (the same token then authorises Firestore). An extra perimeter (e.g. an access proxy)
   is optional, not the identity source.
6. **The CLI and MCP server** call the same functions and Firestore APIs with the caller's token.

## Data model (sketch — full design in [[firestore-data-model]])
```
actors/{actorId}                kind, display name, sponsor, status (active/suspended), grade history
actors/{actorId}/nodes/{nodeId} public key, host, created, revoked
actors/{actorId}/inbox/{itemId} kind, project, ticket, from, summary, priority, createdAt, readAt   (ADR-020)
sessions/{actorId}              node, epoch, lease_until            (functions only)
projects/{p}                    key, counter, workflow, budgets, repos
projects/{p}/members/{actorId}  role, grade, persistent
projects/{p}/tickets/{n}        title, status, priority, rank, assignee, claim{by,epoch,lease_until}, depends_on, docs, …
projects/{p}/tickets/{n}/comments/{id}   author, body, created
projects/{p}/events/{id}        ticket, actor, node, epoch, kind, data, created   (append-only)
```

## Consequences
- **Hub changes meaning:** the shared-context hub is Firebase in the cloud, not a Mac on the tailnet; the
  hub-and-spoke topology still holds ([[network-topology]]). Tailscale stays for operations and for nodes that
  share local resources, but is no longer required to reach the board.
- **Persistent actors** (scrum master, notifier) run as functions, scheduled jobs or on a host, using an agent identity.
- **Cost:** Cloud Functions needs the pay-as-you-go plan; Firestore free quotas are daily, so heartbeats stay local ([[adr-019-local-heartbeat-remote-lease]]),
  batched and leases checked lazily (expired = `lease_until < now` at claim time) instead of written every few seconds.
- **Data location:** ticket content is stored in the chosen Google Cloud region.
- **Migration:** export SQLite → import into Firestore per project; the Python server is retired once the web
  app, CLI and node software use Firebase.

Related: [[pm-board]] · [[pickup-and-locking]] · [[adr-003-atomic-claim-lock]]
