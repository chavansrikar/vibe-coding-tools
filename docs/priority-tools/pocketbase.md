# 14. PocketBase

> An open-source, single-file backend with SQLite, realtime subscriptions, auth and an admin dashboard.

| | |
|---|---|
| **Priority rank** | 14 of 30 |
| **Track** | [3. Free backend & hosting](../PRIORITY-30.md) |
| **Free status** | Open source |
| **Best for** | A one-file backend you can run anywhere |
| **Official site** | [https://pocketbase.io](https://pocketbase.io) |
| **Pricing / limits** | [Check current pricing](https://github.com/pocketbase/pocketbase) |

## Why it is high priority

A single executable gives you a database, auth and an admin UI, which is the simplest possible free backend for a small app.

## Free plan & limits

- **Status:** Open source
- **Details:** Completely free and open source; you only need a machine to run it.
- Always verify on the [official pricing page](https://github.com/pocketbase/pocketbase) — free tiers change often.

## How to get started

1. Download the PocketBase executable for your OS.
2. Run it with ./pocketbase serve and open the admin UI at localhost:8090.
3. Create a tasks collection with a text and a boolean field.
4. Use the JavaScript SDK from your app to create and read records.

## Example prompt

```text
Create a PocketBase collection for tasks and show the JavaScript to add, toggle and delete a record.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
