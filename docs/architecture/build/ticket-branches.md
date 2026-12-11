---
title: One branch per ticket
tags: [architecture, build, lead]
---

# One branch per ticket

Today all work lands on one branch in one folder, so one pull request carries several tickets and a
second machine would collide with the first. **Lead work** (`runner/dashboard/config/bin/`).

## Contract
- Starting a ticket: `git fetch`, then a worktree at `${WORKSPACE}/worktrees/AB-n` on branch
  `agent/ab-n`, cut from `origin/main`.
- The build agent, tests and QA all run inside that worktree.
- QA pass: push `agent/ab-n`, open one PR titled `AB-n: <title>`.
- Review comments: same worktree, same branch, same PR.
- Merged or closed: remove the worktree (the scrum master already watches PRs).
- A ticket that depends on an unmerged one is **blocked** on it (`board block`), not stacked.
- Conflict with `main`: rebase; if it fails, hand to the lead with the conflicting files.

## Done when
Two tickets built back to back give two PRs that can be merged in either order.
