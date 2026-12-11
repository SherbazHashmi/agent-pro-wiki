# Plan: split the repo into host and runner

Ticket AB-155. Design: [host-and-runner](../docs/architecture/host-and-runner.md). Update **Progress** after every step and push.

## If you are taking over (another Claude account)
Paste this: *"Read `~/Dashboard-Workspace/projects/agent-pro/wiki/plans/repo-split.md` and carry on from the first unticked step."*

Rules sherbaz set:
- Claude does this refactor, not the local build agent. **No agent builds until it is finished.**
- Make no mistakes: test every piece, in clean machines or containers where needed.
- sherbaz prefers short, plain replies.

Before touching anything:
- Read this page, then `git log` on branch `repo-split` of https://github.com/SherbazHashmi/agent-pro.
- Work in a separate worktree, never in `~/dashboard`: agents commit there.
- Check nothing is running: `pgrep -fl "local-coder-queue|scrum-master-pilot|advanced-ai-agent"`. A
  `local-coder-queue` with an empty queue belongs to sherbaz's own terminal: leave it. Put nothing in its queue.
- The live board runs from `~/Library/Application Support/agent-pro/host/current` (port 3030), database
  `~/Dashboard-Workspace/projects/agent-pro/board`. Back it up before any change (`sqlite3 … ".backup …"`).
- Ask sherbaz before: merging a pull request, deleting anything, or sending anything public.

## What moves where
| From | To |
| --- | --- |
| `config/board/` server, database, projects, team, web pages, notifier, scrum master rules | `host/board/` |
| `config/bin/` scrum-master-pilot, advanced-ai-agent, lead-agent-qa, auto-merge, night-watch, agent-team, board-tunnel | `host/bin/` |
| `config/board/board_cli.py` (HTTP client) | `shared/board_cli.py`; its `project` commands stay on the host |
| `config/board/` runner, worker, model, agentcfg, kb, `agents/` | `runner/agent/` |
| `config/bin/` local-coder, local-coder-queue, agent-plan; `config/agents/aider` | `runner/agent/` |
| `src/`, `src-tauri/`, `package.json` …, the rest of `config/` | `runner/dashboard/` |
| `docs/architecture` | the wiki repo (done; PR 10) |
| new | `host/setup/`, `runner/setup/{macos,linux,windows}/`, a check that neither side imports the other |

## Progress
### 0. Make it safe
- [x] Agents stopped: scrum master and advanced agent. Queue empty; AB-40 and AB-50's steps moved to `skipped/`
- [x] Board backed up: `~/Dashboard-Workspace/backups/board-before-split-2026-12-11.db`

### 1. Architecture
- [x] Vision written down and checked against every request: `host-and-runner.md`, ADR-021
- [x] Old pages that disagree are marked

### 2. Split the code (branch `repo-split`, draft PR 12; includes PR 10 and PR 11)
- [x] Baseline before moving anything: 437 Python tests pass
- [x] Everything moved with history, every path fixed
- [x] 445 tests pass from a fresh clone (437 + 8 new), plus the app's own
- [x] Test that neither side imports the other

### 3. Setup scripts
- [x] `host/setup/macos/host-setup`: install, update, rollback, uninstall; tested in a clean home folder
- [x] `runner/setup/macos` builds the app and checks a Mac is ready; Linux and Windows stop with "not supported yet"
- [x] `Dashboard.app` builds and loads its default config
- [ ] Linux and Windows placeholders run in clean containers. Docker hung behind a macOS pop-up; waiting for sherbaz

### 4. Agent Pro as its own project
- [x] Tickets' docs links open the project's wiki
- [x] [switch-over.sh](switch-over.sh) moves the board into `projects/agent-pro/board`; rehearsed on a copy of the real
      tickets, with and without a failure

### 5. Cleanse the tickets
- [x] 33 ticket texts repointed
- [x] Closed as built or replaced: AB-6, 7, 9, 10, 11, 12, 52, 58. Firebase tickets (AB-92 to 98, 100, 101) set to low

### 6. Switch over: needs sherbaz's yes
- [x] Draft pull request: https://github.com/SherbazHashmi/agent-pro/pull/12
- [x] sherbaz approves the merge and the switch-over
- [x] Merge PR 12 (PRs 10 and 11 are inside it). AB-42 to done
- [x] sherbaz stops the idle builder in their terminal: its folder `config/board` is about to move
- [x] In `~/dashboard`: `git fetch && git merge origin/main`. Leave its untracked files (`config/bin/board-tunnel`, `config/services/board-tunnel.json`, `agent-pro/`) alone
- [x] `plans/switch-over.sh ~/dashboard`
- [x] Check :3030 and the ngrok address: all tickets there, a wiki link opens. Undo: `~/dashboard/host/setup/macos/host-setup rollback`
- [x] Replace the old cards in `~/.config/dashboard/services/`: `agent-board.json`, `setup-agent-board.json` (back them up first; the old ones would reinstall the old board)
- [x] AB-155 to done
- [ ] Restart agents: `host/bin/agent-team --repo ~/dashboard`, once sherbaz says so
- [ ] Next: AB-160 (settings), then AB-136 (sign-in)
- 2026-12-11 19:02: merged (f16e64b) and switched over from a separate worktree, because the builder in sherbaz's terminal was still running in `~/dashboard`. 160 tickets, all there; the public address still asks for a login.
- The old Dashboard cards are in `~/Dashboard-Workspace/backups/dashboard-cards-2026-12-11/`. `~/dashboard` still has old generated files (`src-tauri/`, `node_modules/`, `dist/`): safe to delete with sherbaz's OK.
