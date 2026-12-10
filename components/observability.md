---
title: Observability
tags: [architecture, component]
status: partial
---

# Observability

Three layers, all read without interrupting anyone.

| Layer | Question | Source |
| --- | --- | --- |
| Task | Where is each ticket and what is each agent doing? | Events, agent status memory (AB-73) |
| Machine | Is each actor's machine healthy? | Dashboard service probes, model servers |
| Outcome | Is the team delivering? | Accepted features, escaped defects, bounces, cost per accepted feature |

## Agent status memory
The runner keeps `{ticket, step, phase, file, tests, attempt, minutes, tokens, now}` locally and publishes it to
the board when the phase changes ([[adr-019-local-heartbeat-remote-lease]]);
read by `board status`, card badges, the ticket timeline, the scrum-master chat. Stalls raise an event and a
notification. → [[SPEC#Agent status memory (AB-73, extends AB-25/27/31)|SPEC › Agent status memory]]

## Run evidence
Every result traces to its spec hash, model, prompt, tools and commit
([[SPEC#Run evidence (AB-63, absorbs AB-45)|SPEC › Run evidence]]).

Related: [[notifications]], [[adr-004-cost-per-accepted-outcome]]

Source: [SPEC.md](../../../config/board/SPEC.md) · [[manifesto]] (Observability)
