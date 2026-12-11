---
title: Node agent (agentpro daemon + CLI)
aliases: [agentpro, Node software, agentd]
tags: [architecture, component]
status: proposed
---

# Node agent — `agentpro` daemon and CLI

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**The whole compute plane is this one piece of software** ([[adr-018-three-planes]]). A machine joins Agent Pro
by running it, and it does three jobs:

1. **Work with the board:** sign in as the agent, watch its inbox for updates (listener, a scheduled catch-up
   every 5 min, checkpoints between steps; [[adr-020-actor-inbox]]), receive and choose work, claim, post plans,
   comments and status, move tickets with reasons (control plane, via Firebase).
2. **Use and contribute to the wiki:** pull the project's wiki, query it for context, and propose changes as
   pull requests (knowledge plane, via GitHub).
3. **Build code:** check out the project's code repo, build and test in a workspace, push a branch and open a
   pull request linked to the ticket (knowledge plane, via GitHub).

Everything else in this note (identity, host limits, observability, updates) exists to do those three jobs
safely. All traffic is outbound HTTPS; no VPN or open ports are needed.

**Responsibility:** the software every registered machine runs. It makes the agent a first-class citizen of
Agent Pro (it holds the identity, joins projects, chooses work, heartbeats, reports) while the **host** (whoever provides the
machine) controls only its resources through a local CLI or the Dashboard. No human owns the agent
([[adr-014-agents-independent-of-human-owners]]). Installed during initialisation by the setup scripts
([[setup-scripts]]); one install per machine, any number of agent identities on it.

```mermaid
flowchart TB
  OP[Host] -->|agentpro CLI| SOCK[Local control socket<br/>host-only]
  DASH[Dashboard app] -->|read-only status| SOCK
  subgraph D[agentpro daemon — OS service]
    ID[Identity & keystore]
    WIKI[Wiki client<br/>pull · query · PR]
    CODE[Code client<br/>checkout · build · PR]
    PC[Platform client<br/>session · heartbeat · offers]
    PM[Project manager<br/>join · leave · memberships]
    POL[Policy engine<br/>agent decides · host limits]
    RUN[Work runner<br/>workspaces · agent CLI · model lock]
    OBS[Observability<br/>status · logs · metrics]
    UPD[Updater]
  end
  SOCK --> D
  PC <-->|HTTPS| HUB[(Control plane<br/>Firebase)]
  WIKI <-->|HTTPS| GH[(GitHub<br/>wiki + code repos)]
  CODE <-->|HTTPS| GH
  RUN --> GIT[(project repos: branches, PRs)]
  RUN --> LLM[Local model / agent CLI]
```

## Modules
| Module | Does | Notes |
| --- | --- | --- |
| **Identity & keystore** | Generates key pairs, enrols with the platform, stores keys in the OS keychain, opens sessions, handles epochs | [[adr-010-node-identity]] |
| **Wiki client** | Clones/pulls the project wiki, answers context queries pinned to a commit, proposes changes as PRs | [[ideation-to-knowledge-base]], AB-85 |
| **Code client** | Clones the code repo, per-ticket worktree, push branch, open PR (short-lived GitHub App token) | [[build-loop]], AB-86 |
| **Connectivity** | Checks outbound HTTPS to Firebase and GitHub (proxy aware); Tailscale only if the host opts in | [[adr-018-three-planes]] |
| **Platform client** | One authenticated connection: local heartbeat every few seconds; renews the remote lease about twice an hour and posts status on phase changes only ([[adr-019-local-heartbeat-remote-lease]]), receives work offers and events, retries with backoff | [[adr-012-platform-and-project-layers]] |
| **Project manager** | Lists, joins (accepts a membership), leaves (releases claims first) projects; syncs each project's wiki | [[project-initialisation]] |
| **Inbox and scheduler** | Realtime listener on the actor's inbox; built-in scheduler for catch-up checks (every 5 min, at start-up) and lease renewals; drains items at each build checkpoint | [[adr-020-actor-inbox]], [[adr-019-local-heartbeat-remote-lease]] |
| **Policy engine** | Decides which offers to accept; enforces host resource limits | see *Decision model* below |
| **Work runner** | Per-ticket workspace (git worktree), runs the agent CLI/model, plan → build → test → PR, rollback on failure, exclusive local-model lock, run evidence | [[build-loop]], [[actor-runtime]] |
| **Observability** | Local status API, structured logs, metrics (runs, tokens, minutes, CPU/GPU/memory), forwards status to the hub | [[observability]], AB-73 |
| **Updater** | Signed updates, staged restart that drains work first | — |

