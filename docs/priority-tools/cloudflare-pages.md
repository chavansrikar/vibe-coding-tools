# 16. Cloudflare Pages

> Git-connected static site hosting with automatic builds, previews and a free subdomain.

| | |
|---|---|
| **Priority rank** | 16 of 30 |
| **Track** | [3. Free backend & hosting](../PRIORITY-30.md) |
| **Free status** | Free tier |
| **Best for** | Fast global hosting for static apps |
| **Official site** | [https://pages.cloudflare.com](https://pages.cloudflare.com) |
| **Pricing / limits** | [Check current pricing](https://developers.cloudflare.com/pages/platform/limits/) |

## Why it is high priority

Publishes a static site to a global network for free, with automatic deploys from a Git repository.

## Free plan & limits

- **Status:** Free tier
- **Details:** Free plan includes generous builds and bandwidth; paid plans add advanced features and higher limits.
- Always verify on the [official pricing page](https://developers.cloudflare.com/pages/platform/limits/) — free tiers change often.

## How to get started

1. Push your project to a GitHub repository.
2. In Cloudflare Pages, connect the repository.
3. Set the build command and output folder (for example, none and dist).
4. Deploy and open the generated pages.dev URL.

## Example prompt

```text
Give me the build command and output directory for a plain HTML/CSS/JS site, and a checklist for deploying it to Cloudflare Pages.
```

## Tips for beginners

- Start with one small project and change one thing at a time.
- Never put an API key or token in source code — use an environment variable.
- Check the free-tier limits before building or publishing something large.

## See also

- [All 30 priority tools](../PRIORITY-30.md)
- [Full 155-tool directory](../../README.md)
