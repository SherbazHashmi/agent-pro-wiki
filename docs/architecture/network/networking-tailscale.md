---
title: Core networking — Tailscale overlay
aliases: [Tailscale, Networking]
tags: [architecture, network]
status: proposed
---

# Core networking — Tailscale overlay

> **Now optional ([[adr-018-three-planes]]):** with the board on Firebase and wiki/code on GitHub, nodes need
> only outbound HTTPS. Tailscale remains for operations (SSH) and shared local resources, not for reaching the board.

**Proposal:** all nodes (hub, humans, agents) join one Tailscale network (tailnet). The board is published
only inside it. ngrok stays as an optional guest door. Self-hosting option: Headscale with the same clients.

```mermaid
flowchart LR
  subgraph Tailnet
    HUB["hub (tag:hub)<br/>tailscale serve :443 → 127.0.0.1:3030"]
    H["humans (group:humans)<br/>own SSO identity"]
    A["agents (tag:agent)<br/>tagged auth keys"]
    OP["admins (group:admins)"]
  end
  H -->|443| HUB
  A -->|443| HUB
  OP -->|Tailscale SSH| HUB
  G[guest browser] -->|ngrok + basic auth| HUB
```

## Identities and tags
| Who | Joins with | Tailnet identity | Board identity |
| --- | --- | --- | --- |
| Hub host | Admin login, `--advertise-tags=tag:hub` | `tag:hub` | — |
| Human | Their own SSO login (invite) | user, in `group:humans` | Mapped from the `Tailscale-User-Login` header set by `tailscale serve` |
| Agent machine | Single-use, expiring, pre-approved auth key tagged `tag:agent` (ephemeral for throwaway machines) | `tag:agent` | Per-agent board token (AB-57) — tagged nodes carry no user identity |
| Admin | SSO login in `group:admins` | user | — |

## Access policy (ACL sketch)
```jsonc
{
  "groups":    { "group:humans": ["…"], "group:admins": ["…"] },
  "tagOwners": { "tag:hub": ["group:admins"], "tag:agent": ["group:admins"] },
  "grants": [
    { "src": ["group:humans"], "dst": ["tag:hub"], "ip": ["tcp:443"] },
    { "src": ["tag:agent"],    "dst": ["tag:hub"], "ip": ["tcp:443"] }
    // no agent→agent, agent→human or human→agent access: spokes only reach the hub
  ],
  "ssh": [
    { "action": "check", "src": ["group:admins"], "dst": ["tag:hub"], "users": ["autogroup:nonroot"] }
  ]
}
```
The policy file lives in the repo (`config/network/tailscale-policy.hujson`, to be written) and is applied by an admin.

## Publishing the board on the hub
- `tailscale serve --bg --https=443 http://127.0.0.1:3030` → `https://<hub>.<tailnet>.ts.net`, with an
  automatic TLS certificate. The board keeps binding to localhost.
- **Board change needed:** the Host check accepts only `localhost`/`127.0.0.1` today; it must also accept the
  configured hub name (allowlist in board config), and read `Tailscale-User-Login` only when the request came
  through `serve` on loopback ([[pm-board]]).
- Agents still present their board token: the network says *which machine*, the token says *which member*.

## Operations
- **Key hygiene:** auth keys are single-use, expire within hours, and are passed to scripts as a file or stdin,
  never on the command line ([[setup-scripts]]).
- **Leaving:** `tailscale logout` on the spoke, or remove the node in the admin console; ephemeral nodes vanish on their own.
- **Paths:** direct WireGuard links where possible, DERP relays otherwise; nothing to open on routers.
- **Hub today:** the M4 runs two Tailscale daemons (the GUI app and a Homebrew `tailscaled` with Tailscale SSH).
  Consolidate to one before tagging it `tag:hub`.
- **Fallback:** if the tailnet is down, the ngrok guest door still serves humans; agents wait.

## Decision
Proposed by Sherbaz: Tailscale. Alternatives considered: plain WireGuard (manual keys and routing), ngrok for
machines (public exposure, no ACLs), Headscale (self-hosted control server; keep as an exit path).

Related: [[network-topology]] · [[network-access]] · AB-58
