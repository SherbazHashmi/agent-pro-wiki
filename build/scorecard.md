---
title: Scorecard
tags: [architecture, build]
---

# Scorecard

One number: **the share of tickets that reached done with no help.** Computed from board history;
nothing new is recorded.

## Module `metrics.py` (pure, no database access)
`score(tickets) -> dict`, where each ticket is a dict as returned by `Board.ticket(id)`:
`{"id", "status", "comments": [{"author", "body", "created"}], "events": [{"kind", "data", "created"}]}`.
`events[].data` is a JSON **string**; for `kind == "moved"` it holds `{"from", "to", "reason"}`.

A ticket **counts** if it is `done` and has a `build-agent` comment containing `passed its tests`.
It was **helped** if any comment body starts with `🙋 Stuck`, `❌ QA failed` or `💬 PR review`.

Return:
```json
{"built": 10, "unaided": 7, "unaided_percent": 70,
 "stuck": 2, "qa_failed": 1, "review_changes": 0,
 "tickets": [{"id": 5, "unaided": false, "reasons": ["stuck"]}]}
```
With no counted tickets, `unaided_percent` is `null`.

## API
`GET /api/scorecard` returns `score()` over all done tickets.

## Page
A "Scorecard" view: the percentage large, the three causes with counts, then the helped tickets.
Must read well on a phone. Vanilla JS, no `innerHTML` with data. Put it in `static/scorecard.js`.

## Out of scope
Cost and tokens, charts, per-model comparison.
