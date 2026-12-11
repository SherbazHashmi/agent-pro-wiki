---
title: A machine's life, from joining to leaving
tags: [architecture, build]
status: accepted
updated: 2026-12-11
---

# A machine's life, from joining to leaving

sherbaz, 2026-12-11. Identity rules are in [[identity]]. Every step works from the CLI and the Dashboard.

| | Step | CLI | What happens |
| --- | --- | --- | --- |
| 1 | Connect to a host | `agentpro host add ADDRESS` | Shows a short code; the owner approves it on the board. A machine can have several hosts |
| 2 | Connect to GitHub | `agentpro github login` | Signs in to the machine's **own** GitHub account and proves it to the host |
| 3 | Join a project | `agentpro join HOST PROJECT` | Host adds the agent to the team and invites the machine's account to the project's repos |
| 4 | Work | `agentpro on`, `off`, `status` | Checks in every 30 seconds |
| 5 | Leave | `agentpro leave PROJECT` | Everything from step 3 undone |

## 2. The machine's GitHub account
- **A person has to create it**: GitHub doesn't let software sign up. GitHub's terms allow each person one free account
  plus one for machines, so **one machine account per person**, shared by all their machines.
- Its login is kept apart from the person's (its own `GH_CONFIG_DIR`). Agent scripts use only that one.
- **Proof.** The host gives the machine a one-time value; the machine posts it as a secret gist; the host checks the
  gist's owner, records the account's numeric id, and the machine deletes it. Otherwise a machine could name a
  stranger's account and get it invited. A person's own sign-in account is refused.
- Commits keep the agent's name and use the machine account's no-reply address, so GitHub links them to it. Pushes and
  pull requests are the machine account's.

## 3. Joining a project
1. The machine asks the host to join, naming its agent and team seat.
2. The project's owner approves: one tap, because it gives write access to the repos.
3. The host adds the agent to the team and issues its token for that project.
4. The host invites the account to the code and wiki repos, with the owner's `gh`:
   `gh api -X PUT repos/OWNER/REPO/collaborators/ACCOUNT`.
5. The machine accepts only the invitations for the repos the host named, clones both and starts its onboarding ticket
   (AB-158).

If GitHub fails, the agent shows as "waiting for GitHub" and step 4 can be run again.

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
Sign in with GitHub on any Dashboard or the board and see **every machine you approved**, with the states above and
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

Removing an agent ends its token at once, hands its tickets back with a note and frees its seat. Its branches stay. The
host also removes the account from the project's repos (or cancels the invitation), unless another agent on that account
is still in the project. The board warns if GitHub couldn't be reached and keeps trying.

## Protecting `main`
An account invited to a personal repo gets write access, so `main` needs a pull request and **sherbaz's** approval (code
owner review: otherwise one machine account could approve another's). sherbaz's own account can bypass it, which lets
**away mode keep merging** (decided 2026-12-11). The private wiki may not support this on GitHub's free plan.
