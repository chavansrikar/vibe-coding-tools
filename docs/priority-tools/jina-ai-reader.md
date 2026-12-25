# 24. Jina AI Reader

> A service that turns a URL into clean, LLM-friendly Markdown by prefixing the URL with a reader endpoint.

| | |
|---|---|
| **Priority rank** | 24 of 30 |
| **Track** | [4. Agent superpowers: MCP, browser & data](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | One URL to clean Markdown, no code |
| **Official site** | [https://jina.ai/reader](https://jina.ai/reader) |
| **Pricing / limits** | [Check current pricing](https://jina.ai/pricing) |

## Why it is high priority

The quickest way to give an AI the content of a webpage without building a scraper.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free public reader usage with rate limits; higher volume and API keys are paid.
- Always verify on the [official pricing page](https://jina.ai/pricing) — free tiers change often.

## How to get started

1. Copy a public URL you want the AI to read.
2. Prefix it with the Jina Reader endpoint as shown on the official page.
3. Open the resulting URL and check the Markdown.
4. Paste that text into your AI prompt.

## Example prompt

```text
Read this page with Jina Reader and extract only the steps that involve creating a repository.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
