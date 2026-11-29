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

## License
By contributing you agree your work is licensed under the MIT License.
