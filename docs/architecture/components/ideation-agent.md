---
title: Ideation agent
tags: [architecture, component]
status: concept
---

# Ideation agent — before build

**Responsibility:** join a team call when summoned, then turn the discussion into **wiki pages** (decisions,
context) and **backlog items** (outcomes wanted) — the step before any spec exists.

- Writes to both [[wiki]] and [[pm-board]]; never past Backlog (the architect turns items into specs).
- Every item links back to the call notes, so a spec can cite where an idea came from.
- Humans confirm the extracted items before they enter the backlog.

Open: transcription source (Teams/Zoom/recording), and consent for recording.

Source: [[manifesto]] (Platform components; Ideation comes before build)

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `projects/{p}`, wiki | Wiki pull request; proposed tickets in Backlog awaiting the product owner |
