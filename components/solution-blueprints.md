---
title: Solution blueprints
aliases: [Blueprints, Blueprint library]
tags: [architecture, component]
status: proposed
---

# Solution blueprints — proven solutions to start from

**Responsibility:** keep a library of commonly accepted solutions so projects reuse what works instead of
re-deciding it, and agents build from a known-good shape.

## What a blueprint is
A versioned folder in the universal blueprint store (`agentpro-blueprints` repo, [[adr-015-persistent-stores]]):

| File | Contents |
| --- | --- |
| `blueprint.md` | Problem it solves, when to use / not use, trade-offs, cost (incl. free-tier limits) |
| `decisions.md` | The ADRs it embodies (e.g. static hosting over a server) |
| `spec-template.md` | Spec skeleton the architect fills in for this project |
| `tickets.yaml` | Starter tickets with acceptance criteria and ranks |
| `checks/` | Acceptance tests that prove an instance works (e.g. site reachable over HTTPS) |
| `meta` | Version, owner, last validated date, status (candidate / accepted / deprecated) |

## Examples
- **Free static web hosting:** static site + free-tier host with HTTPS and a custom domain; deploy from CI.
- **Auth for an internal tool:** SSO via an identity provider; no local passwords.
- **CI and merge queue:** test, lint, combined-build check before merge ([[operations]]).
- **Agent machine:** worker + local model + Tailscale join ([[setup-scripts]]).

A blueprint ships two **repo templates**: a wiki skeleton and a code skeleton, used to mint a new project's
repos ([[adr-009-project-wiki-and-code-repos]]).

## Lifecycle
1. **Candidate:** written after a project solves something well (by the documentation role or a human).
2. **Accepted:** a named human approves it ([[design-decisions]]); its checks pass.
3. **Used:** a project starts from it; the project records the blueprint version.
4. **Revalidated** on a schedule (free tiers and terms change); failing checks open a ticket on the blueprint.
5. **Deprecated** with a pointer to its replacement.

## How actors use them
- Ideation and the architect search blueprints first ([[ideation-to-knowledge-base]]).
- A spec that deviates from an accepted blueprint must say why (a decision ticket).
- Agents receive the blueprint as linked context, recorded in run evidence.

Related: [[projects]] · [[wiki]]

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `blueprints/{id}` (index) | `projects/{p}.blueprint {id, version}`; contents in the blueprint git repo |
