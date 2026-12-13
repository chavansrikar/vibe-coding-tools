#!/usr/bin/env python3
"""Build the 'AI tools extra' track from data/ai_tools_extra.json."""
import json
import os

ROOT = "/home/srikar/vibe-coding-tools"
START = "<!-- ai-tools-extra-start -->"
END = "<!-- ai-tools-extra-end -->"

with open(os.path.join(ROOT, "data", "ai_tools_extra.json"), encoding="utf-8") as f:
    DATA = json.load(f)
with open(os.path.join(ROOT, "data", "tools.json"), encoding="utf-8") as f:
    FULL = json.load(f)
with open(os.path.join(ROOT, "data", "priority_tools.json"), encoding="utf-8") as f:
    PRIORITY = json.load(f)

TOOLS = DATA["tools"]
GROUPS = DATA["groups"]
TITLES = {g["key"]: g["title"] for g in GROUPS}

assert len(TOOLS) == 25, f"Expected 25 extra tools, found {len(TOOLS)}"
slugs = [t["slug"] for t in TOOLS]
assert len(slugs) == len(set(slugs)), "Duplicate extra slugs"
known = {t["slug"] for t in FULL["tools"]} | {t["slug"] for t in PRIORITY["tools"]}
assert not (set(slugs) & known), "Extra tools must not duplicate existing tracks"
assert [t["rank"] for t in TOOLS] == list(range(1, 26)), "Ranks must be 1..25"

OUT = os.path.join(ROOT, "docs", "ai-tools-extra")
os.makedirs(OUT, exist_ok=True)

for t in TOOLS:
    lines = [
        f"# {t['rank']:02d}. {t['name']}",
        "",
        f"> {t['description']}",
        "",
        "| | |",
        "|---|---|",
        f"| **Rank** | {t['rank']} of 25 |",
        f"| **Track** | [{TITLES[t['group']]}](../AI-TOOLS-EXTRA.md) |",
        f"| **Free status** | {t['free_status']} |",
        f"| **Best for** | {t['best_for']} |",
        f"| **Official site** | [{t['url']}]({t['url']}) |",
        f"| **Pricing / limits** | [Check current pricing]({t['pricing']}) |",
        "",
        "## Why this tool is included",
        "",
        t["why_added"],
        "",
        "## Free plan & limits",
        "",
        f"- **Status:** {t['free_status']}",
        f"- **Details:** {t['limits']}",
        f"- Verify on the [official pricing page]({t['pricing']}) — free tiers change often.",
        "",
        "## How to get started",
        "",
    ]
    lines += [f"{i}. {s}" for i, s in enumerate(t["steps"], 1)]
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
        "- Start with one small task and change one thing at a time.",
        "- Never place an API key or token in source code — use an environment variable.",
        "- Check the license and free limits before using a generated asset commercially.",
        "",
        "## See also",
        "",
        f"- [All 25 extra tools](../AI-TOOLS-EXTRA.md)",
        "- [Priority 30 track](../PRIORITY-30.md)",
        "- [Full directory](../../README.md)",
        "",
    ]
    with open(os.path.join(OUT, t["slug"] + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

lines = [
    "# AI tools extra — 25 more free and open tools",
    "",
    f"> {DATA['description']}",
    "",
    "> [!NOTE]",
    f"> {DATA['note']}",
    "",
    "**25 tools · 5 groups · 210 tools across all three tracks.**",
    "",
    "## All 25 tools",
    "",
    "| # | Tool | Group | Free status | Why it is here | Guide |",
    "|---:|---|---|---|---|---|",
]
for t in TOOLS:
    lines.append(
        f"| {t['rank']} | {t['name']} | {TITLES[t['group']]} | {t['free_status']} | "
        f"{t['why_added']} | [Guide](ai-tools-extra/{t['slug']}.md) |"
    )
lines += ["", "## Groups", ""]
for g in GROUPS:
    lines += [f"### {g['title']}", "", g["description"], ""]
    for t in [x for x in TOOLS if x["group"] == g["key"]]:
        lines.append(f"- **{t['rank']:02d}. [{t['name']}](ai-tools-extra/{t['slug']}.md)** — {t['best_for']}")
    lines.append("")
lines += [
    "## How this track fits the repo",
    "",
    "- [Full 155-tool directory](../README.md) — the broad reference.",
    "- [Priority 30](PRIORITY-30.md) — free tools for efficient building.",
    "- This track — agents, free compute, local models, frameworks and content tools.",
    "",
    "No tool is repeated across the three tracks. Together they cover **210 AI tools** "
    "with individual guides and official pricing links.",
    "",
    "[← Back to full index](../README.md)",
    "",
]
with open(os.path.join(ROOT, "docs", "AI-TOOLS-EXTRA.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

path = os.path.join(ROOT, "README.md")
readme = open(path, encoding="utf-8").read()
section = (
    START + "\n"
    "## AI tools extra — 25 more free and open tools\n\n"
    "A third track covering autonomous agents, free compute, local models, AI frameworks and "
    "content/voice tools. No duplicates with the other tracks.\n\n"
    "**[Open the AI tools extra guide](docs/AI-TOOLS-EXTRA.md)** — 25 ranked tools, five groups.\n\n"
    "The repo now covers **210 AI tools** across three tracks. The 13-page PDF still documents "
    "the original 155.\n\n"
    "More: [FAQ](docs/FAQ.md) · [SEO and growth plan](docs/SEO.md) · "
    "[llms.txt](llms.txt) · [Code of Conduct](CODE_OF_CONDUCT.md).\n\n"
    + END
)
if START in readme and END in readme:
    readme = readme[: readme.index(START)] + section + readme[readme.index(END) + len(END):]
else:
    readme = readme.replace("\n## Download the PDF", "\n" + section + "\n## Download the PDF", 1)
readme = readme.replace(
    "This repo collects **185 tools**: 155 across 11 categories, plus a separate "
    "[Priority 30](docs/PRIORITY-30.md) track of free tools for efficient building.",
    "This repo collects **210 AI tools** across three tracks: 155 across 11 categories, "
    "[Priority 30](docs/PRIORITY-30.md) free building tools, and "
    "[25 extra tools](docs/AI-TOOLS-EXTRA.md) for agents, compute and content.",
)
readme = readme.replace(
    "Together the repo now covers **185 tools**: the original 155 across 11 categories, plus this "
    "separate Priority 30 track. The 13-page PDF still covers the original 155.",
    "Together the three tracks cover **210 tools**. The 13-page PDF still covers the original 155.",
)
open(path, "w", encoding="utf-8").write(readme)

print(f"AI tools extra built: {len(TOOLS)} tools, {len(GROUPS)} groups")
print(f"  guides: docs/ai-tools-extra/ ({len(os.listdir(OUT))} files)")
print("  overview: docs/AI-TOOLS-EXTRA.md")
print("  patched: README.md")
