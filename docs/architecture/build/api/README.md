---
title: Host API: shared rules and data model
tags: [architecture, build, api]
status: draft
updated: 2026-12-11
---

# Host API: shared rules and data model

Read this page, then the page your ticket names. Background: [[machine-lifecycle]], [[identity]].

| Page | Calls | Ticket |
| --- | --- | --- |
| [sign-in](sign-in.md) | S1–S10 | AB-136; S8–S10 are AB-88 |
| [machines](machines.md) | M1–M7 | AB-57 |
| [joining](joining.md) | J1–J4, J8, J9 | AB-152 |
| [joining](joining.md), approval | J5–J7 | AB-164 |
| [joining](joining.md), GitHub access | J10–J12 | AB-86 |
| [joining](joining.md), removing | J13–J15 | AB-163 |
| [check-in](check-in.md) | C1; C2–C3 | AB-161; AB-162 |
| [queue](queue.md) | Q1–Q4 | |

**How to use these pages.** Each call has a *State change* table: those rows change, and nothing else. If code and spec
disagree, stop and ask on the ticket.

## Rules for every call
1. Paths start `/api/v1`. JSON in and out. Times are UTC, `2026-12-11T10:00:00Z`.
2. Errors are `{"error": "A plain sentence", "code": "seat_taken"}`. Standard ones, not repeated per call:
   `400 invalid`, `401 not_signed_in`, `403 not_allowed`, `404 not_found`. Use 404, not 403, for something the caller
   shouldn't know exists (another person's machine).
3. **Check, then change, in one transaction.** `BEGIN IMMEDIATE`, check every guard, write, commit. Any failed guard
   changes nothing. Open connections with `PRAGMA foreign_keys = ON`.
