# Ollama

> Run open coding models locally with a simple command — the easiest entry to local AI.

| | |
|---|---|
| **Category** | [Local & self-hosted coding models](../categories/local-models.md) |
| **Free status** | Open source |
| **Best for** | Private, free coding help |
| **Official site** | [https://ollama.com](https://ollama.com) |
| **Pricing / limits** | [Check current pricing](https://ollama.com/pricing) |

## Overview

Run open coding models locally with a simple command — the easiest entry to local AI.

## Free plan & limits

- **Status:** Open source
- **Details:** Free and open source; you only pay for your hardware/electricity.
- **Always verify current limits on the [official pricing page](https://ollama.com/pricing)** — free tiers change often.

## Advantages

- Completely free after hardware cost.
- Private — your code never leaves your machine.
- Works offline once the model is downloaded.
- No rate limits or API bills.

## Limitations / things to watch

- Needs a reasonably powerful computer (RAM/GPU).
- Smaller local models are weaker than top cloud models.
- Setup takes more effort than a browser tool.

## How to get started / install

1. Linux/macOS: `curl -fsSL https://ollama.com/install.sh | sh`
2. Windows: download the installer from ollama.com.
3. Pull a code model: `ollama pull qwen2.5-coder`
4. Chat: `ollama run qwen2.5-coder` then type your coding prompt.
5. Connect it to VS Code via Continue or Cline for in-editor help.

## Example prompt

```text
Write a Python function that validates an email address and explain each line. Keep it beginner-friendly.
```

## Tips for beginners

- Start with a tiny project. Ask for one change at a time.
- If the result is wrong, explain what is wrong and ask for a fix rather than starting over.
- When using an AI-generated tool for something important, review the code before publishing.

## See also

- [LM Studio](lm-studio.md)
- [GPT4All](gpt4all.md)
- [Qwen2.5-Coder](qwen2-5-coder.md)
- [DeepSeek-Coder / DeepSeek-V3](deepseek-coder-deepseek-v3.md)

[← Back to full index](../../README.md)
