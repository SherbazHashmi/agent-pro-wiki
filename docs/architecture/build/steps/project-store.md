# Checklist: projects live in a database

SQLite at `<root>/platform.db`. Everything else uses only these four functions, so Firestore can
replace this file later. `project_model.py` already exists.

- [ ] Create `project_store.py`:
```python
"""The persistent store for projects."""
import json
import os
import sqlite3

import project_model


def default_root():
    return os.environ.get('BOARD_PROJECTS_ROOT') or os.path.expanduser('~/Dashboard-Workspace/projects')


def connect(root):
    os.makedirs(root, exist_ok=True)
    conn = sqlite3.connect(os.path.join(root, 'platform.db'), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute('CREATE TABLE IF NOT EXISTS projects '
                 '(slug TEXT PRIMARY KEY, record TEXT NOT NULL, updated TEXT NOT NULL)')
    return conn


def save(root, record):
    project_model.names(record['slug'])  # raises ValueError for a bad slug
    conn = connect(root)
    try:
        with conn:
            conn.execute("INSERT OR REPLACE INTO projects VALUES (?, ?, datetime('now'))",
                         (record['slug'], json.dumps(record)))
    finally:
        conn.close()


def load(root, slug):
    project_model.names(slug)
    conn = connect(root)
    try:
        row = conn.execute('SELECT record FROM projects WHERE slug = ?', (slug,)).fetchone()
    finally:
        conn.close()
    if not row:
        raise KeyError(slug)
    return json.loads(row['record'])


def list_projects(root):
    if not os.path.isfile(os.path.join(root, 'platform.db')):
        return []
    conn = connect(root)
    try:
        rows = conn.execute('SELECT record FROM projects').fetchall()
    finally:
        conn.close()
    return sorted((json.loads(r['record']) for r in rows), key=lambda p: p['name'].lower())
```
- [ ] Create `tests/test_project_store.py` with a temp root: save then load returns the same record;
  saving again updates it (still one project); `list_projects` is sorted by name; an unknown slug
  raises `KeyError`; `../x` raises `ValueError`; a root with no database lists `[]`.
