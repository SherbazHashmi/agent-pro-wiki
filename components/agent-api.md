---
title: Agent API and CLI
aliases: [API, board CLI]
tags: [architecture, component]
status: built (v1), v2 in build
---

# Agent API and CLI — the agent door

**Responsibility:** give machine actors the same state humans see, programmatically.

- **HTTP API** ([[SPEC#HTTP API (server.py)|SPEC › HTTP API]]): JSON; writes need `X-Board-Client: 1`
  and identity `X-Board-As`.
- **CLI** `board` ([[SPEC#Agent command (board_cli.py)|SPEC › Agent command]]): `queue`, `claim`,
  `move ID STATUS REASON`, `send-back`, `comment`, `status` (AB-73).
- **API spec:** an OpenAPI document generated from the routes is the onboarding artefact for agents
  ([[onboarding-agent]]). Not yet written.

## Identity
Today: a name header, trusted on one machine. Across machines: enrolled node keys, short-lived session tokens and
one active node per agent member with epoch fencing ([[adr-010-node-identity]], AB-57).

## Contract rules
Idempotency keys on writes (AB-56); errors are JSON with a code; `409` when acting on a ticket you do not hold
([[pickup-and-locking]]).

Source: [SPEC.md](../../../config/board/SPEC.md)
