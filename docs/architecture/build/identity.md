---
title: Identity and sign-in
tags: [architecture, build]
status: accepted
updated: 2026-12-11
---

# Identity: people, machines and agents

sherbaz, 2026-12-11: GitHub sign-in; machines and agents have their own identities; **agents' commits are the agents',
not sherbaz's account**. Replaces the Firebase sign-in ([[authentication]], [[adr-017-unified-identity]]) for now.

## Who is who
| | Proves who it is with | Given by | Ended by |
| --- | --- | --- | --- |
| **Person** | GitHub sign-in, matched on GitHub's numeric user id (usernames change) | The owner invites their GitHub name; it is tied to the id at first sign-in | The owner |
| **Machine** | A random secret in its keychain; the host keeps only a hash | A signed-in person approves it once | Its owner or the host's owner; ends its agents' tokens too |
| **Agent** | Its own token, one per project; the host keeps only a hash | The host, to an approved machine | As above; moving to another machine ends the old one |

Every request is exactly one of these, or is refused. `X-Board-As` and `--as` stop counting. Tailscale decides which
machines can reach the host, never who they are.

## The GitHub App signs people in
The host reads the GitHub user id, then throws GitHub's token away. Agents don't use this app: each machine has its own
GitHub account ([[machine-lifecycle]], sherbaz's choice, 2026-12-11).

Setting it up: the board shows a **Create GitHub App** button. The person presses it and confirms on GitHub, which hands
the app's secrets straight to the host, so nobody copies or pastes one.
The secrets go in the host's settings file (AB-160).

- Sign-in: web flow with PKCE and `state`; exact callback addresses (localhost, Tailscale, ngrok; GitHub allows 10).
- The setup button works only while no app is set up. The first owner is named in the host's settings, never "whoever
  signs in first".
- Webhooks off, and no access to anyone's repos.

## Signing in without a browser on that machine
One mechanism for the CLI, the Dashboard and new machines: the host shows a short code, the person opens the board in any
browser (a phone works), signs in and approves that code. Codes last 10 minutes and work once.

## Commits and pull requests
| | Shows on GitHub as |
| --- | --- |
| Commit | The agent: `Priya (build-agent)`, with its machine account's address |
| Push and pull request | The machine's GitHub account |
| Merge | The person who merged, or sherbaz's account in away mode |

- Scripts use only the machine account: nothing in command arguments or remote URLs.
- Until a machine has an account, the address is `<agent>@agents.invalid` and pushes are still the person's.
- Anyone can type any author name in git; the account that pushed is the proof.
- **sherbaz can approve agents' pull requests**, since GitHub only stops you approving your own. Protecting `main` is in
  [[machine-lifecycle]].
- Old commits keep sherbaz's name. Rewriting public history would break every clone.

## Limits
- An agent running under a person's own macOS account could still reach that person's saved logins if it tried. A
  separate macOS account or a container for agents is the real fix.
- New repos are created with the owner's GitHub login.

## Order
1. Agents' names on commits (AB-147 part 2): built, pull request 13
2. Settings file (AB-160)
3. Create GitHub App button, sign-in, and code approval (AB-136)
4. Machine and agent tokens; move today's agents onto them (AB-57)
5. Machines' GitHub accounts; protect `main` (AB-86)
6. Turn off the ngrok login (AB-137), once the owner confirms

## `actors.py` today
One row per actor in the platform database: `id`, `kind` (human or agent), `name`, `email`, `status` (active or revoked).
It needs a GitHub id for people, email made optional, and a `machine` kind.
