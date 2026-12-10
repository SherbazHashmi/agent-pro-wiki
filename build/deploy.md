---
title: Deploy
tags: [architecture, build, decision]
status: needs a decision
---

# Deploy: merge → live

**Open decision for the human:** where do the apps run?

| Option | Good for | Cost to start |
| --- | --- | --- |
| Static hosting (GitHub Pages, Cloudflare Pages) | Front-end only apps | Free |
| Firebase Hosting + functions | Apps with sign-in and data; matches the planned board | Free tier |
| A container host | Anything | Usually paid |

**Recommendation:** Firebase, with one blueprint, since the platform already plans to use it.

## Shape, whichever is chosen
- Each project repo has `deploy.yml` (GitHub Actions) that runs tests, then deploys on merge to `main`.
- Secrets live in GitHub's secret store, added by a person.
- The deployed URL is posted on the ticket.
