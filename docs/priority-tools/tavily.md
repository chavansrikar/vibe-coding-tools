# 27. Tavily

> A search API designed for AI applications, with structured results and a free credit allowance.

| | |
|---|---|
| **Priority rank** | 27 of 30 |
| **Track** | [5. Observe, test & search](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Giving an agent reliable web search |
| **Official site** | [https://tavily.com](https://tavily.com) |
| **Pricing / limits** | [Check current pricing](https://tavily.com/pricing) |

## Why it is high priority

Search built for AI agents returns concise, source-backed results that are easy to put into a prompt.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free tier includes a limited number of search credits per month; higher volume is paid.
- Always verify on the [official pricing page](https://tavily.com/pricing) — free tiers change often.

## How to get started

1. Sign up and copy your free API key.
2. Try a query in the playground.
3. Call the API from your agent and read the structured results.
4. Store the key in an environment variable, never in source code.

## Example prompt

```text
Search for current GitHub Pages limits and return three concise results with source URLs.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
