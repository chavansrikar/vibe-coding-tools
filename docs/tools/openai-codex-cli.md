# OpenAI Codex CLI

> Open-source terminal coding agent from OpenAI.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Paid (API) |
| **Best for** | OpenAI-powered CLI coding |
| **Official site** | [https://github.com/openai/codex](https://github.com/openai/codex) |
| **Pricing / limits** | [Check current pricing](https://github.com/openai/codex/pricing) |

## Overview

Open-source terminal coding agent from OpenAI.

## Free plan & limits

- **Status:** Paid (API)
- **Details:** Requires an OpenAI API key / paid plan — reference only.
- **Always verify current limits on the [official pricing page](https://github.com/openai/codex/pricing)** — free tiers change often.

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

1. Install Node.js 22+ or Rust, depending on install method.
2. Run `npm install -g @openai/codex`
3. Set your `OPENAI_API_KEY` environment variable.
4. `cd` into your project and run `codex`.
5. Describe your task and review the proposed changes.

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
- [Gemini CLI](gemini-cli.md)
- [Qwen Code](qwen-code.md)
- [Cline](cline.md)

[← Back to full index](../../README.md)
