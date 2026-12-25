# 19. Playwright MCP

> A Model Context Protocol server that exposes browser automation through Playwright to AI assistants.

| | |
|---|---|
| **Priority rank** | 19 of 30 |
| **Track** | [4. Agent superpowers: MCP, browser & data](../PRIORITY-30.md) |
| **Free status** | Open source |
| **Best for** | Letting an AI control a real browser |
| **Official site** | [https://github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| **Pricing / limits** | [Check current pricing](https://github.com/microsoft/playwright-mcp) |

## Why it is high priority

Gives an AI agent real browser control so it can click, type and verify your app instead of guessing.

## Free plan & limits

- **Status:** Open source
- **Details:** Free and open source; runs locally and needs no API key when paired with a local model.
- Always verify on the [official pricing page](https://github.com/microsoft/playwright-mcp) — free tiers change often.

## How to get started

1. Install Node.js and run npx @playwright/mcp in a terminal.
2. Add it as an MCP server in your AI workspace config.
3. Ask the assistant to open your local app and check a button.
4. Watch the browser actions and approve sensitive steps.

## Example prompt

```text
Open http://localhost:8000, add a task named 'Test', mark it done, refresh, and tell me whether it persisted.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
