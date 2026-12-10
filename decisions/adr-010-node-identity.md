---
title: "ADR-010: Node identity — enrol once, persist the key, one active node per agent member"
aliases: [Identity, Node identity, Fencing]
tags: [adr]
status: proposed (enrolment at platform level per ADR-012; implemented with Firebase custom tokens per ADR-017)
---

# ADR-010: Node identity — enrol once, persist the key, one active node per agent member

**Context.** Agents run on many machines that restart, move and disconnect. A node must be able to take on an
identity ("bob"), keep it across restarts, and be accepted to claim and change tickets, and two nodes must never
both act as bob. A name header (today) or a copied token cannot guarantee that.

## Terms
- **Member:** the logical actor on one project (bob, role build, grade silver); members are project-scoped ([[adr-011-project-is-the-unit]]). Owns claims, comments, grade history.
- **Node:** one running worker on one machine, with its own key pair. A member is *bound* to one node at a time.
- **Session:** a node's live, leased right to act as a member, with an **epoch** number.

## Decision
1. **Enrol once, with the platform** ([[adr-012-platform-and-project-layers]]); project access is a separate membership. The owner's invite carries a single-use, short-lived enrolment code for member bob. The node
   generates a key pair locally, sends the public key with the code; the hub controller binds bob → that public
   key and node id. The code is now spent; the private key never leaves the node.
2. **Persist.** The private key and node id live in the OS keychain (macOS Keychain, Linux secret service or a
   0600 file, Windows Credential Manager). After a restart the node proves possession of the key and is bob again;
   no new invite is needed.
3. **Authenticate every session.** Node → controller: challenge-response signed with the node key → a
   short-lived access token (minutes) bound to member, node id and epoch. Every API call carries it. Over the
   tailnet the controller can also check the request comes from the node's bound tailnet machine (defence in depth).
4. **One active node per agent member (identity lease).** Opening a session takes an exclusive lease on bob,
   renewed by heartbeat. A second node presenting bob's identity while the lease is live gets `409 identity in use`.
5. **Fencing by epoch.** Each new session for bob increments bob's epoch. Claims and writes record the epoch;
   any write carrying an older epoch is rejected. A node that was partitioned, then wakes up thinking it is
   still bob, cannot overwrite the new session's work.
6. **Takeover and moving machines.** If bob's lease has expired, a node holding bob's key may start a new
   session (new epoch; bob's open claims return to the pool or are re-claimed). Moving bob to a different
   machine (host) is a migration the agent initiates, accepted by the new host and checked by the platform: new key,
   epoch bump, old key revoked ([[adr-014-agents-independent-of-human-owners]]).
7. **Scaling is new members, not shared identities.** Three build workers are bob, bob-2 and bob-3 (created
   from a member template), each with its own key, grade history and claims.
8. **Humans differ.** Human members sign in with their tailnet identity (SSO) and may use several devices at
   once; agent-style exclusivity applies only to claims they hold.
9. **Accepted to act.** A valid session is necessary but not sufficient: role, project scope, grade and the
   claim lock decide what the member may do ([[pickup-and-locking]]). Revoking the member or key ends the session
   at the next token refresh.

```mermaid
sequenceDiagram
  participant N1 as Node A (bob)
  participant C as Hub controller
  participant N2 as Node B (copy of bob's key)
  N1->>C: enrol(code, pubkey) → bound
  N1->>C: challenge/response → session epoch 7, token
  N2->>C: challenge/response as bob
  C-->>N2: 409 identity in use (lease held by node A)
  Note over N1: network partition, lease expires
  N2->>C: challenge/response → session epoch 8
  N1->>C: move AB-5 (epoch 7)
  C-->>N1: 409 stale epoch, re-authenticate
```

## Audit
Every event records member, node id and epoch, so "which machine did this as bob?" is always answerable.

## Consequences
- Supersedes the name header (`X-Board-As`) for remote actors; local single-machine use can keep it behind a flag.
- Adopts the fencing token that [[adr-003-atomic-claim-lock]] deferred: claims carry the session epoch.
- Needs: keys table, sessions with leases, epoch column on claims/events, enrolment codes, revocation.

Related: [[onboarding-agent]] · [[setup-scripts]] · [[networking-tailscale]] · [[adr-008-state-behind-hub-controller]]
