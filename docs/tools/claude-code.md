# Claude Code

> Agentic terminal tool that can read, edit, and run code across an entire project from a task description.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Paid |
| **Best for** | Serious agentic coding |
| **Official site** | [https://claude.ai/code](https://claude.ai/code) |
| **Pricing / limits** | [Check current pricing](https://claude.ai/code/pricing) |

## Overview

Agentic terminal tool that can read, edit, and run code across an entire project from a task description.

## Free plan & limits

- **Status:** Paid
- **Details:** Requires a Claude Pro/Max plan or API billing — listed for reference, not free.
- **Always verify current limits on the [official pricing page](https://claude.ai/code/pricing)** — free tiers change often.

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

1. Install Node.js 18+ if not already present.
2. Run `npm install -g @anthropic-ai/claude-code`
3. `cd` into your project folder.
4. Run `claude` and sign in with your paid Claude account.
5. Describe a task in plain English and review each change before accepting.

## Example prompt

```text
Add a /health endpoint to this FastAPI app that returns {'status': 'ok'}, plus a test for it.
```

## Tips for beginners

- Start with a tiny project. Ask for one change at a time.
- If the result is wrong, explain what is wrong and ask for a fix rather than starting over.
- When using an AI-generated tool for something important, review the code before publishing.

## See also

- [OpenAI Codex CLI](openai-codex-cli.md)
- [Gemini CLI](gemini-cli.md)
- [Qwen Code](qwen-code.md)
- [Cline](cline.md)

[← Back to full index](../../README.md)
