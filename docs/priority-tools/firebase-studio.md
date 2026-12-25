# 02. Firebase Studio

> Google's agentic workspace that turns a description into a full-stack app connected to Firebase services, with a browser IDE and preview.

| | |
|---|---|
| **Priority rank** | 2 of 30 |
| **Track** | [1. Start free, no setup](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Prompt-to-app with a real backend attached |
| **Official site** | [https://studio.firebase.google.com](https://studio.firebase.google.com) |
| **Pricing / limits** | [Check current pricing](https://firebase.google.com/pricing) |

## Why it is high priority

Combines an AI app builder with Firebase auth, database and hosting, so a prototype can become a deployed app in one place.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free tier includes a limited number of workspace credits and previews; heavier usage and production hosting are billed.
- Always verify on the [official pricing page](https://firebase.google.com/pricing) — free tiers change often.

## How to get started

1. Open Firebase Studio and sign in with Google.
2. Choose to create an app from a prompt and paste a specific description.
3. Review the generated files and preview the running app.
4. Connect Firebase Authentication or Firestore only when the app needs them.

## Example prompt

```text
Build a to-do web app with email sign-in and a Firestore list of tasks. Include add, done and delete. Explain which files you changed.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 156-tool directory](../../README.md)
