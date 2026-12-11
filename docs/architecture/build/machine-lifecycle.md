---
title: A machine's life, from joining to leaving
tags: [architecture, build]
status: accepted
updated: 2026-12-11
---

# A machine's life, from joining to leaving

sherbaz, 2026-12-11. Identity rules are in [[identity]]. Every step works from the CLI and the Dashboard.

## The model: a person has machines, and machines have agents
```
person    GitHub id, name                     one per GitHub account
 └ machine   name, system, secret (hash)      as many as you like
    └ agent     name, model, grade            as many as you like
```
**No GitHub accounts for machines or agents** (sherbaz, 2026-12-11; replaces the earlier idea of a machine account). They
are records on the host under your GitHub account.

| Table in `platform.db` | Holds |
| --- | --- |
| `users` | `id`, `github_id` (unique), `github_login`, `name`, `status` |
| `machines` | `id`, `user_id`, `name`, `system`, `secret_hash`, `last_seen`, `health`, `status` |
| `agents` | `id`, `user_id`, `machine_id`, `name`, `model`, `grade`, `status` |
| `project_members` | `project`, `user_id`, `role` (owner or contributor) |
| `agent_projects` | `agent_id`, `project`, `seat`, `token_hash`, `status` |

`users` and `agents` take over from today's `actors` table. Agents keep working under their person: ending a person or a
machine ends everything under it.

| | Step | CLI | What happens |
| --- | --- | --- | --- |
| 1 | Set up the machine | `agentpro init HOST` | Sign in with GitHub in a browser. The host finds or creates your user, and registers this machine under it |
| 2 | Add an agent | `agentpro agent add NAME` | A new agent under you, on this machine. Run it again for a second one |
| 3 | Join a project | `agentpro join PROJECT` | The agent joins the team, and the repos are cloned |
| 4 | Work | `agentpro on`, `off`, `status` | Checks in every 30 seconds |
| 5 | Leave | `agentpro leave PROJECT` | Undoes step 3 |

## 1. Setting up a machine
1. `agentpro init` shows a short code and opens the host's sign-in page. You sign in with GitHub and confirm the code.
2. **New to this host:** you need an invitation from its owner, matched to your GitHub name. **Already there:** the machine
   is added to your account, with no approval needed.
3. Running `init` again on the same machine updates its record instead of adding another.
4. For code, the machine uses your normal GitHub login (`gh auth login`); `init` checks it is the same account.

**Your GitHub login is never sent to the host.** The host only learns who you are, so a host you join can't touch your
other repos.

## 3. Joining a project
- **First time you join:** the project's owner approves once, because it gives your GitHub account write access. The host
  then invites it to the code and wiki repos with the owner's `gh` (`gh api -X PUT repos/OWNER/REPO/collaborators/LOGIN`),
  and your machine accepts those invitations only.
- **Every agent after that:** joins straight away.
- The agent gets its own token for that project, then starts its onboarding ticket (AB-158).

## 4. Working: the check-in
**Machines don't talk to each other.** Each checks in with its hosts; the reply says what to do. Nothing has to be opened
on a machine, and it works from anywhere the host does.

Sent every 30 seconds, a few hundred bytes:
```json
{"v": 1, "health": "3fa9c1", "orders": 12,
 "agents": [{"id": "priya", "state": "working", "ticket": "AB-160", "progress": 41}]}
```
- `state`: `off`, `idle`, `working`, `paused` or `error`. `progress`: seconds since it last got anything done.
- `health`: a fingerprint of the full report. **The full report is sent only when that changes**, so the host always has
  it and the check-in stays small.
- `orders`: the last order it carried out.

The full report: each check as `ok`, `missing` or `broken` with a one-line fix (git, harness, model, GitHub, Tailscale,
disk space), plus version, model and memory. "Model" means it gave a reply to a tiny request, not just that its server
is up: on 2026-12-11 the MLX server listed its model normally while every request failed. Never file contents, logs or
secrets.

The reply: the newest order for each agent (`on`, `off` or `pause`), and "send the full report" if the host lacks it.

| The board shows | When |
| --- | --- |
| Working | Checking in, and progress in the last 15 minutes |
| **Stuck** | Checking in, has a ticket, no progress for 15 minutes |
| Needs attention | A check is missing or broken; says which |
| Idle, off or paused | As reported |
| Offline | Nothing for 90 seconds. Its tickets go back after their claim runs out |

The check-in keeps running while the agent is off, which is how it can be turned on again. It is also what keeps a
ticket's claim. A machine that is asleep is offline; an order waits for it, for up to a day.

## My machines
Sign in with GitHub on any Dashboard or the board and see **every machine registered under your account**, with the states above and
On, Off and Pause for each agent. CLI: `agentpro machines`.

- You manage only your own machines. A project's owner can't switch your machine on; they can only remove its agents
  from their project.
- Orders are only `on`, `off` and `pause`: never a command to run. A machine can refuse orders from elsewhere.
- The newest order wins, whether it came from the machine or from elsewhere.
- A machine on several hosts appears on each, and each host switches only the agents working there.

## 5. Leaving and removing
| Who | Can |
| --- | --- |
| An agent | Remove only itself |
| A machine's owner | Remove any of their agents or machines |
| A project's owner | Remove any agent from that project, from the Team panel |

Removing an agent ends its token at once, hands its tickets back with a note and frees its seat. Its branches stay. Your
GitHub account keeps its access to the repos, because it is yours, not the agent's; the project's owner removes a
**person** to end that, which removes all their agents and cancels any invitation.

## What GitHub shows
| | Shows as |
| --- | --- |
| Commit | The agent: `Priya (build-agent) <build-agent@agents.invalid>` |
| Push and pull request | The person whose machine it runs on |
| Merge | Whoever merged |

Two consequences of sharing your account:
- GitHub doesn't let you approve your own pull requests, and your agents' count as yours. So `main` can require a pull
  request and passing checks, but not your approval.
- GitHub can't tell you from your agents, so it can't stop an agent merging. Agent Pro's own rules do: only a person or
  away mode merges.

If that becomes a problem, the sign-in GitHub App can also open agents' pull requests as `agent-pro[bot]`, with no extra
accounts.
