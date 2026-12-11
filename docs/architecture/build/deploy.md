---
title: Deploy
tags: [architecture, build, decision]
status: decided
---

# Deploy: merge → live

**Decided 2026-12-11: Firebase** (Hosting + functions), because it covers sign-in and data and
matches the planned board. Built **after** the foundational board and projects.

## Shape
- Each project repo has `deploy.yml` (GitHub Actions) that runs tests, then deploys on merge to `main`.
- Secrets live in GitHub's secret store, added by a person.
- The deployed URL is posted on the ticket.
