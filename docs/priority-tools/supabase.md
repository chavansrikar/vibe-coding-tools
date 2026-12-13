# 12. Supabase

> An open-source Firebase alternative with Postgres, authentication, storage and vector search on a generous free tier.

| | |
|---|---|
| **Priority rank** | 12 of 30 |
| **Track** | [3. Free backend & hosting](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Free Postgres, auth and storage |
| **Official site** | [https://supabase.com](https://supabase.com) |
| **Pricing / limits** | [Check current pricing](https://supabase.com/pricing) |

## Why it is high priority

Adds a real database and login to a prototype without a credit card, which is the usual point where free projects stop working.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free project includes a small database, storage and auth allowance; projects pause after extended inactivity.
- Always verify on the [official pricing page](https://supabase.com/pricing) — free tiers change often.

## How to get started

1. Sign up at supabase.com and create a new project.
2. Create a table named tasks with a text column.
3. Turn on Row Level Security before adding real users.
4. Copy the project URL and anon key into your app's environment file.

## Example prompt

```text
Create a Supabase table for tasks with id, text and done, and write the JavaScript to add, list and delete tasks.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
