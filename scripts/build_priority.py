#!/usr/bin/env python3
"""Build the separate Priority 30 track from data/priority_tools.json.

This is intentionally independent of build_repo.py so the original 155-tool
directory is never overwritten. It also patches README.md and CONTRIBUTING.md
with idempotent markers, so it is safe to run after build_repo.py.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = "<!-- priority-30-start -->"
END = "<!-- priority-30-end -->"

with open(os.path.join(ROOT, "data", "priority_tools.json"), encoding="utf-8") as f:
    DATA = json.load(f)
with open(os.path.join(ROOT, "data", "tools.json"), encoding="utf-8") as f:
    FULL = json.load(f)

TOOLS = DATA["tools"]
GROUPS = DATA["groups"]
GROUP_TITLES = {g["key"]: g["title"] for g in GROUPS}
with open(os.path.join(ROOT, "data", "ai_tools_extra.json"), encoding="utf-8") as f:
    EXTRA = json.load(f)
N_FULL = len(FULL["tools"])
N_PRI = len(TOOLS)
N_EXTRA = len(EXTRA["tools"])
N_TOTAL = N_FULL + N_PRI + N_EXTRA
N_TWO_TRACKS = N_FULL + N_PRI

assert len(TOOLS) == 30, f"Expected 30 priority tools, found {len(TOOLS)}"
slugs = [t["slug"] for t in TOOLS]
assert len(slugs) == len(set(slugs)), "Duplicate priority slugs"
existing = {t["slug"] for t in FULL["tools"]}
assert not (set(slugs) & existing), f"Priority tools must be new, not duplicates of the {N_FULL}"

OUT = os.path.join(ROOT, "docs", "priority-tools")
os.makedirs(OUT, exist_ok=True)


# ---------------------------------------------------------------- individual guides
for t in TOOLS:
    lines = [
        f"# {t['rank']:02d}. {t['name']}",
        "",
        f"> {t['description']}",
        "",
        "| | |",
        "|---|---|",
        f"| **Priority rank** | {t['rank']} of 30 |",
        f"| **Track** | [{GROUP_TITLES[t['group']]}](../PRIORITY-30.md) |",
        f"| **Free status** | {t['free_status']} |",
        f"| **Best for** | {t['best_for']} |",
        f"| **Official site** | [{t['url']}]({t['url']}) |",
        f"| **Pricing / limits** | [Check current pricing]({t['pricing']}) |",
        "",
        "## Why it is high priority",
        "",
        t["why_priority"],
        "",
        "## Free plan & limits",
        "",
        f"- **Status:** {t['free_status']}",
        f"- **Details:** {t['limits']}",
        f"- Always verify on the [official pricing page]({t['pricing']}) — free tiers change often.",
        "",
        "## How to get started",
        "",
    ]
    for i, step in enumerate(t["steps"], 1):
        lines.append(f"{i}. {step}")
    lines += [
        "",
        "## Example prompt",
        "",
        "```text",
        t["prompt"],
        "```",
        "",
        "## Tips for beginners",
        "",
        "- Start with one small project and change one thing at a time.",
        "- Never put an API key or token in source code — use an environment variable.",
        "- Check the free-tier limits before building or publishing something large.",
        "",
        "## See also",
        "",
        f"- [All 30 priority tools](../PRIORITY-30.md)",
        f"- [Full {N_FULL}-tool directory](../../README.md)",
        "",
    ]
    with open(os.path.join(OUT, t["slug"] + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ---------------------------------------------------------------- ranked overview
lines = [
    "# Priority 30 — free tools for building efficiently",
    "",
    f"> {DATA['description']}",
    "",
    f"> [!NOTE]",
    f"> {DATA['note']}",
    "",
    f"**{N_PRI} tools · {len(GROUPS)} stages · {N_TOTAL} tools across three tracks ({N_FULL} + {N_PRI} + {N_EXTRA}).**",
    "",
    "## The 30 tools, in priority order",
    "",
    "| # | Tool | Stage | Free status | Why it matters | Guide |",
    "|---:|---|---|---|---|---|",
]
for t in TOOLS:
    lines.append(
        f"| {t['rank']} | {t['name']} | {GROUP_TITLES[t['group']]} | {t['free_status']} | "
        f"{t['why_priority']} | [Guide](priority-tools/{t['slug']}.md) |"
    )

lines += ["", "## The six stages", ""]
for g in GROUPS:
    group_tools = [t for t in TOOLS if t["group"] == g["key"]]
    lines += [f"### {g['title']}", "", g["description"], ""]
    for t in group_tools:
        lines.append(f"- **{t['rank']:02d}. [{t['name']}](priority-tools/{t['slug']}.md)** — {t['why_priority']}")
    lines.append("")

lines += [
    "## Recommended stacks",
    "",
    "| Goal | Use these tools together |",
    "|---|---|",
    "| 30-minute prototype | Google AI Studio → Glitch → GitHub Pages |",
    "| App with a real database | Firebase Studio or Google AI Studio → Supabase → Cloudflare Pages |",
    f"| Zero-cost local build | Ollama (from the {N_FULL}) → Playwright MCP → PocketBase → Flet |",
    "| AI agent that does real work | GitHub Models → Playwright MCP → Composio → Langfuse |",
    "| Check code before presenting | CodeRabbit → Qodo → Sourcery → Snyk Code |",
    "| Publish a student project | GitHub Pages or Vercel → GitHub Models → Tavily → Helicone |",
    "",
    "## How to use this list",
    "",
    "1. Pick **one stage** that matches what you are stuck on, not all six at once.",
    "2. Choose the highest-ranked tool in that stage that you have not tried yet.",
    "3. Follow its individual guide and change only one thing at a time.",
    "4. When it works, export or publish it using a tool from stage 3.",
    "",
    "## Relationship to the main directory",
    "",
    f"The [{N_FULL}-tool directory](../README.md) is the broad reference. This track is a short, opinionated "
    f"shortlist of **additional** tools chosen for speed and free access. Tools here do not duplicate "
    f"the {N_FULL}, and each guide links to the full index.",
    "",
    "[← Back to full index](../README.md)",
    "",
]
with open(os.path.join(ROOT, "docs", "PRIORITY-30.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))


# ---------------------------------------------------------------- README patch
readme_path = os.path.join(ROOT, "README.md")
with open(readme_path, encoding="utf-8") as f:
    readme = f.read()

section = (
    START + "\n"
    "## Priority 30 — build faster, stay free\n\n"
    "A separate, high-priority track of **30 additional free-friendly tools** chosen for efficient "
    "building: browser workspaces, free AI reviewers, backends and hosting, agent superpowers, "
    "observability and Python-to-web tools. Each has its own guide.\n\n"
    "**[Open the Priority 30 guide](docs/PRIORITY-30.md)** — ranked, six stages, recommended stacks.\n\n"
    f"Together the repo now covers **{N_TWO_TRACKS} tools**: the original {N_FULL} across 11 categories, plus this "
    f"separate Priority 30 track. The 13-page PDF still covers the original 155.\n\n"
    + END
)

if START in readme and END in readme:
    readme = readme[: readme.index(START)] + section + readme[readme.index(END) + len(END):]
else:
    readme = readme.replace("\n## Download the PDF", "\n" + section + "\n## Download the PDF", 1)

readme = re.sub(
    r"\*\*Vibe coding\*\* means describing what you want in plain English and letting AI write the code\. This repo collects \*\*\d+ tools\*\* across \*\*\d+ categories\*\*\.",
    "**Vibe coding** means describing what you want in plain English and letting AI write the code. "
    f"This repo collects **{N_TWO_TRACKS} tools**: {N_FULL} across 11 categories, plus a separate "
    "[Priority 30](docs/PRIORITY-30.md) track of free tools for efficient building.",
    readme,
)
with open(readme_path, "w", encoding="utf-8") as f:
    f.write(readme)


# ---------------------------------------------------------------- CONTRIBUTING patch
contrib_path = os.path.join(ROOT, "CONTRIBUTING.md")
with open(contrib_path, encoding="utf-8") as f:
    contrib = f.read()

cstart = "<!-- priority-contrib-start -->"
cend = "<!-- priority-contrib-end -->"
csection = (
    cstart + "\n"
    "## The three tracks and where to add a tool\n\n"
    "| Track | Data file | Build command | Generated docs |\n"
    "|---|---|---|---|\n"
    f"| Full directory ({N_FULL}) | `data/tools.json` | `python3 scripts/build_repo.py` | `docs/tools/`, `docs/categories/` |\n"
    "| Priority 30 | `data/priority_tools.json` | `python3 scripts/build_priority.py` | `docs/PRIORITY-30.md`, `docs/priority-tools/` |\n"
    "| AI tools extra (25) | `data/ai_tools_extra.json` | `python3 scripts/build_extra.py` | `docs/AI-TOOLS-EXTRA.md`, `docs/ai-tools-extra/` |\n\n"
    "Priority and extra entries need `rank`, `group`, `why_priority` or `why_added`, `steps` and `prompt` "
    "in addition to the fields listed above.\n\n"
    "## Contribution flow\n\n"
    "1. Search all three data files first — duplicates are rejected.\n"
    "2. Open an issue with the **Add an AI tool** template, or claim an existing one.\n"
    "3. Edit the correct data file. Use a kebab-case `slug` and only `https://` links.\n"
    "4. Describe free limits qualitatively and link to official pricing. Never quote exact prices.\n"
    "5. Run `python3 scripts/validate.py` — it checks duplicates, ranks, required fields and generated guides.\n"
    "6. Run the matching build command and commit the data file **and** the generated guides.\n"
    "7. Fill in the pull request template. CI reruns validation on every pull request.\n\n"
    "## Style rules\n\n"
    "- Beginner-friendly, jargon-free descriptions.\n"
    "- No personal data, real credentials or private account names.\n"
    "- Be honest: mark paid or reference-only tools clearly.\n"
    "- Respect the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security policy](SECURITY.md).\n\n"
    + cend
)
if cstart in contrib and cend in contrib:
    contrib = contrib[: contrib.index(cstart)] + csection + contrib[contrib.index(cend) + len(cend):]
else:
    contrib = contrib.replace("\n## License", "\n" + csection + "\n## License", 1)
with open(contrib_path, "w", encoding="utf-8") as f:
    f.write(contrib)

print(f"Priority 30 built: {len(TOOLS)} tools, {len(GROUPS)} stages")
print(f"  guides: docs/priority-tools/ ({len(os.listdir(OUT))} files)")
print("  overview: docs/PRIORITY-30.md")
print("  patched: README.md, CONTRIBUTING.md")
