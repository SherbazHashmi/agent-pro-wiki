---
title: Supervision and escalation
tags: [architecture, flow]
---

# Supervision and escalation — cheap hands, superior supervision

Default: the cheapest grade that has passed similar work builds; a superior actor supervises only when needed.

| Signal | Action by the supervisor |
| --- | --- |
| Engineer stuck or plan weak | Writes explicit instructions on the ticket; engineer continues |
| 3 bounces | Reviews; re-specs, re-assigns to a higher grade, or does the work |
| Risk flag (security, data, money) | Mandatory Advanced Review before Human QA |
| Stall (AB-73) | Scrum master nudges, then escalates |

- Gold actors *may do the work* when instructing would cost more than doing (manifesto review A-items).
- Budget caps on paid models (AB-15, AB-41); over budget the ticket waits and a human is notified.
- Measured by [[adr-004-cost-per-accepted-outcome]].

Source: [[manifesto]] (Cheap hands, superior supervision) ·
[[SPEC#Architecture — decentralised, event-driven agents|SPEC › Scrum master, advanced-ai-agent]]
