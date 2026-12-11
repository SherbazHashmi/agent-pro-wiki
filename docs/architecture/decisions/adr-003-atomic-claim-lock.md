---
title: "ADR-003: Atomic claim with conditional update and lease"
tags: [adr]
status: accepted
---

# ADR-003: Atomic claim with conditional update and lease

**Context.** A select-then-update claim let 20 claimers take 5 tickets (AB-5 test).
**Decision.** Claim in one `BEGIN IMMEDIATE` transaction with `UPDATE … WHERE claimed_by IS NULL`, retrying the
next candidate on 0 rows; claims carry a lease renewed by heartbeat ([[pickup-and-locking]]).
**Alternatives.** External lock service (overkill on SQLite); advisory file locks (single machine only).
**Consequences.** Correct on one SQLite host; claims now also carry the session epoch from [[adr-010-node-identity]], so a stale node cannot act on a claim it lost.
