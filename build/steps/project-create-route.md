# Checklist: POST /api/projects route

`project_api.py` already exists.

- [ ] `server.py`: below `import project_store` add:
```python
import project_api
```
- [ ] `server.py`, in `do_POST`, directly above `if path == '/api/tickets':` add:
```python
        if path == '/api/projects':
            body = self._read_body()
            if body is None:
                self._send_error(400, 'Body too large')
                return
            try:
                data = json.loads(body or b'{}')
            except json.JSONDecodeError:
                self._send_error(400, 'Invalid JSON')
                return
            name = self.headers.get('X-Board-As')
            actor = self.board.member(name) if name else None
            status, result = project_api.create_project(project_store.default_root(), actor, data)
            self._send_json(status, result)
            return

```
- [ ] `tests/test_server.py`: with a temp `BOARD_PROJECTS_ROOT`, POST `/api/projects` as `alice`
  with headers `X-Board-Client: 1` and body
  `{"slug": "demo-app", "name": "Demo App", "goal": "try it", "github": false}`. Assert 201, then
  `GET /api/projects` lists `demo-app`. **Always send `"github": false` in tests.**
