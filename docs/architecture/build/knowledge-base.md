---
title: Knowledge base
tags: [architecture, build]
---

# Knowledge base: what agents should know

Markdown files in a git folder. No database, no vector search.

```
kb/
  project.md        what this product is, one page, always included
  decisions/*.md    one decision each
  gotchas/*.md      "this broke before, do this instead"
```

Each page starts with a `# Title` line, then `Tags: a, b`.

## Module `kb.py`
`context(folder, ticket_text, max_chars=6000) -> list of {"path", "text"}`
1. `project.md` first, if present.
2. Then pages whose tags or title words appear in `ticket_text` (case-insensitive whole words),
   most matches first, ties by path.
3. Stop before exceeding `max_chars`; never cut a page in half.
4. Missing folder gives `[]`. Ignore files that resolve outside `folder`.

## Writing back
After a merge an agent may **propose** a page as a pull request. A person approves it.

Python 3.9 standard library only.
