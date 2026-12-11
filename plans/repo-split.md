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
- The live board runs from `~/.config/dashboard/board` (old code, port 3030), database
  `~/Dashboard-Workspace/board/agent-board`. Back it up before any change (`sqlite3 … ".backup …"`).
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

### 2. Split the code (branch `repo-split`, from `agent-board`)
- [ ] Baseline: all tests pass before moving anything (record the count)
- [ ] Merge branch `wiki-repo` in (PR 10)
- [ ] `git mv` everything in the table, history kept
- [ ] Fix every path: Makefile, Rust config embedding, scripts, service cards, docs
- [ ] Host tests, runner tests and cross-side tests all pass; the total matches the baseline
- [ ] Check added: neither side imports the other

### 3. Setup scripts
- [ ] `host/setup/macos`: install, update, uninstall the board; never touches existing data
- [ ] `runner/setup/macos` builds the Dashboard; `linux` and `windows` stop with "not supported yet"
- [ ] Tested: host from a clean home folder on another port; Linux scripts in a clean container; Windows script parses
- [ ] `Dashboard.app` builds and its seeded config loads without errors

### 4. Agent Pro as its own project
- [ ] Board data in `projects/agent-pro/board`, next to `wiki` and `code`; the project record points at all three
- [ ] The board opens wiki pages linked from tickets
- [ ] Tested on a copy of the database first

### 5. Cleanse the tickets
- [ ] Open tickets' file paths point at `host/…`, `runner/…` or the wiki
- [ ] Tickets replaced by newer ones are marked as such

### 6. Switch over
- [ ] Draft pull request open
- [ ] Live board moved to the new code and data; checked on :3030 and ngrok; rollback steps written here
- [ ] sherbaz approves the merge; agents restarted from the new paths

## Notes
