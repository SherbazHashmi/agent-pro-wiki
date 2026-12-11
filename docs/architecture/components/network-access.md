---
title: Network access
aliases: [Tunnel, Overlay, Identity]
tags: [architecture, component]
status: tunnel built (AB-53); overlay and tokens planned
---

# Network access — people and machines

| Who | Path | Auth |
| --- | --- | --- |
| Humans on the web | ngrok tunnel → board (`config/bin/board-tunnel`) | Basic auth ([[adr-005-public-access-basic-auth]]) |
| Agents on other machines | Tailscale tailnet → board ([[networking-tailscale]]) | Overlay identity + per-agent token (AB-57, AB-58) |
| Operators | Tailscale SSH to the host | Tailnet identity |

- The board stays bound to localhost; the tunnel rewrites Host to `localhost:3030`
  ([[SPEC#Operations and delivery (epic AB-55)|SPEC › Public access]]).
- Never expose the board without auth: the tunnel refuses to start without a login.
- Next: per-member tokens so identity is not a header anyone can set (AB-57).

Source: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md) · [[manifesto]] (Joining the swarm; Onboarding)
Topology and design: [[network-topology]] · [[networking-tailscale]] · [[setup-scripts]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `sessions`, `actors/{a}/nodes` (functions only) | `auditLog` |
