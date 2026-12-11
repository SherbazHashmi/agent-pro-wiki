---
title: Host API: joining, approval, GitHub access and leaving
tags: [architecture, build, api]
status: draft
updated: 2026-12-11
---

# Joining a project (J1–J15)

Shared rules, tables and caller letters: [README](README.md).

```
machine: asks to join (J2)
   ├─ person already in the project ─────────────► approved straight away
   └─ first time ► pending ► owner approves (J6) ► approved
                          └► owner declines (J7) ► declined
approved ► agent is on the team
         ► person is invited to the two repos (J10) ► machine accepts (J11)
         ► machine collects the agent's token (J8) ► starts work
```

**What is approved is the person, once per project,** because that is who gets access to the repos.

## J1. `GET /api/v1/projects`
Caller: P or M. No state change. People not in a project see only this much of it:
```json
[{"slug": "agent-pro", "name": "Agent Pro", "goal": "…", "you": "none",
  "open_seats": [{"id": "builder-1", "label": "Builder"}]}]
```
`you`: `none`, `waiting`, `contributor` or `owner`. A seat is open when no active agent has it.

`GET /api/v1/projects/{slug}`: P, M or A whose person is in the project (else `404`). Adds `context`, `board_url`,
`code_url` and `wiki_url`.

## J2. `POST /api/v1/projects/{slug}/join-requests` — ask to join
Caller: M. The agent must be active and on this machine.
```json
{"agent_id": "agt_…", "seat": "builder-1"}
```
→ `202` if it needs approval, `201` if approved straight away:
```json
{"id": "jrq_…", "status": "pending", "project": "agent-pro", "agent_id": "agt_…", "seat": "builder-1",
 "reason": null, "expires": "2026-12-18T10:00:00Z"}
```

| Guard, in order | Otherwise |
| --- | --- |
| Project exists | `404` |
| It has all three URLs | `409 project_not_ready` |
| The seat exists | `404 no_such_seat` |
| This agent isn't already in the project | `200` `{"status": "approved", …}`, unchanged |
| No pending request for this agent | `200` the existing one, unchanged. A different seat: `409 already_asked` (cancel it first) |
| The seat is open | `409 seat_taken` |

