# 15. Neon

> Serverless Postgres with branching, scale-to-zero compute and a free tier suitable for prototypes.

| | |
|---|---|
| **Priority rank** | 15 of 30 |
| **Track** | [3. Free backend & hosting](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Free serverless Postgres for apps |
| **Official site** | [https://neon.tech](https://neon.tech) |
| **Pricing / limits** | [Check current pricing](https://neon.tech/pricing) |

## Why it is high priority

Provides a real SQL database that scales to zero, so a demo app can stay online without a monthly bill.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free plan includes a small Postgres database with limited compute; idle projects scale to zero and paid plans add capacity.
- Always verify on the [official pricing page](https://neon.tech/pricing) — free tiers change often.

## How to get started

1. Create a free Neon project and copy the connection string.
2. Run the CREATE TABLE statement for your tasks.
3. Connect from your app with a Postgres client library.
4. Store the connection string in an environment variable.

## Example prompt

```text
Write a SQL table for tasks and a Node.js snippet that inserts and lists tasks using a connection string environment variable.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
