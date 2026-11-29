# Qwen Code

> Open-source terminal coding agent from Alibaba, based on Qwen models.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Free tier |
| **Best for** | Free open agent |
| **Official site** | [https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) |
| **Pricing / limits** | [Check current pricing](https://github.com/QwenLM/qwen-code/pricing) |

## Overview

Open-source terminal coding agent from Alibaba, based on Qwen models.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free with model quota limits; bring-your-own-key options available.
- **Always verify current limits on the [official pricing page](https://github.com/QwenLM/qwen-code/pricing)** — free tiers change often.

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

1. Install Node.js 18+.
2. Run `npm install -g @qwen-code/qwen-code`
3. Authenticate using the free Qwen model service or your own key.
4. `cd` into your project and run `qwen`.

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
- [Cline](cline.md)

[← Back to full index](../../README.md)
