# Sweep AI

> AI agent that converts GitHub issue descriptions into code changes.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Free tier |
| **Best for** | Issue-to-PR automation |
| **Official site** | [https://sweep.dev](https://sweep.dev) |
| **Pricing / limits** | [Check current pricing](https://sweep.dev/pricing) |

## Overview

AI agent that converts GitHub issue descriptions into code changes.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free tier for open-source / limited usage; paid plans for private repos.
- **Always verify current limits on the [official pricing page](https://sweep.dev/pricing)** — free tiers change often.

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

1. Install the Sweep GitHub App from the GitHub Marketplace.
2. Grant access to a repository.
3. Open an issue describing the change you want.
4. Sweep proposes a pull request — review before merging.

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
