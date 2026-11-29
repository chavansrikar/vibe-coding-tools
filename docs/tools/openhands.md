# OpenHands

> Open-source AI software engineer that can modify repos and run code.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Open source |
| **Best for** | Automated software tasks |
| **Official site** | [https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) |
| **Pricing / limits** | [Check current pricing](https://github.com/All-Hands-AI/OpenHands/pricing) |

## Overview

Open-source AI software engineer that can modify repos and run code.

## Free plan & limits

- **Status:** Open source
- **Details:** Free self-hosted; cloud free tier has limited usage.
- **Always verify current limits on the [official pricing page](https://github.com/All-Hands-AI/OpenHands/pricing)** — free tiers change often.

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

1. Install Docker and Docker Compose.
2. Clone the repo: `git clone https://github.com/All-Hands-AI/OpenHands.git`
3. `cd OpenHands && docker compose up`
4. Open the local web UI, add a model key, and describe your task.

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
