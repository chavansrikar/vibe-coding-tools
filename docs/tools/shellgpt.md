# ShellGPT

> Open-source CLI tool that generates shell commands and code from natural-language prompts.

| | |
|---|---|
| **Category** | [Terminal / CLI AI agents](../categories/cli-agents.md) |
| **Free status** | Open source |
| **Best for** | Command-line helpers |
| **Official site** | [https://github.com/mobilenextweb/shell_gpt](https://github.com/mobilenextweb/shell_gpt) |
| **Pricing / limits** | [Check current pricing](https://github.com/mobilenextweb/shell_gpt/pricing) |

## Overview

Open-source CLI tool that generates shell commands and code from natural-language prompts.

## Free plan & limits

- **Status:** Open source
- **Details:** Free software; model API usage may apply (local models supported).
- **Always verify current limits on the [official pricing page](https://github.com/mobilenextweb/shell_gpt/pricing)** — free tiers change often.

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

1. Run `pip install shell-gpt`
2. Set up your model provider or a local endpoint.
3. Ask things like: `sgpt "list all files larger than 100MB"`
4. Review the suggested command before pressing Enter.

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
