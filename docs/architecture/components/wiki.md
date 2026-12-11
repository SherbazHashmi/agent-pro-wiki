---
title: Wiki
aliases: [Knowledge base]
tags: [architecture, component]
status: planned (AB-8)
---

# Wiki — the state of the knowledge

**Responsibility:** specs, decisions, how-tos and worklogs, versioned in git as Markdown, in a **wiki repo
per project** (`<project>-wiki`, an Obsidian vault) minted with the project ([[adr-009-project-wiki-and-code-repos]]).
The board stores links and commit hashes, never page bodies.
Separate from the [[pm-board]]: the board says *what is happening*, the wiki says *what is true and why*.

## Interfaces
- Tickets carry a `docs` field linking pages; the board renders them read-only at `/docs/…` (AB-8, AB-43, AB-44).
- Agents receive the linked sections as context, and record which ones in their run evidence
  ([[SPEC#Run evidence (AB-63, absorbs AB-45)|SPEC › Run evidence]]).
- Plans are appended to `docs/worklog/AB-<n>.md` ([[SPEC#Plan before work (applies to every agent)|SPEC › Plan before work]]).

## Writers
[[ideation-agent]] (from calls), architect (specs), documentation role (after merge), humans.

## Open questions
- Context versioning across a ticket's life: a spec that changes mid-build (AB-63).
- Storage: this repo holds what was `docs/architecture` in the code repo. `${WORKSPACE}/docs` (specs, worklogs)
  has not moved yet; SPEC.md stays with the code.

Source: [SPEC.md](https://github.com/SherbazHashmi/agent-pro/blob/main/config/board/SPEC.md) · [[manifesto]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `projects/{p}.repos.wiki`, `tickets/{n}.docs` | Page content stays in git; board holds `{path, heading, commit}` references and the `decisions` index |
