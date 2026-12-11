# Sign-in, machines, agents and queues: where it is up to

Updated 2026-12-11. For whoever carries on.

| | State |
| --- | --- |
| [PR 14](https://github.com/SherbazHashmi/agent-pro/pull/14) `board-fixes`: scorecard error, team, links | Merged 2026-12-11; live |
| [PR 15](https://github.com/SherbazHashmi/agent-pro/pull/15) `sign-in`: everything else (includes 14) | Merged 2026-12-11; live |
| [PR 16](https://github.com/SherbazHashmi/agent-pro/pull/16): `ONBOARDING.md` for new machines | Merged 2026-12-11 |
| [PR 17](https://github.com/SherbazHashmi/agent-pro/pull/17): agents from the web and the Dashboard; models | Merged 2026-12-11; board and Dashboard app updated |

Specs: [API](../docs/architecture/build/api/README.md), [queues](../docs/architecture/build/api/queue.md),
[agents at work](../docs/architecture/build/agents-at-work.md).

## Not tried for real yet
A real GitHub sign-in; the new agents on a real model; a second machine; the Dashboard's "My agents" card on screen.

## Switching over (AB-57), with Sherbaz
1. ~~`make host-install`.~~ Done 2026-12-11 (`2f2b860`). Nothing changes yet.
2. ~~Set `BOARD_OWNER_GITHUB` and `BOARD_PUBLIC_URLS`~~ (done); press *Create GitHub App*.
3. Sherbaz signs in, then `agentpro init` on the host Mac and adds agents; they join seats: scrum-master-1,
   builder-1, qa-1, supervisor-1.
4. ~~`BOARD_REQUIRE_SIGN_IN=1`.~~ Done 2026-12-11, with Tailscale sharing (tailnet only; undo: `tailscale serve --https=443 off`). For the older scripts (`host/bin`, `board_cli.py`) also set, in their LaunchAgent,
   `BOARD_PROJECT=agent-pro` and `BOARD_TOKEN_COMMAND="<checkout>/runner/agent/bin/agentpro token agent-pro"`.
5. Agents stay off until Sherbaz says.

## Left
- [x] Token support in `board_cli.py` and `host/bin` scripts
- [ ] Show an agent's project list in the Dashboard with add and remove (web and CLI have them)
- [ ] Windows: merged (pull request 18), not yet tried on a real PC. Claude Code on the PC carries on from `WINDOWS.md` in the code repo
- [ ] Linux background service
