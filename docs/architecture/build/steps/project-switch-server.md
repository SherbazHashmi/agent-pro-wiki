# Checklist: server picks the board from ?project=

`project_boards.py` already exists. Change only these places.

- [ ] `server.py`: below `import project_store` add:
```python
import project_boards
```
- [ ] `server.py`: inside `class BoardHandler`, directly above `def do_GET(self):` add:
```python
    def _select_board(self, query):
        """Use the project's board when ?project= is given. Returns False after sending 404."""
        # One handler serves several requests on a connection, so always reset first.
        self.__dict__.pop('board', None)
        self.__dict__.pop('data_dir', None)
        slug = query.get('project', [None])[0]
        if not slug:
            return True
        try:
            self.board, self.data_dir = project_boards.get(project_store.default_root(), slug)
        except KeyError:
            self._send_error(404, 'Unknown project')
            return False
        return True

```
- [ ] `server.py`: in **each** of `do_GET`, `do_POST` and `do_PATCH`, directly below the line
  `path, query = self._parse_path()` add:
```python
        if not self._select_board(query):
            return
```
- [ ] `tests/test_server.py`: add a test with a temp `BOARD_PROJECTS_ROOT` holding one project with
  its own board and one member and one ticket. Assert `GET /api/tickets?project=<slug>` returns only
  that ticket, `GET /api/tickets` still returns the default board, and `?project=nope` gives 404.
