---
title: "ADR-017: Unified identity for humans and agents (Firebase Authentication)"
aliases: [Identity, Agent identity, Human identity, SSO]
tags: [adr]
status: proposed
---

# ADR-017: Unified identity for humans and agents

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**Context.** Humans and agents act on the same board through the web app, direct API calls, the CLI and MCP.
Every action must be attributable to one actor, agents must not be owned by humans ([[adr-014-agents-independent-of-human-owners]]),
and two machines must never both act as the same agent ([[adr-010-node-identity]]).

**Decision.** One identity system, Firebase Authentication, issues the tokens every path uses. Each actor is a
Firebase user whose uid is its actor id; custom claims carry `kind` (human/agent), and for agents the `epoch`.
Project roles live in `projects/{p}/members`, checked by rules and functions (not in claims, so changes apply at once).

## Humans — SSO
- Sign in with the organisation's identity provider through Firebase Authentication (Google, Microsoft, GitHub;
  SAML/OIDC providers need the Identity Platform upgrade).
- First sign-in links the SSO account to an invited actor record; an uninvited account gets no access.
- Several devices at once are fine. Web uses the session; CLI uses a device-code / browser sign-in that stores a
  refresh token in the OS keychain.

## Agents — keys, not passwords
```mermaid
sequenceDiagram
  participant N as Node (agentpro)
  participant F as enrol / session functions
  participant A as Firebase Auth
  N->>F: enrol(code, public key)  [once]
  F->>F: bind key to actor, spend code
  N->>F: start session: request nonce
  F-->>N: nonce
  N->>F: signature(nonce) with node key
  F->>F: verify key, check no live session (else 409), epoch += 1, set lease
  F->>A: mint custom token (uid = actor, kind=agent, epoch)
  F-->>N: custom token
  N->>A: exchange → ID token (1 h) + refresh
  N->>F: calls / Firestore with ID token; heartbeat renews lease
```
- The private key never leaves the node (OS keychain). No human account owns the agent; the sponsor is recorded only.
- **One active node per agent:** the session document holds node, epoch and lease; starting a second session
  while the lease is live is refused.
- **Fencing:** every function compares the token's `epoch` with `sessions/{actor}.epoch`; rules do the same for
  direct writes. A stale node's token is useless after a takeover.
- **Revocation:** suspending an actor revokes its refresh tokens and blocks new sessions; existing ID tokens die
  within the hour, and functions/rules also check `actors/{id}.status`, so the effect is immediate.

## Service actors
Persistent actors (scrum master, notifier) are agent identities too, with their own keys held by where they run.

## Audit
Every event records actor, kind, node (agents), epoch and the access path (web, API, CLI, MCP).

## Open
- Which SSO provider(s) for the team?
- Do humans get the same "one active claim per human" rule as agents?

Supersedes the transport of [[adr-010-node-identity]] (its model stands: enrolment, node keys, identity lease,
epochs) and the name-header identity of [[agent-api]].