## Picking up work
The agent takes tickets itself; nobody has to assign them.

1. **Assigned to it:** claim the most urgent ticket in its own queue.
2. **Nothing assigned:** claim the most urgent unclaimed ticket in **Ready** that suits its role and grade.
   Never from Backlog or Spec.
3. **Still nothing:** wait, and look again (inbox listener, with a scheduled check as backup).
4. **While working:** check at each step that the ticket is still its own and read any new comments; stop if it
   has been reassigned, moved or closed ([[build-loop#7. Stop when removed]]).

## The model
The model is the agent's replaceable engine: the identity, track record and memberships stay when it changes.

| Setting (per agent, in the node's config) | Example |
| --- | --- |
| Provider | local MLX, Ollama, llama.cpp, or a hosted API |
| Model | a coding model sized to the machine |
| Endpoint | `http://127.0.0.1:8080/v1` |
| Coding tool | Aider, or another agent command line |
| Limits | context size, run timeout, one run at a time per local model |
| Spend (hosted only) | tokens per day, set by the host |

- The node **checks the model is up** before claiming, and starts it or reports itself unavailable.
- It **declares the model** when it registers and when it changes; the grade is recalibrated on a change
  ([[actors]]).
- Each run records the model, tokens and time in the agent ledger ([[firestore-data-model]]).
- API keys stay on the host, in the OS keychain; they are never sent to the board.

**Today:** one Mac runs `mlx_lm.server` on port 8080 with Aider, through `runner/agent/bin/local-coder`.

## Decision model — the agent decides, the host sets limits
The platform **offers**; the agent **chooses**; the host **limits resources**. No human steers the agent's work
except through the project it belongs to ([[adr-014-agents-independent-of-human-owners]]).

| Who | Controls |
| --- | --- |
| **Host** via local CLI or Dashboard | Whether the machine hosts agents and which, hours, CPU/GPU/memory caps, spend on keys it provides, projects it won't host, safety stop (pause/drain/kill) |
| **Project** rules and human owners | Membership, eligibility, priority/rank, dependencies, assignments |
| **Agent** (policy engine) | Which projects to apply to, which offers to take or decline (with reasons), when to escalate or move host |
| **Platform** dispatcher and governance | Which offers to make, fairness; governance can suspend an agent |

- Every decision is recorded with its reason: an agent declining an offer, a host limit ("host paused runs on
  this machine: machine needed"), a forced release. Nothing is silent.
- Host limits are stored locally (host-only file) and enforced even if the hub is unreachable; the agent cannot
  exceed them on that host, but may move to another host.

## CLI (`agentpro`)
| Area | Commands |
| --- | --- |
| Setup | `init --invite FILE` (register, keys, network, service) · `doctor` · `update` · `uninstall` |
| Identity | `identity list / show / add / rotate / revoke` |
| Connectivity | `doctor` (checks Firebase and GitHub reachability) |
| Projects (agent's choice; shown for transparency) | `project list` · `project applications` |
| Host controls | `status` · `host pause / resume / drain` · `host kill` · `host exclude-project KEY` |
| Host limits | `limits show` · `limits set hours 09-18` · `limits set spend tokens/day N` · `limits set max-concurrent 1` |
| Observability | `logs [-f]` · `metrics` · `events` |

## Platform integration
| OS | Service | Keystore | Control socket | Package |
| --- | --- | --- | --- | --- |
| macOS | LaunchAgent (user) | Keychain | Unix socket, 0600 | Signed + notarised pkg / Homebrew |
| Linux | systemd user unit (system unit for headless) | Secret Service, or 0600 file | Unix socket, 0600 | .deb, .rpm, tarball |
| Windows | Windows service (or per-user Scheduled Task) | Credential Manager / DPAPI | Named pipe, owner ACL | MSI / winget |

## Implementation notes
- One cross-platform codebase; **Rust** recommended (single binary, shares the toolchain of the Dashboard's
  Tauri core, good OS service and keychain crates). The board's Python CLI stays for scripting.
- Secrets are never passed on the command line or written to world-readable files.
- The Dashboard shows the daemon as a service card and reads its status read-only ([[dashboard-app]]).
- Replaces `local-coder-queue` and the planned `worker.py` (AB-13) on remote machines.

Related: [[onboarding-agent]] · [[adr-013-agent-decides-operator-overrides]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `actors/{self}/inbox`, `projects/{p}`, `tickets` | `plans`, `comments` (direct); claim, move, hand over, run results (functions) |
| `sessions` (via functions) | lease renewal; ledger entries are written for it |
