# 11. Hugging Face Inference API

> Hosted inference for thousands of open models, callable from a browser or script with a free token.

| | |
|---|---|
| **Priority rank** | 11 of 30 |
| **Track** | [2. AI assistants, reviewers & free models](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Calling open models from a small app |
| **Official site** | [https://huggingface.co/inference-api](https://huggingface.co/inference-api) |
| **Pricing / limits** | [Check current pricing](https://huggingface.co/pricing) |

## Why it is high priority

Gives free programmatic access to open models, so a project can use AI without paying for a commercial API.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free serverless inference with rate limits; paid endpoints give dedicated capacity and higher quotas.
- Always verify on the [official pricing page](https://huggingface.co/pricing) — free tiers change often.

## How to get started

1. Create a free Hugging Face account and generate a read token.
2. Open a model page and try the Inference widget.
3. Copy the request example into your app.
4. Keep the token in an environment variable, never in source code.

## Example prompt

```text
Show me how to call this model from JavaScript using fetch, with the token stored in an environment variable.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
