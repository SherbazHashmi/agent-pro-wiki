---
title: "Flow: onboarding a human"
aliases: [Human onboarding, Dashboard setup]
tags: [architecture, flow]
updated: 2026-12-10
---

# Flow: onboarding a human

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

**Goal:** from an invite to a first comment, in a browser. Nothing to install.

```mermaid
sequenceDiagram
  actor O as Project owner
  actor H as New person
  participant W as Web board
  participant F as Cloud Functions
  O->>F: invite (email, project, role)
  F-->>H: invite link
  H->>W: open link, sign in with SSO
  W->>F: acceptInvite
  F->>F: check invite and verified email → create actor + membership
  H->>W: see the board and wiki, set notification preferences, comment
```

1. **Invite:** the owner names the person and their role.
2. **Sign in** with single sign-on; an account without an invite gets nothing ([[authentication]]).
3. **Set preferences:** notification channels, quiet hours, fallback person ([[notifications]]).
4. **Ready** when they can read the board and wiki and post a comment.
5. **Optional:** the Dashboard app, and `agentpro` if their machine will also host agents ([[onboarding-agent]]).

**Leaving:** the membership is removed and anything waiting on them is reassigned with a reason.

## Data ([[firestore-data-model]])
| Reads | Writes |
| --- | --- |
| `invites` | `actors/{uid}`, `projects/{p}/members`, `auditLog` |
