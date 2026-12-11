---
title: Notification loop
aliases: [Notifications]
tags: [architecture, component]
status: designed; channels pending (AB-71)
updated: 2026-12-10
---

# Notification loop — reaching actors, chasing them

**Responsibility:** make sure whoever is needed knows, and keeps being reminded until they act.

- Agents and humans share one mechanism: the **inbox** ([[adr-020-actor-inbox]]).
- Agents read it directly. For humans, the notifier turns items into push, email, SMS or team chat according to
  their preferences, with a deep link to the ticket.
- **Chasing:** the scrum master watches `waitingOn`, nudges, then reassigns or passes to a fallback person
  ([[build-loop#6. Chase|build loop › Chase]]).
- Triggers: tagged or assigned, spec challenged, escalation, nudge, claim revoked, stop; plus a daily digest.
- Channel choice is open: [[adr-006-notification-channels]].

## Data ([[firestore-data-model]])
`actors/{a}/inbox` (items), `projects/{p}/members/{a}.notify` (preferences, quiet hours, fallback),
`tickets/{n}.waitingOn`.

Tickets: AB-16, AB-42, AB-71, AB-99.
