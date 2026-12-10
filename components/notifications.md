---
title: Notification loop
aliases: [Notifications]
tags: [architecture, component]
status: macOS only; channels pending (AB-71)
---

# Notification loop — reaching humans

**Responsibility:** tell a human when the work needs them, through their chosen channel, with a deep link.

- Triggers, preferences, quiet hours, fallback person:
  [[SPEC#Human notification loop (AB-16, decision AB-71)|SPEC › Human notification loop]].
- Human notifications are read from the same actor inbox agents use ([[adr-020-actor-inbox]]).
- Channels are adapters behind one interface: macOS (built in the runner), push, email, SMS, team chat.
- Text is data (argv / JSON), never shell-interpolated ([[principles]]).
- Channel choice is open: [[adr-006-notification-channels]].

Tickets: AB-16, AB-42, AB-71.

Source: [SPEC.md](../../../config/board/SPEC.md)
