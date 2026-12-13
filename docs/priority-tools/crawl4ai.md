# 23. Crawl4AI

> An open-source crawler that extracts clean Markdown and structured data from websites for LLM pipelines.

| | |
|---|---|
| **Priority rank** | 23 of 30 |
| **Track** | [4. Agent superpowers: MCP, browser & data](../PRIORITY-30.md) |
| **Free status** | Open source |
| **Best for** | Turning web pages into clean AI context |
| **Official site** | [https://crawl4ai.com](https://crawl4ai.com) |
| **Pricing / limits** | [Check current pricing](https://github.com/unclecode/crawl4ai) |

## Why it is high priority

Converts messy web pages into structured text an AI can actually use, without a paid scraping API.

## Free plan & limits

- **Status:** Open source
- **Details:** Free and open source; you supply the machine and any model used to process the content.
- Always verify on the [official pricing page](https://github.com/unclecode/crawl4ai) — free tiers change often.

## How to get started

1. Install the Python package from the official repository.
2. Run a single-URL crawl on a page you own or a public page.
3. Inspect the Markdown output.
4. Pass the cleaned result into your AI prompt instead of raw HTML.

## Example prompt

```text
Crawl this public page to Markdown and summarise the main points in five bullets.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
