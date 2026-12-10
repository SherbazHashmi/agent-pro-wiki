# Checklist: team seats, and what each one runs on

`project_store.py` already exists.

- [ ] Create `team.py`:
```python
"""A project's agent seats, and the machine or cloud model each runs on."""
import project_store

# role: (label, default count, maximum, minimum)
ROLES = {
    'scrum-master': ('Scrum master', 1, 1, 1),
    'architect': ('Architect', 0, 1, 0),
    'builder': ('Builder', 1, 5, 1),
    'qa': ('QA reviewer', 1, 2, 0),
    'supervisor': ('Supervisor', 1, 1, 0),
}
CLOUD_MODELS = ['sonnet', 'opus', 'haiku']


def build_team(counts=None):
    """counts is {role: number}. Missing roles use the default."""
    counts = counts or {}
    unknown = set(counts) - set(ROLES)
    if unknown:
        raise ValueError(f'Unknown role: {sorted(unknown)[0]}')
    seats = []
    for role, (label, default, maximum, minimum) in ROLES.items():
        n = counts.get(role, default)
        if not isinstance(n, int) or not minimum <= n <= maximum:
            raise ValueError(f'{label}: choose between {minimum} and {maximum}')
        for i in range(1, n + 1):
            seats.append({'id': f'{role}-{i}', 'role': role,
                          'label': label if n == 1 else f'{label} {i}', 'runs_on': None})
    return seats


def clean_runs_on(value, machines):
    """None, {'type': 'machine', 'machine': name} or {'type': 'cloud', 'model': name}."""
    if value is None:
        return None
    if isinstance(value, dict):
        if value.get('type') == 'machine' and value.get('machine') in machines:
            return {'type': 'machine', 'machine': value['machine']}
        if value.get('type') == 'cloud' and value.get('model') in CLOUD_MODELS:
            return {'type': 'cloud', 'model': value['model']}
    raise ValueError('Choose a known machine or cloud model')


def get_team(root, slug):
    return project_store.load(root, slug).get('team') or build_team()


def set_seat(root, slug, actor, seat_id, runs_on, machines):
    """Returns (http_status, body)."""
    if not actor or actor.get('kind') != 'human':
        return 403, {'error': 'Only a person can change the team'}
    try:
        record = project_store.load(root, slug)
    except (KeyError, ValueError):
        return 404, {'error': 'Unknown project'}
    seats = record.get('team') or build_team()
    seat = next((s for s in seats if s['id'] == seat_id), None)
    if not seat:
        return 404, {'error': 'Unknown seat'}
    try:
        seat['runs_on'] = clean_runs_on(runs_on, machines)
    except ValueError as e:
        return 400, {'error': str(e)}
    record['team'] = seats
    project_store.save(root, record)
    return 200, seat
```
- [ ] Create `tests/test_team.py` with a temp root and one saved record: the default team has
  scrum-master, builder, qa and supervisor; `{'builder': 2}` gives `builder-1` and `builder-2`;
  `{'builder': 0}` and `{'wizard': 1}` raise; an agent actor gets 403; a human can assign a machine
  and a cloud model and `get_team` shows it afterwards; an unknown machine gets 400.