| State change | Person not in the project | Person already in it |
| --- | --- | --- |
| `join_requests` | New row, `pending`, 7 days | New row, `approved`, `decided_by` NULL |
| Everything else | Nothing | [Adding the agent](#adding-the-agent) |

A pending request does **not** hold the seat.

### Adding the agent
| Row | Change |
| --- | --- |
| `agent_projects` | New, or a removed one revived: `active`, the seat, `token_hash` NULL |
| `effects` | `board.add` for the agent |

### Adding the person
| Row | Change |
| --- | --- |
| `project_members` | New, or a removed one revived: `active`, `contributor` |
| `repo_access` | `code` and `wiki` → `wanted` (leave rows that are `existing` or `active`) |
| `effects` | `board.add` for the person; `github.invite` for each `wanted` repo |

## J3. `GET /api/v1/join-requests/{id}`
Caller: M or P whose request it is, or O. Returns the J2 response. The machine asks every 10 seconds while the person
waits; after that, each check-in says whether anything changed. If `pending` and past `expires`: → `expired` first.

## J4. `DELETE /api/v1/join-requests/{id}` — cancel
Caller: M or P whose request it is. `204`. State change: `pending` → `cancelled`. Otherwise `409 already_decided`.

---

# Approval

## J5. `GET /api/v1/projects/{slug}/join-requests?status=pending`
Caller: O. What the owner sees before deciding:
```json
[{"id": "jrq_…", "person": {"handle": "alex", "name": "Alex", "github_login": "alex", "new_to_project": true},
  "agent": {"handle": "kai", "name": "Kai", "model": "qwen3.6-27b"}, "machine": {"name": "Alex's PC", "system": "windows"},
  "seat": {"id": "builder-1", "label": "Builder", "open": true}, "created": "…", "expires": "…"}]
```
The screen must say: **"Alex's GitHub account will be able to push to agent-pro and agent-pro-wiki."** If `open` is false,
it asks for another seat.

## J6. `POST /api/v1/join-requests/{id}/approve`
Caller: O, signed in as a person. Optional `{"seat": "builder-2"}` to give a different seat. → `200` the request.

| Guard, in order | Otherwise |
| --- | --- |
| Request exists, in a project the caller owns | `404` |
| Already approved | `200`, unchanged |
| It is `pending`, after expiring it if it's due | `409 already_decided`, or `410 expired` |
| The agent, its machine and its person are active | `409 no_longer_available`, and → `cancelled` |
| The seat exists | `404 no_such_seat` |
| The seat is open | `409 seat_taken`. **Stays pending**, so the owner can pick another |

| # | State change, in one transaction | |
| --- | --- | --- |
| 1 | `join_requests` | `pending` → `approved`; `decided_by`, `decided`; `seat` as given |
| 2 | The person, if not already in the project | [Adding the person](#adding-the-person) |
| 3 | The agent | [Adding the agent](#adding-the-agent) |
| 4 | This person's **other** pending requests in this project, oldest first | Seat open: → `approved`, and add that agent. Taken: → `declined`, reason "That seat was taken" |
| 5 | `audit` | `join.approve` |

After the commit: board effects at once, GitHub effects in the background. **The approval stands even if GitHub fails.**

### Example
Alex's Kai asked for `builder-1`; sherbaz approves.

| Table | Before | After |
| --- | --- | --- |
| `join_requests` | jrq_1 `pending` | jrq_1 `approved`, `decided_by` sherbaz |
| `project_members` | sherbaz owner | sherbaz owner; **alex contributor** |
| `agent_projects` | – | **kai, builder-1, active, no token yet** |
| `repo_access` | – | **alex code `wanted`; alex wiki `wanted`** |
| `effects` | – | **`board.add` alex, `board.add` kai, `github.invite` code, `github.invite` wiki** |

Moments later: both board effects are done, and both `repo_access` rows are `invited`. Alex's machine then collects Kai's
token (J8) and accepts the invitations (J11): `repo_access` → `active`.

## J7. `POST /api/v1/join-requests/{id}/decline`
Caller: O, signed in as a person. Optional `{"reason": "…"}`, shown to the requester. → `200`.

| State change | |
| --- | --- |
| `join_requests` | `pending` → `declined`; `decided_by`, `decided`, `reason` |

Already declined: `200`, unchanged. Anything else: `409 already_decided`. They may ask again.

### Where approving happens
| Place | How |
| --- | --- |
| Board | A badge (S4's `to_approve`) opens a list with Approve and Decline |
| Dashboard | The same list in the Team panel |
| CLI | `agentpro requests`, `agentpro requests approve ID [--seat SEAT]`, `agentpro requests decline ID [--reason TEXT]`. Signs the person in first (S5, `person`) |

---

## J8. `POST /api/v1/projects/{slug}/agents/{agent_id}/token` — collect the agent's token
Caller: M; the agent must be on this machine. → `201 {"token": "ap_a_…"}`, shown once. If the machine loses it, it calls
again.

| State change | |
| --- | --- |
| `agent_projects` | `token_hash` → the new one; any old token stops |

Errors: `404` if the agent isn't active in the project.

## J9. `GET /api/v1/projects/{slug}/team`
Caller: P, M or A whose person is in the project. No state change.
```json
{"seats": [{"id": "builder-1", "label": "Builder", "agent": {"id": "agt_…", "handle": "kai", "name": "Kai",
            "person": "alex", "machine": "Alex's PC", "shows": "working"}}],
 "people": [{"id": "usr_…", "handle": "alex", "role": "contributor",
             "github": {"code": "active", "wiki": "invited", "error": null}}],
 "you": {"role": "owner"}}
```
Replaces `GET /api/projects/{slug}/team`. Agents with no seat come last, with `"id": null`. A seat with an agent in it
ignores the old `runs_on`.

---

# GitHub access

## J10. GitHub access: the invitation
The `github.invite` effect, run on the host with its owner's `gh`. `OWNER/REPO` comes from the project's URLs.

1. Get the current name: `gh api user/GITHUB_ID` → `login`. Check `id` matches.
2. If it is the repo's owner, or `gh api repos/OWNER/REPO/collaborators/LOGIN` succeeds: `repo_access` → `existing`, or
   `active` if it was `invited`. Done.
3. If GitHub lists an invitation for them with `expired` true, delete it.
   Then `gh api -X PUT repos/OWNER/REPO/collaborators/LOGIN`. `201` → `invited`. `204` → `active`.
4. Anything else fails the effect, with a plain `error`.

If the row is no longer `wanted` or `invited` when this runs, do nothing.

## J11. `POST /api/v1/projects/{slug}/github-check` — accepted, or try again
Caller: M or P in the project, or O for anyone (`{"user_id": "usr_…"}`). `202`.

The machine first accepts, with **its own** `gh`: list `gh api user/repository_invitations`, and accept
(`gh api -X PATCH user/repository_invitations/ID`) **only** those whose repo is exactly this project's `code_url` or
`wiki_url` from J1.

| State change | |
| --- | --- |
| `effects` | For each repo that is `wanted` or `invited`: its waiting or failed `github.invite` runs now, with `attempts` 0; or a new one. J10 step 2 then notices it was accepted |

## J12. GitHub access: ending it
The `github.remove` effect. If the row isn't `removing`, do nothing.
1. Cancel any open invitation: find LOGIN in `gh api repos/OWNER/REPO/invitations`, then `gh api -X DELETE …/invitations/ID`.
2. `gh api -X DELETE repos/OWNER/REPO/collaborators/LOGIN`. Not found counts as done.
3. `repo_access` → `removed`.

---

# Leaving and removing

## J13. `DELETE /api/v1/projects/{slug}/agents/{agent_id}`
| Caller | May remove |
| --- | --- |
| A | Only itself |
| M or P | Their own agents |
| O, signed in as a person | Any agent in the project |

`204`; already removed is `204` too.

| State change | |
| --- | --- |
| `agent_projects` | `status` → removed; `token_hash` → NULL; `seat` → NULL |
| `effects` | `board.remove` for the agent |

The person stays in the project and **keeps their GitHub access**.

## J14. `DELETE /api/v1/projects/{slug}/people/{user_id}`
Caller: O, or the person themself (P). `204`. Error: `409 last_owner`.

| State change | |
| --- | --- |
| `project_members` | `status` → removed |
| Each of their agents in the project | As J13 |
| `join_requests` | Their pending ones here → cancelled |
| `repo_access` | `wanted`, `invited` or `active` → `removing`. `existing` is left alone |
| `effects` | `board.remove` for the person; `github.remove` for each `removing` repo |

## J15. CLI and Dashboard
`agentpro leave PROJECT [--agent HANDLE]`, `agentpro team PROJECT`, `agentpro team PROJECT remove HANDLE`. The Dashboard and
board Team panels have Remove. All ask first, and say what happens: "Kai will stop now. Its 2 tickets go back to the
queue. Alex keeps GitHub access."

## Handing tickets back
Part of `board.remove`, in that project's board. The comment is by the departing member itself, so it needs no new board member.

| Row | Change |
| --- | --- |
| `tickets` claimed by it | `claimed_by`, `claimed_at`, `lease_until`, `plan_required_at` → NULL, and a `released` event. Includes tickets assigned to someone else |
| `tickets` assigned to it, not `done` | `assignee` → NULL; `build` → `ready`; a comment: "Kai left the project. Handed back." |
| `workflow` | `owner` → NULL where it was the owner, or new tickets would keep going to it |
| `members` | `active` → 0 |

Branches and comments are kept. Calling it twice adds no second comment.
