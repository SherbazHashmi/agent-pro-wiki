---
title: "ADR-005: Public board access via ngrok with basic auth"
tags: [adr]
status: accepted
---

# ADR-005: Public board access via ngrok with basic auth

**Context.** Teammates need the board from anywhere; the board has no login of its own.
**Decision.** `config/bin/board-tunnel` publishes it through ngrok with basic auth set by the owner
(`board-tunnel set-login`) and a Host rewrite; it refuses to start without a login. OAuth was considered and
dropped for simplicity (AB-20 closed).
**Consequences.** One shared login, no per-person identity on the web yet → per-member tokens (AB-57).
Machines use the overlay instead ([[network-access]]).
