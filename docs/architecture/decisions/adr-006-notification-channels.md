---
title: "ADR-006: Notification channels"
tags: [adr]
status: open
---

# ADR-006: Notification channels (open)

**Deciders.** Java, Andrew, Sherbaz (AB-71).
**Options.** Mobile push (ntfy / Pushover), email, SMS, team chat, macOS. An AI assistant you chat with is not a push channel: it cannot reach other people unprompted.
**Proposed.** Push for action-needed, email for the daily digest, SMS only for urgent, per-person preferences
and quiet hours ([[notifications]]).
**Open.** Team chat in use? Act from the notification or only the board? Fallback person and timeout?
