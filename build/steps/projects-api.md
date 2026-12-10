# Checklist: GET /api/projects

Do every box in order. Change nothing else.

- [ ] `server.py`: below the line `from db import Board, ...` add:
```python
import project_store
```
- [ ] `server.py`: add this function above `class BoardHandler`:
```python
def project_summaries(root):
    """Public view of every project, with ticket counts. No folder paths."""
    result = []
    for p in project_store.list_projects(root):
        counts = {}
        db_path = os.path.join(p.get('board_data', ''), 'board.db')
        if os.path.isfile(db_path):
            board = Board(db_path)
            try:
                for t in board.list_tickets():
                    counts[t['status']] = counts.get(t['status'], 0) + 1
            finally:
                board._conn.close()
        result.append({'slug': p['slug'], 'name': p['name'], 'key': p['key'], 'goal': p['goal'],
                       'status': p['status'], 'members': len(p.get('members', [])), 'counts': counts})
    return result
```
- [ ] `server.py`, in `do_GET`, directly above `if path == '/api/members':` add:
```python
        if path == '/api/projects':
            self._send_json(200, project_summaries(project_store.default_root()))
            return

```
- [ ] `tests/test_server.py`: add a test that sets `os.environ['BOARD_PROJECTS_ROOT']` to a temp
  folder, saves one record with `project_store.save`, calls `GET /api/projects`, and checks the
  status is 200, the slug is there and no value contains the temp folder path. Restore the
  environment variable afterwards.
