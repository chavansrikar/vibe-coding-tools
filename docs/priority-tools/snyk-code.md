# 09. Snyk Code

> AI-powered static application security testing that finds vulnerabilities and shows how to fix them.

| | |
|---|---|
| **Priority rank** | 9 of 30 |
| **Track** | [2. AI assistants, reviewers & free models](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Free security scanning of generated code |
| **Official site** | [https://snyk.io](https://snyk.io) |
| **Pricing / limits** | [Check current pricing](https://snyk.io/pricing) |

## Why it is high priority

AI-generated code can contain insecure patterns; a free scan gives a beginner a safety check before publishing.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free tier includes a limited number of code scans per month for individuals; private and team scanning is paid.
- Always verify on the [official pricing page](https://snyk.io/pricing) — free tiers change often.

## How to get started

1. Create a free Snyk account and connect a repository.
2. Run a code scan from the dashboard or install the editor extension.
3. Open a finding and read the suggested fix.
4. Rescan after fixing to confirm the issue is gone.

## Example prompt

```text
Check this code for common security problems and explain how to fix each one.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
