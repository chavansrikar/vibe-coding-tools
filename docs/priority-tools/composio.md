# 21. Composio

> A tool-integration layer that gives AI agents authenticated access to many third-party applications.

| | |
|---|---|
| **Priority rank** | 21 of 30 |
| **Track** | [4. Agent superpowers: MCP, browser & data](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Connecting agents to real apps |
| **Official site** | [https://composio.dev](https://composio.dev) |
| **Pricing / limits** | [Check current pricing](https://composio.dev/pricing) |

## Why it is high priority

Provides ready-made connections to services like GitHub and Sheets, so an agent can do useful work without custom API code.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free tier includes a limited number of tool calls and integrations; higher usage is paid.
- Always verify on the [official pricing page](https://composio.dev/pricing) — free tiers change often.

## How to get started

1. Create a free account and choose the integrations you need.
2. Connect one service using the documented OAuth flow.
3. Add the integration to your agent framework.
4. Test with a read-only action before allowing writes.

## Example prompt

```text
List the repositories in my demo account and create a GitHub issue with this title. Ask before writing.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
