---
title: Host and runner
aliases: [Host, Runner, Vision]
tags: [architecture, moc]
status: accepted
updated: 2026-12-11
---

# Host and runner

**Start here.** Where an older page disagrees with this one, this one wins ([[adr-021-host-and-runner]]).

Agent Pro is two programs in one code repo:

| | Host | Runner |
| --- | --- | --- |
| What | The board's server and web pages: JIRA-style, one per network | What each agent's machine runs: a CLI, a worker, a model, the Dashboard app |
| Where | One Mac today | Mac first (MLX); Windows (Ollama) and Linux later |
| Code | `host/` | `runner/` |
| Keeps | Projects, teams, tickets, sign-ins (SQLite) | This machine's agent name, grade, model and joined projects (SQLite); secrets in the keychain |

`shared/` holds only what both need to talk to each other: the HTTP contract and the client for it. Neither side
imports the other's code. Runners call the host; the host never calls a runner.

```mermaid
flowchart LR
  subgraph H[Host: one Mac]
    B[Board: web + API] --- DB[(SQLite)]
  end
  subgraph R1[Runner: a Mac]
    D[Dashboard app] --> C[agentpro CLI] --> W[Worker + MLX]
  end
  subgraph R2[Runner: Windows]
    C2[agentpro CLI] --> W2[Worker + Ollama]
  end
  W -->|HTTP over Tailscale| B
  W2 -->|HTTP over Tailscale| B
  W & W2 -->|git| G[(GitHub: code + wiki per project)]
  P[People: browser] --> B
```

## A project is one container
Everything a project owns lives together, and its record in the host's `platform.db` points at each part:

```
projects/<slug>/
  board/   the project's own board (board.db, attachments)
  wiki/    its knowledge base: a private git repo, <slug>-wiki
  code/    its code repo
```

Agent Pro itself is the first project (`agent-pro`, tickets `AB-n`). Creating a project makes all three.

## What it must do
Every row works from **both the CLI and the Dashboard**; the Dashboard runs the same commands.

| What sherbaz asked for | Where | Ticket | Today |
| --- | --- | --- | --- |
| Two clearly separate code bases | `host/`, `runner/` | AB-155 | This refactor |
| A project is board + wiki + code, modelled together | Host | AB-155, AB-151 | This refactor; URLs in AB-151 |
| Sign in (GitHub) instead of choosing who you are; a token per agent | Host | AB-136, AB-88 | Not built |
| Settings from environment variables, moved somewhere safer later | Host | AB-160 | Not built |
| Reachable over Tailscale | Both | AB-76 | Not built: the host only answers localhost and ngrok |
| Join a host, pick a project from a list, clone code and wiki | Runner | AB-152, AB-153, AB-154 | Not built |
| Install git, Aider, model and the rest from one script | Runner | AB-156 | Not built |
| MLX on Mac, Ollama on Windows | Runner | AB-156 | MLX by hand |
| Choose name, model and grade at install; kept locally | Runner | AB-156 | Not built |
| See picked-up tickets, reorder them, switch model | Runner | AB-157 | Not built |
| Agent on/off to free the machine | Runner | AB-159 | Not built |
| Agent onboards itself through a ticket; advanced agent helps after two failures | Runner | AB-158 | Not built |
| Dashboard builds on Mac; Linux and Windows are stubs | Runner | AB-155 | This refactor |

## Build order
Repo split (AB-155) → settings (AB-160) → sign-in (AB-136) → Tailscale (AB-76) → project URLs (AB-151) → joining
(AB-152, 153, 154) → runner setup (AB-156) → running it (AB-157, 159) → self-onboarding (AB-158).

**No second machine connects before sign-in is built**: today the host believes whatever name a caller gives.

## Open
- May results, or the host's owner, lower a grade the installer chose?
- Persistent bronze agent for scrum master chat (AB-78); the chat tickets are cancelled until then.
