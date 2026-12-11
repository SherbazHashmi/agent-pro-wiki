# Checklist: register an existing board as a project

Nothing is copied or moved: the record just points at the existing data.

- [ ] Create `project_register.py`:
```python
"""Register an existing board as a project.

Usage: python3 project_register.py SLUG --name NAME --goal TEXT --owner ID --board-data FOLDER
"""
import argparse
import os

import project_model
import project_store


def register(root, slug, name, goal, owner, board_data):
    board_data = os.path.abspath(os.path.expanduser(board_data))
    if not os.path.isfile(os.path.join(board_data, 'board.db')):
        raise ValueError(f'No board.db in {board_data}')
    try:
        return project_store.load(root, slug)  # already registered
    except KeyError:
        pass
    record = project_model.new_record(root, slug, name, goal, owner)
    record['board_data'] = board_data
    record['status'] = 'active'
    project_store.save(root, record)
    return record


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('slug')
    p.add_argument('--name', required=True)
    p.add_argument('--goal', required=True)
    p.add_argument('--owner', required=True)
    p.add_argument('--board-data', required=True)
    a = p.parse_args(argv)
    r = register(project_store.default_root(), a.slug, a.name, a.goal, a.owner, a.board_data)
    print(f"{r['slug']}: {r['status']} ({r['board_data']})")


if __name__ == '__main__':
    main()
```
- [ ] Create `tests/test_project_register.py`: with a temp root and a temp folder holding an empty
  file `board.db`: registering gives status `active` and that `board_data`; registering again
  returns the same record; a folder without `board.db` raises `ValueError`.
