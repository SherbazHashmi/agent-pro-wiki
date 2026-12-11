---
title: Dashboard app
aliases: [Dashboard, Human door]
tags: [architecture, component]
status: built
---

# Dashboard app — the human door

**Responsibility:** the human's control surface: the board UI, plus starting/stopping the local services that
make up an actor's machine (board, tunnel, model servers, workers).

- Tauri 2 + React; behaviour is JSON config in `~/.config/dashboard`, hot-reloaded
  ([ARCHITECTURE.md](https://github.com/SherbazHashmi/agent-pro/blob/main/ARCHITECTURE.md)). The UI never runs commands.
- Each worker and helper is a service card (launchd): board, Board Tunnel, MLX server, agent workers (AB-37).
- The web board ([[SPEC#Front end (static/)|SPEC › Front end]]) is the same state for humans on any device,
  through [[network-access]].
- Machine health on the cards feeds [[observability]].

Future: the same config model on Linux/Windows (AB-61).

Source: [ARCHITECTURE.md](https://github.com/SherbazHashmi/agent-pro/blob/main/ARCHITECTURE.md) · [AGENTS.md](https://github.com/SherbazHashmi/agent-pro/blob/main/AGENTS.md)

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| Local machine status from `agentpro` (not Firebase) | Nothing on the board; host limits are local, with a summary in `hosts/{h}` |
