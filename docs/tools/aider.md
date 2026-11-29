# Aider

> Open-source terminal pair programmer: describe changes and it edits your code files directly with git commits.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Open source |
| **Best for** | Git-friendly AI pair programming |
| **Official site** | [https://aider.chat](https://aider.chat) |
| **Pricing / limits** | [Check current pricing](https://aider.chat/pricing) |

## Overview

Open-source terminal pair programmer: describe changes and it edits your code files directly with git commits.

## Free plan & limits

- **Status:** Open source
- **Details:** Free software; works with free models or your own API key.
- **Always verify current limits on the [official pricing page](https://aider.chat/pricing)** — free tiers change often.

## Advantages

- Can edit many files at once, not just snippets.
- Works with your existing codebase and git workflow.
- Scriptable and automatable from the terminal.
- Often free when paired with an open model or free account.

## Limitations / things to watch

- Requires comfort with the command line.
- API usage can cost money if no free model is used.
- Always review changes before committing.

## How to get started / install

1. Install Python 3.9+.
2. Run `python -m pip install aider-chat`
3. `cd` into a git repository.
4. Run `aider --model <your-model>` (see docs for free model options).
5. Describe a change; Aider edits files and commits them.

## Example prompt

```text
Add a /health endpoint to this FastAPI app that returns {'status': 'ok'}, plus a test for it.
```

## Tips for beginners

- Start with a tiny project. Ask for one change at a time.
- If the result is wrong, explain what is wrong and ask for a fix rather than starting over.
- When using an AI-generated tool for something important, review the code before publishing.

## See also

- [Claude Code](claude-code.md)
- [OpenAI Codex CLI](openai-codex-cli.md)
- [Gemini CLI](gemini-cli.md)
- [Qwen Code](qwen-code.md)

[← Back to full index](../../README.md)
