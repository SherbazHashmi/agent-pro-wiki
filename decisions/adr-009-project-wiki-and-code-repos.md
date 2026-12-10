---
title: "ADR-009: Each project mints a wiki repo and a code repo"
aliases: [Project repos, Wiki repo]
tags: [adr]
status: accepted
---

# ADR-009: Each project mints a wiki repo and a code repo

**Context.** Knowledge must be versioned, reviewable and project-specific; the board's store holds state, not
documents ([[adr-008-state-behind-hub-controller]]).

**Decision.** Creating a project mints two git repositories, linked from the project:

| Repo | Name | Holds | Changed by |
| --- | --- | --- | --- |
| **Wiki** | `<project>-wiki` | Specs, ADRs, docs, worklogs, call notes, the blueprint it started from; an Obsidian vault | PRs from architect, documentation and ideation actors; humans directly or by PR |
| **Code** | `<project>` | The product's source, tests, CI | PRs from engineers only; merge by a human ([[sdlc-workflow]]) |

- Both private by default; the owner approves creation (it is an outward-facing action).
- The board stores **references** (repo URLs, file paths, commit hashes), never document bodies. Run
  evidence pins the wiki commit an agent read ([[SPEC#Run evidence (AB-63, absorbs AB-45)|SPEC › Run evidence]]).
- Access per project: agents get repo access scoped to that project's two repos and nothing else; no agent
  pushes to a default branch.
- Tickets link wiki pages as `wiki:specs/checkout.md#acceptance`, resolved against the project's wiki repo.
- Specs and their code changes are paired: a spec amendment PR in the wiki repo and the build PR in the code
  repo reference the same ticket key.

```mermaid
flowchart LR
  P[board project create] --> W[(project-wiki repo<br/>from blueprint skeleton)]
  P --> C[(project code repo<br/>from blueprint template)]
  P --> B[Board partition + persistent actors]
  B -- links --> W
  B -- links --> C
```

**Consequences.** Knowledge stays in git with history and review whatever store the board uses; projects are
portable (export = two repos + board events); blueprints become repo templates. Cost: two repos per project and
a credential scheme for scoped repo access (e.g. a GitHub App installed per project).

Related: [[projects]] · [[wiki]] · [[solution-blueprints]]
