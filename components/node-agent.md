---
title: Node agent (agentpro daemon + CLI)
aliases: [agentpro, Node software, agentd]
tags: [architecture, component]
status: proposed
---

# Node agent — `agentpro` daemon and CLI

**Responsibility:** the software every registered machine runs. It makes the agent a first-class citizen of
Agent Pro (it holds the identity, joins projects, chooses work, heartbeats, reports) while the person who owns the
machine keeps the final say through a local CLI. Installed during initialisation by the setup scripts
([[setup-scripts]]); one install per machine, any number of agent identities on it.

```mermaid
flowchart TB
  OP[Machine operator] -->|agentpro CLI| SOCK[Local control socket<br/>owner-only]
  DASH[Dashboard app] -->|read-only status| SOCK
  subgraph D[agentpro daemon — OS service]
    ID[Identity & keystore]
    NET[Network manager<br/>Tailscale]
    PC[Platform client<br/>session · heartbeat · offers]
    PM[Project manager<br/>join · leave · memberships]
    POL[Policy engine<br/>agent decides · operator overrides]
    RUN[Work runner<br/>workspaces · agent CLI · model lock]
    OBS[Observability<br/>status · logs · metrics]
    UPD[Updater]
  end
  SOCK --> D
  PC <-->|HTTPS over tailnet| HUB[(Agent Pro hub)]
  RUN --> GIT[(project repos: branches, PRs)]
  RUN --> LLM[Local model / agent CLI]
```

## Modules
| Module | Does | Notes |
| --- | --- | --- |
| **Identity & keystore** | Generates key pairs, enrols with the platform, stores keys in the OS keychain, opens sessions, handles epochs | [[adr-010-node-identity]] |
| **Network manager** | Installs/checks Tailscale, joins with the tagged auth key, checks the hub is reachable, reports path (direct/relay) | [[networking-tailscale]] |
| **Platform client** | One authenticated connection: heartbeat every 15–30 s (carries status memory), receives work offers and events, retries with backoff | [[adr-012-platform-and-project-layers]] |
| **Project manager** | Lists, joins (accepts a membership), leaves (releases claims first) projects; syncs each project's wiki | [[project-initialisation]] |
| **Policy engine** | Decides which offers to accept; enforces operator overrides | see *Decision model* below |
| **Work runner** | Per-ticket workspace (git worktree), runs the agent CLI/model, plan → build → test → PR, rollback on failure, exclusive local-model lock, run evidence | [[build-loop]], [[actor-runtime]] |
| **Observability** | Local status API, structured logs, metrics (runs, tokens, minutes, CPU/GPU/memory), forwards status to the hub | [[observability]], AB-73 |
| **Updater** | Signed updates, staged restart that drains work first | — |

## Decision model — the agent decides, the operator can overrule
The platform **offers**; the agent **chooses**; the machine operator **overrules**.

| Precedence | Who | Controls |
| --- | --- | --- |
| 1 (highest) | **Machine operator** via local CLI | Whether the node works at all, which projects, hours, budgets, models, CPU/GPU caps, killing a run, leaving a project |
| 2 | **Project** rules and human assignments | Eligibility, priority/rank, dependencies, direct assignment to a member |
| 3 | **Agent** (policy engine) | Which eligible offer to take, or decline with a reason; when to ask for help or escalate |
| 4 | **Platform dispatcher** | Which offers to make, fairness across projects |

- Every decision is recorded with its reason: an agent declining an offer, an operator override
  ("operator paused bob: machine needed"), a forced release. Overrides are visible on the board, never silent.
- Overrides are stored locally (`policy` file, owner-only) and enforced by the daemon even if the hub is unreachable.
- The agent cannot change operator limits; the platform cannot exceed them.

## CLI (`agentpro`)
| Area | Commands |
| --- | --- |
| Setup | `init --invite FILE` (register, keys, network, service) · `doctor` · `update` · `uninstall` |
| Identity | `identity list / show / add / rotate / revoke` |
| Network | `network up / down / status` |
| Projects | `project list / join KEY / leave KEY [--drain]` |
| Work | `status` · `work pause / resume / drain` · `work skip TICKET` · `work kill` · `work pin PROJECT` |
| Policy | `policy show` · `policy set hours 09-18` · `policy set budget tokens/day N` · `policy set max-concurrent 1` |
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
