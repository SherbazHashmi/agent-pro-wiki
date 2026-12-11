---
title: Host API: signing in
tags: [architecture, build, api]
status: draft
updated: 2026-12-11
---

# Signing in (S1–S10)

Shared rules, tables and caller letters: [README](README.md). Needs the settings file (AB-160).

## S0. Setting up the GitHub App (once)
`GET /setup/github` shows the **Create GitHub App** button, only while no app is set up (otherwise `404`). It posts a
manifest to GitHub with a one-time `state`. GitHub returns to `GET /setup/github/done?code&state`, and the host swaps
the code at `POST https://api.github.com/app-manifests/{code}/conversions`.

**Guard:** the new app's owner must be `BOARD_OWNER_GITHUB`, or the result is thrown away. Otherwise a stranger who found
the page first could set up sign-in with their app.

| State change | |
| --- | --- |
| Settings file | App id, client id, client secret and private key written, file mode 0600 |

Manifest: `public: false`, no webhook, no permissions, `callback_urls` = each `BOARD_PUBLIC_URLS` + `/auth/github/callback`.
The `201` response has `id`, `owner`, `client_id`, `client_secret` and `pem`.

## S1. `GET /auth/github/start?next=/` — start signing in
Caller: anyone. Redirects to GitHub with `client_id`, `redirect_uri`, `state` and an S256 `code_challenge`. Also sets a
10-minute `state` cookie, so only this browser can finish. `next` must be a path on this site starting with one `/`.

| State change | |
| --- | --- |
| `login_attempts` | New row, expires in 10 minutes |

## S2. `GET /auth/github/callback?code&state` — finish signing in
Caller: anyone. The state must match both the cookie and a row that hasn't expired. The host swaps the code, calls
`GET https://api.github.com/user` for `id`, `login` and `name`, then forgets GitHub's token.

| GitHub id is | State change | Result |
| --- | --- | --- |
| An active user | `users`: refresh `github_login`, `name` | Signed in |
| `BOARD_OWNER_GITHUB`, and no host owner yet | New `users` row, `host_owner = 1` | Signed in |
| On an open, unexpired invite | New `users` row; `invites.status` → used | Signed in |
| A removed user with a new open invite | `users.status` → active; `invites.status` → used | Signed in |
| Anything else | None | `403 not_invited`: a page saying who to ask |

Always: the `login_attempts` row is deleted. When signed in: new `sessions` row (`browser`, 30 days), and a cookie that is
`HttpOnly`, `SameSite=Lax`, `Path=/`, and `Secure` unless on localhost. Then go to `next`.

A new handle is the GitHub name in lower case, with disallowed characters dropped; if taken or not valid, add `-2`, `-3`….

## S3. `POST /api/v1/sign-out`
Caller: P. `204`. State change: this `sessions` row deleted.

## S4. `GET /api/v1/me`
Caller: P, M or A. No state change.
```json
{"caller": "person", "handle": "sherbaz", "name": "Sherbaz", "github_login": "SherbazHashmi",
 "host_owner": true, "projects": [{"slug": "agent-pro", "role": "owner"}],
 "to_approve": 1}
```
`to_approve` counts pending requests in projects they own: the number on the board's Approvals badge.

## S5. `POST /api/v1/device-codes` — ask for a short code
For the CLI, the Dashboard and new machines. Caller: anyone, 10 a minute per address (then `429 slow_down`).
```json
{"purpose": "machine", "install_id": "5f0c…", "machine_name": "Sherbaz's MacBook", "system": "macos"}
```
`purpose: "person"` needs no other fields. → `201`
```json
{"device_secret": "…", "code": "KQTX-7M4P", "verify_url": "https://HOST/approve", "expires_in": 600, "interval": 5}
```
| State change | |
| --- | --- |
| `device_codes` | New row, `waiting`, 10 minutes |

Codes use 8 letters and digits, leaving out look-alikes (0, O, 1, I).

## S6. `POST /api/v1/device-codes/{code}/approve` (or `/decline`)
Caller: P, **browser cookie only**. The page must show the machine's name and "Only approve a code you started yourself".
`GET /api/v1/device-codes/{code}` returns what the page shows.

| State change | |
| --- | --- |
| `device_codes` | `waiting` → `approved` with `user_id`, or → `declined` |

Errors: `404` unknown, `410 expired`, `409 already_decided`. Ten wrong codes in 10 minutes locks that person out of S6 for
10 minutes (`429`).

## S7. `POST /api/v1/device-codes/claim` — collect the result
Caller: whoever has `device_secret`, sent in the body. The CLI calls it every 5 seconds.

| Code is | Result |
| --- | --- |
| waiting | `202 {"status": "waiting"}` |
| declined | `403 declined` |
| expired, used or unknown | `410 expired` |
| approved, `person` | `201 {"token": "ap_p_…", "expires_in": 3600}` |
| approved, `machine` | `201 {"machine_id": "mch_…", "token": "ap_m_…"}` |

| State change | When approved |
| --- | --- |
| `device_codes` | `approved` → `used` |
| `sessions` | `person`: new row, `cli`, 1 hour |
| `machines` | `machine`: found by (`user_id`, `install_id`)? Update name, system and `secret_hash`, so the old token stops. Not found: new row. Found but removed: refuse with `409 machine_removed`, and the runner makes a new `install_id` |

## S8. `POST /api/v1/invites` — invite someone to the host
Caller: H. `{"github_login": "alex"}` → `201 {"id", "github_login", "expires"}`. The host looks the name up on GitHub and
stores the **numeric id**, so the invite can't be used by someone who later takes that name.

| State change | |
| --- | --- |
| `invites` | New row, `open`, 14 days. An open one for that id is returned instead; an expired one becomes `cancelled` first |

Errors: `404 no_such_github_user`, `409 already_here`.

## S9. `GET /api/v1/invites`, `DELETE /api/v1/invites/{id}`
Caller: H. Delete: `open` → `cancelled`.

## S10. `DELETE /api/v1/users/{id}` — remove someone from the host
Caller: H. `204`. Errors: `409 last_owner` if they are the host owner or the only owner of a project.

| State change | |
| --- | --- |
| `users` | `status` → removed |
| `sessions` | Theirs deleted |
| Each project | As [J14](joining.md#j14-delete-apiv1projectsslugpeopleuser_id) |
| Each machine | As [M3](machines.md#m3-delete-apiv1machinesid) |
