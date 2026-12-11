# Sign-in, machines, agents and queues: where it is up to

Updated 2026-12-11. For whoever carries on.

| | State |
| --- | --- |
| [PR 14](https://github.com/SherbazHashmi/agent-pro/pull/14) `board-fixes`: scorecard error, team, links | Waiting for Sherbaz to merge, then `make host-install` |
| [PR 15](https://github.com/SherbazHashmi/agent-pro/pull/15) `sign-in`: everything else (includes 14) | Built and tested; waiting for review and merge |

Specs: [API](../docs/architecture/build/api/README.md), [queues](../docs/architecture/build/api/queue.md),
[agents at work](../docs/architecture/build/agents-at-work.md).

## Not tried for real yet
A real GitHub sign-in; the new agents on a real model; a second machine; the Dashboard's "My agents" card on screen.

## Switching over (AB-57), with Sherbaz
1. Merge 14 and 15; `make host-install`. Nothing changes yet.
2. Set `BOARD_OWNER_GITHUB` and `BOARD_PUBLIC_URLS`; press *Create GitHub App*.
3. Sherbaz signs in, then `agentpro init` on the host Mac and adds agents; they join seats: scrum-master-1,
   builder-1, qa-1, supervisor-1.
4. `BOARD_REQUIRE_SIGN_IN=1`. From here the old `X-Board-As` scripts (`host/bin`, `board_cli.py`) stop working.
   **They still need token support first.**
5. Agents stay off until Sherbaz says.

## Left
- [ ] Token support in `board_cli.py` and `host/bin` scripts (blocks step 4)
- [ ] Show an agent's project list in the Dashboard with add and remove (web and CLI have them)
- [ ] Windows and Linux background service
