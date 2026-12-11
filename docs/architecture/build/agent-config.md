---
title: Agent config
tags: [architecture, build]
---

# An agent is a config file

`runner/agent/agents/<name>.json`. Adding an agent means adding a file, not code.

```json
{
  "name": "build-agent",
  "role": "builder",
  "picks_up": ["ready", "build"],
  "model": {"provider": "openai", "name": "qwen", "endpoint": "http://127.0.0.1:8080/v1"},
  "instructions": "roles/build-agent.md",
  "max_size": "small"
}
```

## Module `agentcfg.py`
- `load(path) -> dict`: read one file and validate. Raise `ValueError` naming the bad field.
- `load_all(folder) -> dict`: every `*.json`, keyed by name. Duplicate names are an error.

## Rules
| Field | Rule |
| --- | --- |
| `name` | required, `[a-z0-9-]+`, same as the file name |
| `role` | one of `builder`, `reviewer`, `lead`, `scrum-master` |
| `picks_up` | non-empty list of board statuses |
| `model.provider` | `openai` or `claude-cli` (see [[model-adapter]]) |
| `model.name` | required string |
| `model.endpoint` | required for `openai`; `http` or `https` only |
| `instructions` | relative path, no `..` |
| `max_size` | `small`, `medium` or `large`; default `small` |

Unknown fields are an error. **No secrets in these files**; keys come from the environment.

Python 3.9 standard library only.
