# Checklist: team API

`team.py`, `nodes.py` and `project_store.py` already exist.

- [ ] `server.py`: below `import project_store` add:
```python
import team
import nodes
```
- [ ] `server.py`: add this function above `class BoardHandler`:
```python
def known_machines(root):
    """This machine, plus every registered node."""
    conn = project_store.connect(root)
    try:
        nodes.init(conn)
        now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        return ['this-mac'] + [n['name'] for n in nodes.list_nodes(conn, now) if n['name'] != 'this-mac']
    finally:
        conn.close()
```
- [ ] `server.py`, in `do_GET`, directly above `if path == '/api/members':` add:
```python
        if path.startswith('/api/projects/') and path.endswith('/team'):
            root = project_store.default_root()
            try:
                seats = team.get_team(root, path.split('/')[3])
            except (KeyError, ValueError):
                self._send_error(404, 'Unknown project')
                return
            self._send_json(200, {'seats': seats, 'machines': known_machines(root),
                                  'cloud_models': team.CLOUD_MODELS})
            return

```
- [ ] `server.py`, in `do_PATCH`, directly below the `X-Board-Client` check (the block that sends
  403 `Missing X-Board-Client header`) add:
```python
        parts = path.split('/')
        if len(parts) == 6 and parts[2] == 'projects' and parts[4] == 'team':
            try:
                data = json.loads(self._read_body() or b'{}')
            except json.JSONDecodeError:
                self._send_error(400, 'Invalid JSON')
                return
            root = project_store.default_root()
            name = self.headers.get('X-Board-As')
            actor = self.board.member(name) if name else None
            status, result = team.set_seat(root, parts[3], actor, parts[5],
                                           data.get('runs_on'), known_machines(root))
            self._send_json(status, result)
            return

```
- [ ] `tests/test_server.py`: with a temp `BOARD_PROJECTS_ROOT` and one saved project:
  `GET /api/projects/<slug>/team` returns seats and `this-mac`; PATCH
  `/api/projects/<slug>/team/builder-1` as `alice` with
  `{"runs_on": {"type": "cloud", "model": "sonnet"}}` returns 200 and the next GET shows it.
