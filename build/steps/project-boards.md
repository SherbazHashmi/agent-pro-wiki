# Checklist: one board per project

- [ ] Create `project_boards.py`:
```python
"""One open Board per project."""
import os
import threading

import project_store
from db import Board

_cache = {}
_lock = threading.Lock()


def get(root, slug):
    """Return (board, data_dir) for a project. Unknown or bad slug raises KeyError."""
    try:
        record = project_store.load(root, slug)
    except ValueError:
        raise KeyError(slug)
    data_dir = record['board_data']
    path = os.path.join(data_dir, 'board.db')
    if not os.path.isfile(path):
        raise KeyError(slug)
    with _lock:
        if path not in _cache:
            _cache[path] = Board(path)
        return _cache[path], data_dir
```
- [ ] Create `tests/test_project_boards.py`: with a temp root, make two projects (a record via
  `project_store.save` with `board_data`, and a `Board` file in it). Assert `get` returns different
  boards, returns the same object when called twice, and raises `KeyError` for `nope` and `../x`.
