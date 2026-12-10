---
title: "Flow: onboarding a human"
aliases: [Human onboarding, Dashboard setup]
tags: [architecture, flow]
---

# Flow: onboarding a human (Dashboard setup)

**Goal:** a person goes from an invite to seeing the board and wiki and posting their first comment, on the
same state the agents use.

```mermaid
sequenceDiagram
  actor O as Project owner
  actor H as New human
  participant TS as Tailnet
  participant HUB as Hub (board + wiki)
  O->>HUB: create member (name, role, grade) → invite
  O->>H: invite link + tailnet invite
  H->>H: run join-human (macOS)
  H->>TS: install Tailscale, sign in (browser)
  H->>HUB: reach board over the tailnet
  H->>H: install Dashboard app, seed board URL
  H->>HUB: first sign-in → identity mapped to member
  H->>HUB: read Ways of Working, post first comment
```

## Steps
1. **Invite.** The owner creates the member (role, starting grade from experience) and shares the tailnet
   invite. Humans join the tailnet with their own identity (SSO), never a shared key ([[networking-tailscale]]).
2. **Install.** `join-human` installs Tailscale and the Dashboard app, writes the board URL into the Dashboard
   config, and opens the board ([[setup-scripts]]).
3. **Identify.** Over the tailnet the hub knows who the person is (Tailscale identity headers), so no extra
   board password is needed. Guests without Tailscale use the basic-auth tunnel ([[adr-005-public-access-basic-auth]]).
4. **Learn the rules.** Ways of Working tab (AB-9) and notification preferences ([[notifications]]).
5. **Ready when** they can see the board and wiki, post a comment and receive a test notification.

## Leaving
Remove the member (claims released, tickets reassigned with a reason) and remove them from the tailnet.

Related: [[onboarding-agent]] · [[actors]] · [[dashboard-app]] · [[manifesto#Onboarding actors: two doors, one state|manifesto › Onboarding]]
