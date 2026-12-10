---
title: Model adapter
tags: [architecture, build]
---

# One way to call any model

## Module `model.py`
`complete(model_cfg, prompt, timeout=600) -> {"text": str, "tokens_in": int|None, "tokens_out": int|None}`

`model_cfg` is the `model` object from [[agent-config]]. Every failure raises `ModelError`
(defined here) with a short message; callers never see urllib or subprocess exceptions.

## Provider `openai` (MLX, Ollama, llama.cpp, hosted OpenAI-style)
- `POST {endpoint}/chat/completions` with
  `{"model": name, "messages": [{"role": "user", "content": prompt}]}`.
- If env `MODEL_API_KEY` is set, send `Authorization: Bearer <key>`.
- Text is `choices[0].message.content` with any `<think>...</think>` removed.
- Tokens from `usage.prompt_tokens` and `usage.completion_tokens` when present.

## Provider `claude-cli`
- Run argv `["claude", "-p", "--model", name]`, prompt on **stdin**, never in the arguments.
- Text is stdout. Tokens are `None`. Non-zero exit raises `ModelError`.

## Tests
No real model or network: a local fake HTTP server for `openai`, a fake `claude` script on `PATH`.

Python 3.9 standard library only.
