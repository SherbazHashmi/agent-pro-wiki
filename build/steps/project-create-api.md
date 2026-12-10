# Checklist: create a project from one request (logic)

`project_create.create`, `project_github.create_repos` and `team.py` already exist. No server changes here.

- [ ] Create `project_api.py`:
```python
"""Logic behind POST /api/projects: board, wiki, code, then private GitHub repos."""
import os
import shutil

import project_create
import project_github
import project_store
import team


def find_gh():
    """The server runs with a short PATH, so also look where Homebrew installs it."""
    for path in (shutil.which('gh'), '/opt/homebrew/bin/gh', '/usr/local/bin/gh'):
        if path and os.path.isfile(path):
            return path
    return None


def create_project(root, actor, data, gh=None):
    """Returns (http_status, body). Safe to repeat: it finishes whatever is missing."""
    if not actor or actor.get('kind') != 'human':
        return 403, {'error': 'Only a person can create a project'}
    slug, name, goal, context = (str(data.get(k) or '').strip()
                                 for k in ('slug', 'name', 'goal', 'context'))
    if not slug or not name or not goal:
        return 400, {'error': 'Name, short name and goal are required'}
    github = data.get('github') is True
    try:
        seats = team.build_team(data.get('team'))
    except (ValueError, TypeError, AttributeError) as e:
        return 400, {'error': str(e)}
    try:
        old = project_store.load(root, slug)
        if old['status'] == 'active' and (not github or old['code_repo'].get('url')
                                          and old['wiki_repo'].get('url')):
            return 409, {'error': f'A project called {slug} already exists'}
    except (KeyError, ValueError):
        pass
    try:
        project_create.create(root, slug, name, goal, actor['name'], context)
    except ValueError as e:
        return 400, {'error': str(e)}
    record = project_store.load(root, slug)
    if not record.get('team'):  # a retry keeps the team already chosen
        record['team'] = seats
        project_store.save(root, record)
    warning = None
    if github:
        gh = gh or find_gh()
        if not gh:
            warning = 'GitHub CLI not found. Run the GitHub CLI step on the Install tab, then submit again.'
        else:
            try:
                project_github.create_repos(root, slug, confirm=True, gh=gh)
            except (RuntimeError, OSError) as e:
                warning = f'Project created, but GitHub failed: {e}. Submit again to retry.'
    record = project_store.load(root, slug)
    return 201, {'slug': slug, 'name': record['name'], 'status': record['status'],
                 'code_url': record['code_repo'].get('url'),
                 'wiki_url': record['wiki_repo'].get('url'), 'warning': warning}
```
- [ ] Create `tests/test_project_api.py` with a temp root and a **fake** `gh` shell script (never the
  real one) that exits 1 for `repo view` and prints a URL for `repo create`. Assert: an agent actor
  gets 403; a missing goal gets 400; a human with `"github": true` gets 201 with both URLs; repeating
  it gets 409; without `"github"` the fake script is never run; `"team": {"builder": 2}` stores two
  builder seats and `"team": {"builder": 0}` gets 400.
