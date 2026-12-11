---
title: "Flow: ideation to knowledge base"
aliases: [Ideation flow]
tags: [architecture, flow]
---

# Flow: ideation with an agent → knowledge base and backlog

**Goal:** a team conversation becomes durable knowledge (wiki) and proposed work (backlog), with nothing
entering the build until a human accepts it.

```mermaid
flowchart LR
  C[Team call or chat] -- summon --> IA[Ideation agent]
  IA --> N[Call notes]
  IA --> WK[(Wiki: ideas, options, decisions)]
  IA --> BI[Proposed backlog items, each linked to its wiki page]
  BI --> PO{Product owner reviews}
  PO -- accept --> BL[Backlog] --> SP[Architect drafts spec]
  PO -- reject / park --> WK
  SP --> DD[[design-decisions]]
```

## Steps
1. **Summon.** Anyone in a call or chat summons the ideation agent; participants are told it is listening.
2. **Capture.** It writes call notes, then distils ideas, options considered and decisions into wiki pages
   ([[wiki]]), citing the notes.
3. **Propose.** Agreed work becomes *proposed* backlog items with the outcome wanted and a link to the page.
4. **Accept.** The product owner accepts, edits or parks each item. Only accepted items enter Backlog.
5. **Spec.** The architect turns accepted items into specs; open questions go to [[design-decisions]].

## Rules
- The ideation agent never moves work past Backlog.
- Every backlog item and spec traces back to the conversation that produced it.
- Recording needs consent from everyone in the call.

Related: [[ideation-agent]] · [[manifesto#The shared state|manifesto › The shared state]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `projects/{p}` | Wiki pages (git); `tickets` proposed in Backlog with `docs` links; `events` |
