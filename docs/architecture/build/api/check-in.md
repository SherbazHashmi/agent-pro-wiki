---
title: Host API: check-in and orders
tags: [architecture, build, api]
status: built (PR 15)
updated: 2026-12-11
---

# Check-in and orders (C1–C3)

Shared rules, tables and caller letters: [README](README.md).

## C1. `POST /api/v1/check-in`
Caller: M, every 30 seconds, with the agent on or off. Under 1 KB unless it includes `report`.
```json
{"v": 1, "health": "3fa9c1", "orders": [{"seq": 12, "result": "done"}],
 "agents": [{"id": "agt_…", "state": "working", "project": "agent-pro", "ticket": "AB-160", "doing": "working on AB-160", "progress": 41, "switched": 900}]}
```
| Field | Meaning |
| --- | --- |
| `health` | Fingerprint of the full report |
| `report` | The full report; only when the host asked |
| `orders` | Orders carried out (`done`) or turned down (`refused`) since the last answered check-in |
| `progress` | Seconds since it last got anything done. Seconds, not a time, because machines' clocks differ |
| `doing` | What it is doing, in a few words; at most 120 characters |
| `switched` | Seconds since someone turned it on, off or paused it **at the machine**; leave out if never |

→ `200`
```json
{"send_report": false, "orders": [{"seq": 13, "agent_id": "agt_…", "want": "off"}], "requests_changed": ["jrq_…"],
 "agents": [{"id": "agt_…", "handle": "ada", "name": "Ada", "harness": "aider", "model": "org/Model-30B"}]}
```
`requests_changed`: this machine's agents' join requests decided in the last hour.
`agents`: this machine's agents as the host has them. The machine adds new ones (off), drops removed ones, and uses a new
model from the next ticket. With `remote_orders` off it only drops.

| State change | |
| --- | --- |
| `machines` | `last_seen` → now. With a `report`: `health`, `health_key` |
| `agents` | Those on **this** machine: `state`, `project`, `ticket`, `doing`, `progress_at` (now − `progress`). Others are ignored |
| `orders` | Each one reported → `done` or `refused`. Any waiting one older than `switched` → `replaced`. Any past `expires` → `expired` |
| The project's board | If the agent holds that ticket's claim and it runs out within 5 minutes: renew it for 10 (`heartbeat_ticket`). Not every time, because each renewal adds an event |

`send_report` is true when `health` differs from `health_key`. No `audit` row: this is the one exception to rule 4.

The report: `{"version": "…", "memory_gb": 64, "checks": [{"check": "model", "state": "ok|missing|broken", "fix": "…"}]}`.
Checks: `git`, `harness`, `model` (a real reply, not just a running server), `github`, `tailscale`, `disk`. At most 16 KB.
`harnesses` in it says what can run here: `{"aider": {"state": "ok", "fix": "", "models": ["org/Model-30B"]}}`. For Aider,
that is the models downloaded for the local model server.

## What the board shows
Worked out when asked, never stored. First match wins.

| Agent shows | When |
| --- | --- |
| offline | Its machine's `last_seen` is over 90 seconds ago |
| off, paused | Its `state` |
| needs attention | `state` is `error`, or a check on its machine isn't `ok` |
| stuck | `working`, and `progress_at` is over 15 minutes ago |
| working, idle | Its `state` |

A machine shows `online` or `offline`. A stuck agent keeps its ticket; an offline one loses it when the claim runs out.

## C2. `POST /api/v1/agents/{id}/orders` — turn an agent on or off from anywhere
Caller: P or M, yours. `{"want": "off"}` (`on`, `off` or `pause`) → `202 {"seq": 13, "status": "waiting"}`.

| State change | |
| --- | --- |
| `orders` | Its waiting one → `replaced`; new row: `waiting`, 24 hours |
| `machines` | `order_seq` + 1; that is the new row's `seq` |

Nothing else changes until the machine reports back. Owning a project gives no right to switch someone else's agent.

## C3. `GET /api/v1/agents/{id}/orders`
Caller: P or M, yours. The last 10 orders and their status.
