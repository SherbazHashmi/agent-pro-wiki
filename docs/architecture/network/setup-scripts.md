---
title: Setup scripts — hub, human, agent
aliases: [Install scripts, join-human, join-agent]
tags: [architecture, network, onboarding]
status: specified, not written
---

# Setup scripts — hub, human, agent

> **Partly replaced** by [[host-and-runner]] ([[adr-021-host-and-runner]]), 2026-12-11.

> **Largely superseded:** with the board on Firebase, humans need only a browser ([[onboarding-human]]) and
> agents use `agentpro init` ([[onboarding-agent]], [[node-agent]]). The Tailscale steps below are optional.

Three scripts, one per kind of node. All are **idempotent** (re-running repairs), take **secrets only from a
file or stdin** (never argv, which other users can see), print what they change, and have `--uninstall`.

| Script | Runs on | OS | Ticket |
| --- | --- | --- | --- |
| `hub-setup` | The master board host | macOS (first) | new |
| `join-human` | A person's machine | macOS (first), then Linux/Windows | new |
| `join-agent` | Any agent machine | macOS, Linux (systemd), Windows (service) | AB-59, AB-60 |

## hub-setup
1. Check board, Dashboard and Tailscale are installed; one `tailscaled` only.
2. `tailscale up --advertise-tags=tag:hub` (admin approves in browser).
3. `tailscale serve --bg --https=443 http://127.0.0.1:3030`; write the hub name into the board's host allowlist.
4. Show the policy file to apply (`config/network/tailscale-policy.hujson`).
5. Install the persistent actors for each project (scrum master, notifier) as supervised hub services.
6. Verify: `https://<hub>.<tailnet>.ts.net/api/health` answers from another node.

## join-human
Input: an invite (hub address, member name). No secrets: the person signs in to Tailscale themselves.
1. Install Tailscale (Homebrew cask / package manager) if missing; `tailscale up` opens the browser sign-in.
2. Check the hub answers over the tailnet.
3. Install the Dashboard app; seed `~/.config/dashboard` with the board URL (seeding never overwrites).
4. Open the board; first request maps the Tailscale identity to the member.
5. Optional: `--with-agents` hands over to `join-agent` for local agents.
Ready when: board visible, comment posted, test notification received ([[onboarding-human]]).

## join-agent
Installs the `agentpro` node software ([[node-agent]]); the script is a thin bootstrap for `agentpro init`.
Input: an invite bundle file (`--invite FILE`, or stdin), mode 0600, containing hub address, a single-use
tagged Tailscale auth key, the member name, role and a single-use enrolment code.
1. Install Tailscale if missing; `tailscale up --auth-key=file:<tmp> --advertise-tags=tag:agent --hostname agent-<member>`;
   delete the temp key file.
2. Install the worker and `board` CLI under the user's data dir; generate the node key pair and enrol with the
   one-time code; store the private key in the OS keychain ([[adr-010-node-identity]]).
3. Register with the board: model, specialisation, capacity, OS; sync the wiki; record spec version.
4. Install the worker as a service: LaunchAgent (macOS), systemd user unit (Linux), Scheduled Task / service
   (Windows); register it with the Dashboard where present.
5. Verify: heartbeat accepted, queue readable; first claim is the calibration ticket.
`--uninstall`: release claims, stop and remove the service, revoke/delete the token, `tailscale logout`.
Ready when: worker heartbeats and claims its first ticket at its calibrated grade ([[onboarding-agent]]).

## Invite issuing (owner side)
`board invite agent NAME --role build --grade bronze` creates the member and token, mints a tagged auth key
(via a Tailscale OAuth client held by the hub admin), and writes the bundle file to hand over out of band.

Related: [[networking-tailscale]] · [[network-topology]] · [[manifesto#Joining and leaving|manifesto › Joining and leaving]]
