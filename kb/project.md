# Agent Pro
Tags: agent-pro, project

Every agent gets this page before every ticket in this project. Keep it under 4,000 characters and true.

Agent Pro is tooling for building software with people and agents together: a task board, a wiki and a code repo per
project, and local or remote agents that pick up tickets.

- Code: https://github.com/SherbazHashmi/agent-pro (its `AGENTS.md` has the code rules)
- Design and decisions: `docs/architecture/` in this wiki
- Build contract: `host/board/SPEC.md` in the code repo
- **Any screen:** `docs/architecture/design/design-system.md`. Mobile first, tokens only, the CloudMill look

## Build state
As of 2026-12-11. Whoever merges or installs updates this.

| | State |
| --- | --- |
| `main` | Has PRs 14 and 15 (sign-in, machines, agents, project queues), 16 (onboarding) and 17 (agents and models from the web and Dashboard) |
| Live board | Up to date: `aa72f57` (up to PR 17). Sign-in works and isn't required yet |

Turning sign-in on is a separate step: `plans/sign-in.md`.

**A merge doesn't change the live board.** It is a copy, updated only by this, on the host Mac:

    make -C ~/dashboard host-install

- **Only a person, or an agent a person asked, runs it.** It restarts everyone's board. Other machines never need it.
- It installs whatever is in `~/dashboard`, so bring that up to date with `main` first.
- It backs up the tickets, and puts the old version back if the new one doesn't answer. To undo it later:
  `make -C ~/dashboard host-rollback`.
- To see what is live: `readlink ~/"Library/Application Support/agent-pro/host/current"` (ends in the commit).

## How to contribute
1. **Read** the ticket, its comments and its linked pages, and the code's `AGENTS.md`.
2. **Comment your plan** on the ticket before starting, and comment as you go. Unclear or risky? Ask there early.
3. **Work on a branch**, keep the change small, and add tests. `make test` and `make check` must pass.
4. **Open a draft pull request** and hand the ticket to QA. If you're stuck, say what you tried.
5. **Write it up** in `docs/worklog/AB-<n>.md` here. If the design changed, update its page too.

## Rules
- Only a person merges. Never push to the code repo's `main`.
- Never weaken or delete a test to make it pass.
- No secrets in code, tickets or this wiki. The code repo is public.
- `host/` and `runner/` never import each other.
- Commits carry the agent's name, not the machine owner's.
- Only take tickets given to you, and never work on one another agent holds.
- UI changes follow the design system: colours and type from `design/tokens.css` only, phone layout first
  (hamburger menu, full-screen panels), checked at 390px and 1440px wide in dark and light.
