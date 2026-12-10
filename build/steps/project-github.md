# Checklist: private GitHub repos for a project

**Never run the real `gh` in tests.** Repos are always private.

- [ ] Create `project_github.py`:
```python
"""Create a project's two private GitHub repos. Does nothing without --yes.

Usage: python3 project_github.py SLUG [--yes]
"""
import argparse
import subprocess

import project_store


def create_repos(root, slug, confirm=False, gh='gh'):
    record = project_store.load(root, slug)
    done = []
    for field in ('code_repo', 'wiki_repo'):
        repo = record[field]
        if repo.get('url'):
            continue
        if not confirm:
            done.append(f"would create private repo {repo['name']}")
            continue
        found = subprocess.run([gh, 'repo', 'view', repo['name'], '--json', 'url', '-q', '.url'],
                               capture_output=True, text=True)
        url = found.stdout.strip() if found.returncode == 0 else ''
        if not url:
            made = subprocess.run([gh, 'repo', 'create', repo['name'], '--private',
                                   '--source', repo['path'], '--push'],
                                  capture_output=True, text=True)
            if made.returncode != 0:
                raise RuntimeError(f"Could not create {repo['name']}: {made.stderr.strip()}")
            url = made.stdout.strip().splitlines()[0]
        repo['url'] = url
        project_store.save(root, record)
        done.append(f"{repo['name']}: {url}")
    return done


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('slug')
    p.add_argument('--yes', action='store_true', help='really create the repos')
    a = p.parse_args(argv)
    for line in create_repos(project_store.default_root(), a.slug, a.yes):
        print(line)


if __name__ == '__main__':
    main()
```
- [ ] Create `tests/test_project_github.py` using a fake `gh` shell script in a temp folder (passed
  as `gh=`) that logs its arguments, exits 1 for `repo view`, and prints a URL for `repo create`.
  Assert: without `confirm` the script is never run; with `confirm` both repos are created with
  `--private` and the URLs are saved; running again creates nothing.
