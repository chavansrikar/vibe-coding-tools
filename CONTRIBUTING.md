# Contributing

Thanks for helping improve this list!

## Ways to contribute
- Fix a broken link or outdated free-tier limit.
- Add a new tool (open an issue first so we can avoid duplicates).
- Improve an install guide with clearer steps.

## Adding a tool
1. Edit `data/tools.json` and add an entry with: name, slug, category, description, url, pricing, free_status, limits, best_for.
2. Run `python3 scripts/build_repo.py` to regenerate all guides.
3. Commit both the data file and generated guides.

## Style
- Keep descriptions beginner-friendly and jargon-free.
- Never state exact prices — they change. Describe limits qualitatively and link to official pricing.
- Be honest: mark paid/reference-only tools clearly.

<!-- priority-contrib-start -->
## The three tracks and where to add a tool

| Track | Data file | Build command | Generated docs |
|---|---|---|---|
| Full directory (155) | `data/tools.json` | `python3 scripts/build_repo.py` | `docs/tools/`, `docs/categories/` |
| Priority 30 | `data/priority_tools.json` | `python3 scripts/build_priority.py` | `docs/PRIORITY-30.md`, `docs/priority-tools/` |
| AI tools extra (25) | `data/ai_tools_extra.json` | `python3 scripts/build_extra.py` | `docs/AI-TOOLS-EXTRA.md`, `docs/ai-tools-extra/` |

Priority and extra entries need `rank`, `group`, `why_priority` or `why_added`, `steps` and `prompt` in addition to the fields listed above.

## Contribution flow

1. Search all three data files first — duplicates are rejected.
2. Open an issue with the **Add an AI tool** template, or claim an existing one.
3. Edit the correct data file. Use a kebab-case `slug` and only `https://` links.
4. Describe free limits qualitatively and link to official pricing. Never quote exact prices.
5. Run `python3 scripts/validate.py` — it checks duplicates, ranks, required fields and generated guides.
6. Run the matching build command and commit the data file **and** the generated guides.
7. Fill in the pull request template. CI reruns validation on every pull request.

## Style rules

- Beginner-friendly, jargon-free descriptions.
- No personal data, real credentials or private account names.
- Be honest: mark paid or reference-only tools clearly.
- Respect the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security policy](SECURITY.md).

<!-- priority-contrib-end -->
## License
By contributing you agree your work is licensed under the MIT License.
