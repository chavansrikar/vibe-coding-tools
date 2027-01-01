# Contributing

Thanks for helping improve this list!

**Website:** <https://chavansrikar.github.io/vibe-coding-tools/> — browse, search and filter all 212 guides in plain English, and suggest a tool through the pre-filled GitHub form.

## Ways to contribute
- Fix a broken link or outdated free-tier limit.
- Add a new tool through the [Add an AI tool issue form](https://github.com/chavansrikar/vibe-coding-tools/issues/new?template=add-tool.yml) or the website's [Suggest a tool](https://chavansrikar.github.io/vibe-coding-tools/#/contribute) page (open an issue first so we can avoid duplicates).
- Report a changed free plan with the [Update a tool issue form](https://github.com/chavansrikar/vibe-coding-tools/issues/new?template=update-tool.yml).
- Improve an install guide with clearer steps.

## Adding a tool
1. Edit the matching data file: `data/tools.json`, `data/priority_tools.json` or `data/ai_tools_extra.json` (see the track table below). Entries need: name, slug, url, pricing, free_status, limits, best_for, and category for the full directory.
2. Run `python3 scripts/validate.py`.
3. Run `python3 scripts/build_repo.py` to regenerate all guides and the website, or run the matching build script plus `python3 scripts/build_site.py`.
4. Commit the data file, the generated guides and the regenerated website files (`docs/index.html`, `docs/site-data.js`).

## Website
The public website lives in `docs/` and is published with GitHub Pages. `python3 scripts/build_site.py` generates `docs/index.html` and `docs/site-data.js` from the three data files and the generated guides; `docs/assets/` holds the hand-written CSS, JS and icon. Do not edit generated website files by hand.

## Style
- Keep descriptions beginner-friendly and jargon-free.
- Never state exact prices — they change. Describe limits qualitatively and link to official pricing.
- Be honest: mark paid/reference-only tools clearly.
- Include an affiliation note when you work on or built a listed tool.
- No personal data, real credentials or private account names.
- Respect the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security policy](SECURITY.md).

<!-- priority-contrib-start -->
## The three tracks and where to add a tool

| Track | Data file | Build command | Generated docs |
|---|---|---|---|
| Full directory (157) | `data/tools.json` | `python3 scripts/build_repo.py` | `docs/tools/`, `docs/categories/` |
| Priority 30 | `data/priority_tools.json` | `python3 scripts/build_priority.py` | `docs/PRIORITY-30.md`, `docs/priority-tools/` |
| AI tools extra (25) | `data/ai_tools_extra.json` | `python3 scripts/build_extra.py` | `docs/AI-TOOLS-EXTRA.md`, `docs/ai-tools-extra/` |

Priority and extra entries need `rank`, `group`, `why_priority` or `why_added`, `steps` and `prompt` in addition to the fields listed above.

## Contribution flow

1. Search all three data files first — duplicates are rejected.
2. Open an issue with the **Add an AI tool** template (or the website's Suggest a tool form), or claim an existing one.
3. Edit the correct data file. Use a kebab-case `slug` and only `https://` links.
4. Describe free limits qualitatively and link to official pricing. Never quote exact prices.
5. Run `python3 scripts/validate.py` — it checks duplicates, ranks, required fields, generated guides and website sync.
6. Run the matching build command (or `python3 scripts/build_repo.py`, which rebuilds all three tracks and the website) and commit the data file, generated guides and regenerated website files.
7. Fill in the pull request template. CI reruns validation on every pull request.

<!-- priority-contrib-end -->
## License
By contributing you agree your work is licensed under the MIT License.
