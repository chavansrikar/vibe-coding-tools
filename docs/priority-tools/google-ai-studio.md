# 01. Google AI Studio

> Google's browser workspace for prompting Gemini models. You can generate code, compare responses, and export a project to your own editor or to an API key.

| | |
|---|---|
| **Priority rank** | 1 of 30 |
| **Track** | [1. Start free, no setup](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Prompt-to-code experiments with Gemini |
| **Official site** | [https://aistudio.google.com](https://aistudio.google.com) |
| **Pricing / limits** | [Check current pricing](https://ai.google.dev/pricing) |

## Why it is high priority

The fastest zero-cost way to turn a plain-English idea into working code, with no local setup and no card required.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free access to Gemini models with per-minute and daily request limits; higher limits need a paid API key.
- Always verify on the [official pricing page](https://ai.google.dev/pricing) — free tiers change often.

## How to get started

1. Open https://aistudio.google.com and sign in with a Google account.
2. Choose Chat or Build and describe exactly what you want to make.
3. Ask for code only, then copy it into a file such as index.html or app.py.
4. Use Get API key only when you want to call the model from your own app.

## Example prompt

```text
Write a single HTML file with a to-do list: an input, an Add button, a Done checkbox and a Delete button. Save tasks in localStorage. Return only the code.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
