# 25. Langfuse

> Open-source observability for LLM applications: traces, prompt management and evaluation.

| | |
|---|---|
| **Priority rank** | 25 of 30 |
| **Track** | [5. Observe, test & search](../PRIORITY-30.md) |
| **Free status** | Open source |
| **Best for** | Seeing what an AI app is doing |
| **Official site** | [https://langfuse.com](https://langfuse.com) |
| **Pricing / limits** | [Check current pricing](https://langfuse.com/pricing) |

## Why it is high priority

Traces prompts, costs and failures so a beginner can understand why an AI app behaved strangely.

## Free plan & limits

- **Status:** Open source
- **Details:** Free self-hosted community edition; the cloud free tier has a monthly event allowance.
- Always verify on the [official pricing page](https://langfuse.com/pricing) — free tiers change often.

## How to get started

1. Create a free cloud project or self-host with Docker.
2. Add the SDK to your app and instrument one call.
3. Run the app and open the trace in the dashboard.
4. Use the trace to find the prompt that caused a bad result.

## Example prompt

```text
Show me how to instrument one Python function with Langfuse so I can see its prompt and response.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
