---
title: Agents at work
tags: [architecture, build]
status: built (PR 15)
updated: 2026-12-11
---

# Agents at work

How any agent, on any machine, does a ticket. The same on all of them, whether the model is local or in the cloud.
Code: `runner/agent/` (`daemon.py` the background process, `work.py` one ticket, `harness.py` the models).

## Who it is
| | Example | Where it is kept |
| --- | --- | --- |
| Person | Priya's GitHub account | Host |
| Machine | "Office PC" | Host; its token in this machine's keychain |
| Agent | `kai` = harness + model + grade | Host; here: on or off, spending limit |

**Harness**: what turns a model into an agent that edits code. `aider` (a model on this machine) or `claude-code` (in
the cloud: costs money, and sends the code to the model's maker). A harness only reads and edits files in the ticket's
folder; the worker runs the tests and does all git, GitHub and board work. Each project gets its own copy of code
and wiki, and its own token.

## The rules, for every ticket
1. **Refresh the wiki first.**
2. **Read:** the code's `AGENTS.md`, pages the ticket links, the project's shared documents, then wiki `kb/` pages on
   the subject.
3. **Say so:** the first comment is its plan, the model used, and the pages it read.
4. **Comment as it goes:** each failed try, and every 10 minutes of long work.
5. **Check before pushing** that the ticket is still its own, and nothing looks like a secret.
6. **Hand on:** build → draft PR → QA → a person merges. Stuck → the supervisor once, then a person.
7. **Write it up** in this wiki: `docs/worklog/AB-n.md`. Design work adds `docs/design/AB-n.md` to the code
   and links it on the ticket.

## Choosing the model
Each machine reports the harnesses and models it really has; the web and the Dashboard offer only those. A change starts
with the agent's next ticket: Aider names its model in every request, and the MLX server loads it (dropping the last one,
so anything else using that server waits while it loads again). Each time a model works on a ticket, the ticket records
it (`POST /api/tickets/{id}/models`) and shows it under **Models used**.

## Being seen
Every 30 seconds the machine [checks in](api/check-in.md): each agent's state, ticket and what it is doing ("running
the tests for AB-12"). The project's team page, *My machines*, `agentpro team` and the Dashboard all show it. Teams see
only work on their own project.

## Not built
- Windows: the secrets file isn't locked down, and there is no background service there or on Linux.
- Progress comments count as news on a ticket, so a long one can be chatty.
