# SEO and growth plan

Goal: make this repo easy to find, easy to contribute to, and useful enough that people star it, fork it and send pull requests.

## 1. Why this repo can rank

- **212 tool pages** with unique descriptions, limits and prompts — strong long-tail coverage.
- **11 category pages** plus three ranked overview pages for broad queries.
- A FAQ targeting question-style searches.
- An `llms.txt` so AI assistants can cite the repo accurately.
- A contribution loop (issue form, PR template, CI validation) that creates fresh, genuine activity.

## 2. GitHub discovery checklist

Set these in the repository settings:

- **Description:** `212 free AI tools for vibe coding — prompt-to-app builders, agents, editors, local models, hosting. Guides, limits, examples.`
- **Topics (15):** `vibe-coding`, `ai-tools`, `free-ai-tools`, `ai-coding`, `cursor`, `bolt-new`, `lovable`, `github-copilot`, `n8n`, `ollama`, `no-code`, `low-code`, `ai-agents`, `prompt-engineering`, `awesome-list`.
- **Website:** `https://chavansrikar.github.io/vibe-coding-tools/` (GitHub Pages: `master` branch, `/docs` folder).
- **Social preview:** use a 1280×640 image with the text `212 Free AI Tools for Vibe Coding` and `github.com/chavansrikar/vibe-coding-tools`.
- **Features:** Issues, Discussions (optional), and the `new tool` and `update` labels used by the issue forms.
- Pin the repo to your GitHub profile and add a README link from your other repositories.

## 3. Keyword map

| Intent | Primary phrase | Where it lives |
|---|---|---|
| Broad | best free AI tools for coding | README intro, `llms.txt`, `PRIORITY-30.md` |
| Beginner | how to start vibe coding | `beginner-walkthrough.md`, `FAQ.md` |
| Specific tool | `Bolt.new free limits`, `Cursor free tier`, `Ollama local coding` | individual guides |
| Build + host | free AI app builder with hosting | `FAQ.md`, Priority stage 3 |
| Agents | free MCP tools for AI agents | Priority stage 4, `AI-TOOLS-EXTRA.md` |
| Local | run coding model locally free | category `local-models.md`, extra stage 3 |
| Contribution | contribute AI tools GitHub | `CONTRIBUTING.md`, issue form, PR template |

Keep phrases natural. Never stuff keywords into tool descriptions.

## 4. README structure rules

- First 200 words must say what the repo is, who it is for and how many tools it has.
- Keep the three track links near the top.
- Use tables and short sentences; they are easier to scan and quote.
- Keep the "How to choose" table — it matches decision-style searches.
- Link the FAQ and the llms.txt explicitly.

## 5. Content to publish next

1. A short "Top 10 free tools to build an app this weekend" post linking to `PRIORITY-30.md`.
2. A "How to contribute an AI tool in 10 minutes" post linking to `CONTRIBUTING.md`.
3. A "Free local AI stack" post linking to `categories/local-models.md` and `AI-TOOLS-EXTRA.md`.
4. A "Vibe coding terms explained" post linking to `FAQ.md`.

## 6. Where to share

- **Hacker News:** title `Show HN: A directory of 212 free AI tools for vibe coding`.
- **Reddit:** r/webdev, r/opensource, r/LocalLLaMA, r/learnprogramming — share the specific guide, not just the repo.
- **Dev.to / Hashnode:** write the contribution tutorial with embedded links.
- **LinkedIn / X:** one tool per post with its guide link; rotate tracks.
- **Awesome lists:** submit to awesome-ai, awesome-cursor, awesome-llm and similar curated lists.
- **Newsletters:** low-key AI and developer newsletters accept resource links.

Always follow each community's self-promotion rules.

## 7. Contribution flywheel

- The `Add an AI tool` issue form collects complete entries.
- The PR template asks for validation steps.
- `.github/workflows/validate.yml` runs `scripts/validate.py` and `scripts/build_site.py --check` on every pull request.
- A good first contribution is fixing one broken link or adding one tool — say that in the README.
- Recognise contributors in a `CONTRIBUTORS.md` section generated from Git history (optional).

## 8. Website (GitHub Pages)

The public website is a dependency-free single-page app in `docs/`:

- `docs/index.html` — app shell, meta tags, inline theme bootstrap, static header/footer
- `docs/site-data.js` — generated data for all 212 tools (derived from the three data files and the generated guides)
- `docs/assets/site.css`, `docs/assets/site.js`, `docs/assets/favicon.svg` — hand-written styles, behaviour and icon
- `docs/.nojekyll` — serves the files as-is without Jekyll processing

Routes use hash URLs, so no server rewrites are needed:
`#/`, `#/tools?...`, `#/tool/<slug>`, `#/contribute`, `#/about`.

Regenerate and verify locally:

```bash
python3 scripts/build_site.py
python3 scripts/build_site.py --check
python3 scripts/validate.py
```

Publishing:

1. In repository settings → Pages, set **Source** to **Deploy from a branch**, branch `master`, folder `/docs`.
2. Keep `.nojekyll` in `docs/` so Pages serves the site without Jekyll. The older `docs/_config.yml`, `docs/Gemfile` and `docs/_layouts/` files are legacy Jekyll metadata and are not needed by the site.
3. The live site is <https://chavansrikar.github.io/vibe-coding-tools/> — add it to the repository **Website** field and submit it to Google Search Console and Bing Webmaster Tools.
4. The website's Suggest a tool form and the repository issue forms (`add-tool.yml`, `update-tool.yml`) share field ids and option labels; `scripts/build_site.py --check` fails if they drift.

GitHub displays raw Markdown for `docs/**/*.md`; the website renders the same guide content as plain-English pages. The Markdown guides remain the source of truth for tool steps, prompts and tips.

## 9. Measurement

Track monthly: stars, forks, unique issue authors, merged tool PRs, referrers from GitHub Insights, and pages indexed (if Pages is enabled). A healthy goal is more tool PRs from people who are not the maintainer.

## 10. Copy-paste one-liner

> A free, community-maintained directory of 212 AI tools for vibe coding — with individual guides, honest free-tier limits and example prompts. Browse the website: https://chavansrikar.github.io/vibe-coding-tools/ · Contributions welcome: https://github.com/chavansrikar/vibe-coding-tools
