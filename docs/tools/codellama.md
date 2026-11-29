# CodeLlama

> Meta's open family of code-focused Llama models.

| | |
|---|---|
| **Category** | [Local & self-hosted coding models](../categories/local-models.md) |
| **Free status** | Open source |
| **Best for** | Versatile local coding |
| **Official site** | [https://www.llama.com](https://www.llama.com) |
| **Pricing / limits** | [Check current pricing](https://www.llama.com/pricing) |

## Overview

Meta's open family of code-focused Llama models.

## Free plan & limits

- **Status:** Open source
- **Details:** Free weights under the Llama license (some usage conditions apply).
- **Always verify current limits on the [official pricing page](https://www.llama.com/pricing)** — free tiers change often.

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

1. Install Ollama: `ollama pull codellama`
2. Run `ollama run codellama` and ask for code.

## Example prompt

```text
Write a Python function that validates an email address and explain each line. Keep it beginner-friendly.
```

## Tips for beginners

- Start with a tiny project. Ask for one change at a time.
- If the result is wrong, explain what is wrong and ask for a fix rather than starting over.
- When using an AI-generated tool for something important, review the code before publishing.

## See also

- [Ollama](ollama.md)
- [LM Studio](lm-studio.md)
- [GPT4All](gpt4all.md)
- [Qwen2.5-Coder](qwen2-5-coder.md)

[← Back to full index](../../README.md)