4. **Every state change also adds an `audit` row** in the same transaction.
5. **Nothing slow or outside `platform.db` happens inside the transaction.** A project's board is another database and
   GitHub is another service, so write an `effects` row and do it after the commit ([below](#effects)).
6. Safe to repeat: a second identical call returns the same result with `200` and changes nothing.
7. Secrets are shown once, and only their SHA-256 hash is stored. Never in URLs, logs, errors, `audit` or `effects`.
8. Responses never contain local paths or hashes.

## Who is calling
| Short | Caller | Sends | Can do |
| --- | --- | --- | --- |
| **P** | Person | Session cookie, or `Bearer ap_p_…` (CLI and Dashboard, 1 hour) | Anything that is theirs |
| **O** | Person who owns the project | As P | Approve, decline and remove in that project |
| **H** | Person who owns the host | As P | Invite and remove people on the host |
| **M** | Machine | `Bearer ap_m_…` | Its own person's machines and agents; ask to join |
| **A** | Agent | `Bearer ap_a_…` | One project's board, as itself; leave that project |

- **Only a signed-in person approves, declines, invites or removes others.** A machine or agent token gets
  `403 not_allowed`, even if its person owns the project. Otherwise an agent could let itself in.
- Cookie calls that change something also need `X-Board-Client: 1` and an `Origin` in `BOARD_PUBLIC_URLS`.
- Lookup: hash the token, find the row, then check it **and everything above it** is active: agent's project entry →
  agent → machine → person. Any of them ended means `401`.
- Today's calls (`/api/tickets` and so on) use the same lookup. An agent's `?project=` must be its own project; a person
  must be a member of it. `X-Board-As` is ignored once AB-57 switches it off.

## Data model
In `platform.db`. Ids are a prefix and 16 hex characters: `usr_`, `mch_`, `agt_`, `inv_`, `jrq_`.

```sql
CREATE TABLE users (
  id TEXT PRIMARY KEY,
  github_id INTEGER NOT NULL UNIQUE,       -- never changes; github_login can
  github_login TEXT NOT NULL,
  handle TEXT NOT NULL UNIQUE,             -- their name on boards, e.g. sherbaz
  name TEXT NOT NULL,
  host_owner INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
  created TEXT NOT NULL);

CREATE TABLE invites (
  id TEXT PRIMARY KEY,
  github_id INTEGER NOT NULL,
  github_login TEXT NOT NULL,
  invited_by TEXT NOT NULL REFERENCES users(id),
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'used', 'cancelled')),
  created TEXT NOT NULL,
  expires TEXT NOT NULL);
CREATE UNIQUE INDEX one_open_invite ON invites(github_id) WHERE status = 'open';

CREATE TABLE sessions (                    -- browser cookies and ap_p_ tokens
  token_hash TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  kind TEXT NOT NULL CHECK (kind IN ('browser', 'cli')),
  created TEXT NOT NULL,
  expires TEXT NOT NULL);

CREATE TABLE login_attempts (
  state_hash TEXT PRIMARY KEY,
  verifier TEXT NOT NULL,                  -- PKCE
  next TEXT NOT NULL,
  expires TEXT NOT NULL);

CREATE TABLE device_codes (
  secret_hash TEXT PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,               -- what the person sees, e.g. KQTX-7M4P
  purpose TEXT NOT NULL CHECK (purpose IN ('machine', 'person')),
  install_id TEXT, machine_name TEXT, system TEXT,
  user_id TEXT REFERENCES users(id),       -- who approved it
  status TEXT NOT NULL DEFAULT 'waiting'
    CHECK (status IN ('waiting', 'approved', 'declined', 'used')),
  expires TEXT NOT NULL);

CREATE TABLE machines (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  install_id TEXT NOT NULL,                -- made once by the runner, so init twice isn't two machines
  name TEXT NOT NULL,
  system TEXT NOT NULL CHECK (system IN ('macos', 'linux', 'windows')),
  secret_hash TEXT UNIQUE,
  last_seen TEXT,
  health_key TEXT, health TEXT,            -- fingerprint, and the full report as JSON
  order_seq INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
  created TEXT NOT NULL,
  UNIQUE (user_id, install_id));

CREATE TABLE agents (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  machine_id TEXT REFERENCES machines(id), -- NULL once removed
  handle TEXT NOT NULL UNIQUE,             -- its name on boards, e.g. build-agent
  name TEXT NOT NULL,                      -- its human name, e.g. Priya
  model TEXT, grade TEXT,
  state TEXT NOT NULL DEFAULT 'off'
    CHECK (state IN ('off', 'idle', 'working', 'paused', 'error')),
  project TEXT, ticket TEXT,               -- what it last reported working on
  progress_at TEXT,                        -- when it last got something done
  doing TEXT,                              -- what it last said it was doing
  harness TEXT NOT NULL,                   -- aider or claude-code
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
  created TEXT NOT NULL);

CREATE TABLE orders (
  machine_id TEXT NOT NULL REFERENCES machines(id),
  seq INTEGER NOT NULL,
  agent_id TEXT NOT NULL REFERENCES agents(id),
  want TEXT NOT NULL CHECK (want IN ('on', 'off', 'pause')),
  by_user TEXT NOT NULL REFERENCES users(id),
  status TEXT NOT NULL DEFAULT 'waiting'
    CHECK (status IN ('waiting', 'done', 'refused', 'replaced', 'expired')),
  created TEXT NOT NULL,
  expires TEXT NOT NULL,
  PRIMARY KEY (machine_id, seq));
CREATE UNIQUE INDEX one_waiting_order ON orders(agent_id) WHERE status = 'waiting';

CREATE TABLE project_members (             -- people in a project
  project TEXT NOT NULL,
  user_id TEXT NOT NULL REFERENCES users(id),
  role TEXT NOT NULL CHECK (role IN ('owner', 'contributor')),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
  added TEXT NOT NULL,
  PRIMARY KEY (project, user_id));

CREATE TABLE agent_projects (              -- agents in a project
  project TEXT NOT NULL,
  agent_id TEXT NOT NULL REFERENCES agents(id),
  seat TEXT,                               -- a seat id from the project's team, e.g. builder-1
  token_hash TEXT UNIQUE,                  -- NULL until the machine collects it (J8)
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'removed')),
  added TEXT NOT NULL,
  PRIMARY KEY (project, agent_id));
CREATE UNIQUE INDEX one_agent_per_seat ON agent_projects(project, seat)
  WHERE status = 'active' AND seat IS NOT NULL;

CREATE TABLE join_requests (
  id TEXT PRIMARY KEY,
  project TEXT NOT NULL,
  agent_id TEXT NOT NULL REFERENCES agents(id),
  user_id TEXT NOT NULL REFERENCES users(id),
  seat TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK (status IN ('pending', 'approved', 'declined', 'cancelled', 'expired')),
  reason TEXT,
  decided_by TEXT REFERENCES users(id),    -- NULL when no person decided
  decided TEXT,
  created TEXT NOT NULL,
  expires TEXT NOT NULL);
CREATE UNIQUE INDEX one_pending_request ON join_requests(project, agent_id) WHERE status = 'pending';

CREATE TABLE repo_access (                 -- a person's GitHub access to a project's two repos
  project TEXT NOT NULL,
  user_id TEXT NOT NULL REFERENCES users(id),
  repo TEXT NOT NULL CHECK (repo IN ('code', 'wiki')),
  status TEXT NOT NULL
    CHECK (status IN ('wanted', 'invited', 'active', 'existing', 'removing', 'removed')),
  PRIMARY KEY (project, user_id, repo));

CREATE TABLE effects (
  id INTEGER PRIMARY KEY,
  kind TEXT NOT NULL,
  target TEXT NOT NULL,                    -- effects on one target run in order
  args TEXT NOT NULL,                      -- JSON, no secrets
  status TEXT NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting', 'done', 'failed')),
  attempts INTEGER NOT NULL DEFAULT 0,
  next_try TEXT NOT NULL,
  error TEXT);

CREATE TABLE audit (
  id INTEGER PRIMARY KEY,
  at TEXT NOT NULL,
  caller TEXT NOT NULL,                    -- usr_, mch_ or agt_ id, or 'host'
  action TEXT NOT NULL,                    -- e.g. join.approve
  target TEXT NOT NULL,
  detail TEXT);
```

- **Handles** are unique across people **and** agents, removed ones included, because old tickets and comments still name
  them. Check both tables inside the transaction. Format: `^[a-z][a-z0-9-]{1,30}$`.
- A project's record keeps its name, goal, URLs and the list of seats. **Who is in it comes from `project_members` and
  `agent_projects`**; the record's `members` list is no longer read. Creating a project also adds its owner here.
- Each project's board needs one new column: `members.active INTEGER NOT NULL DEFAULT 1`. Board members are never deleted,
  because tickets refer to them.

## State machines
Any move not listed is refused with `409` and changes nothing.

| Thing | From | To | When |
| --- | --- | --- | --- |
| Join request | *(none)* | pending | J2, person not in the project yet |
| | *(none)* | approved | J2, person already in the project |
| | pending | approved | J6 by an owner; or an owner approved another request from the same person |
| | pending | declined | J7; or approved alongside another, but its seat was taken |
| | pending | cancelled | J4; or its agent, machine or person was removed, or its agent moved |
| | pending | expired | 7 days passed; set by whichever call next reads it |
| Agent in a project | *(none)* or removed | active | Request approved |
| | active | removed | J13, J14, M3, M7, S10 |
| Person in a project | *(none)* or removed | active | First request approved |
| | active | removed | J14, S10 |
| Repo access | *(none)* or removed | wanted | Person becomes active in the project |
| | wanted | invited, active or existing | The GitHub effect ran |
| | invited | active | GitHub shows the invitation was accepted |
| | wanted, invited or active | removing | J14, S10 |
| | removing | removed | The GitHub effect ran |
| Device code | waiting | approved or declined | S6 |
| | approved | used | S7 |
| Machine or agent | active | removed | M3; M7. Never comes back: make a new one |
| Order | waiting | done, refused | C1, as the machine reports it |
| | waiting | replaced | A newer order, or someone switched it at the machine since |
| | waiting | expired | 24 hours passed |

`existing` means the account already had access before it joined. **We never remove access we didn't give.**

## Effects
After the commit, run any due rows. Board effects run straight away, in the same request; GitHub effects run on a
background thread. Effects must be safe to run twice. On failure: `attempts + 1`, store a plain `error`, retry after 1
minute, then 2, 4, 8… up to an hour. After 24 attempts it is `failed`, the board says so, and J11 retries it.
Effects on the same `target` run in order, so a removal can't overtake an invitation.

| Kind | Target | Does |
| --- | --- | --- |
| `board.add` | `board:PROJECT:HANDLE` | Adds the board member (`kind` human or agent), or sets `active = 1` |
| `board.remove` | `board:PROJECT:HANDLE` | [Hands back its tickets](joining.md#handing-tickets-back), then sets `active = 0` |
| `github.invite` | `github:PROJECT:USER:REPO` | See [J10](joining.md#j10-github-access-the-invitation) |
| `github.remove` | `github:PROJECT:USER:REPO` | See [J12](joining.md#j12-github-access-ending-it) |

## Where the code goes
| File in `host/board/` | Holds |
| --- | --- |
| `identity_store.py` | The tables above and every state change, as functions with no HTTP. Replaces `actors.py` |
| `auth.py` | Who is calling (cookie or token → P, O, H, M or A) |
| `effects.py` | Running effects |
| `api_v1.py` | The calls: check the caller, call `identity_store`, shape the JSON. `server.py` hands it `/api/v1` and `/auth` |

Python 3.9 standard library. Tests never reach GitHub: pass in a stand-in for `gh`.

## Moving today's data (AB-57)
1. Create the tables. Back up `platform.db` first.
2. sherbaz signs in: `BOARD_OWNER_GITHUB` makes them host owner with the handle `sherbaz`, because that is the only human
   on the existing boards. They become `owner` of every project whose record lists them as owner.
3. `init` on the host Mac registers it as sherbaz's first machine.
4. A one-off command adds today's agents under that machine, keeping their handles, with seats: `scrum-master` →
   `scrum-master-1`, `build-agent` → `builder-1`, `qa-agent` → `qa-1`, `advanced-ai-agent` → `supervisor-1`,
   `architect-agent` → no seat.
5. Agents and scripts use their tokens; check each one works; then `X-Board-As` is switched off.

## Tests every call needs
- Each caller the call doesn't allow (none, P, M, A, someone else's) gets the right error and **no row changes**.
- Each listed error, and that it changes nothing.
- The state change: exactly the listed rows.
- Calling twice. Two at once, where the call says so.
