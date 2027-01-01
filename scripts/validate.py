#!/usr/bin/env python3
"""Validate every tool data file. Used locally and in CI on every pull request.

The project root is derived from this script's location so the validator works
both in a local checkout and in a GitHub Actions runner checkout.
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [
    ("data/tools.json", None, None),
    ("data/priority_tools.json", "priority_tools.json", 30),
    ("data/ai_tools_extra.json", "ai_tools_extra.json", 25),
]
REQUIRED = [
    "name",
    "slug",
    "category",
    "description",
    "url",
    "pricing",
    "free_status",
    "limits",
    "best_for",
]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# Kept in sync with data/schema.json (see SCHEMA_FREE below).
SCHEMA_FREE = {
    "Free",
    "Free tier",
    "Free credits",
    "Free trial",
    "Free starter",
    "Open source",
    "Limited / paid",
    "Paid",
    "Paid (API)",
    "Free / varies",
    "Free to audit",
}
errors = []
warnings = []
all_slugs = {}
all_names = {}
all_urls = {}
tracks = {}


def fail(message):
    errors.append(message)


def warn(message):
    warnings.append(message)


def rel(path):
    return os.path.relpath(path, ROOT)


for path, label, expected_count in FILES:
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        fail(f"missing file: {path}")
        continue
    try:
        data = json.load(open(full, encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"{path}: invalid JSON ({exc})")
        continue
    tools = data.get("tools") if isinstance(data, dict) else data
    if not isinstance(tools, list):
        fail(f"{path}: 'tools' must be a list")
        continue
    tracks[path] = tools
    if expected_count and len(tools) != expected_count:
        fail(f"{path}: expected {expected_count} tools, found {len(tools)}")

    for i, tool in enumerate(tools, 1):
        where = f"{path}[{i}] {tool.get('name', '?')}"
        fields = REQUIRED
        if label:
            fields = [f for f in REQUIRED if f != "category"] + [
                "group",
                "why_priority" if label == "priority_tools.json" else "why_added",
            ]
        for key in fields:
            if not tool.get(key):
                fail(f"{where}: missing required field '{key}'")
        slug = tool.get("slug", "")
        if slug and not SLUG.match(slug):
            fail(f"{where}: invalid slug '{slug}'")
        for key in ("url", "pricing"):
            value = tool.get(key, "")
            if value and not value.startswith("https://"):
                fail(f"{where}: {key} must be an https URL")
        if slug in all_slugs:
            fail(f"{where}: duplicate slug '{slug}' also in {all_slugs[slug]}")
        all_slugs[slug] = path
        name = tool.get("name", "").lower().strip()
        if name in all_names:
            fail(f"{where}: duplicate name also in {all_names[name]}")
        all_names[name] = path
        url = tool.get("url", "").rstrip("/")
        if url:
            if url in all_urls and all_urls[url] != path:
                warn(
                    f"{where}: URL shared with {all_urls[url]} (product-family pages are allowed)"
                )
            all_urls.setdefault(url, path)
        if tool.get("free_status") and tool["free_status"] not in SCHEMA_FREE:
            warn(
                f"{where}: free_status '{tool['free_status']}' is outside data/schema.json enum"
            )

    if expected_count:
        ranks = [t.get("rank") for t in tools]
        if ranks != list(range(1, expected_count + 1)):
            fail(f"{path}: ranks must be 1..{expected_count} in order")

# Every track's generated guides must exist.
GUIDE_DIRS = {
    "data/tools.json": ("docs/tools", None),
    "data/priority_tools.json": ("docs/priority-tools", "priority_tools.json"),
    "data/ai_tools_extra.json": ("docs/ai-tools-extra", "ai_tools_extra.json"),
}
for path, (guide_dir, label) in GUIDE_DIRS.items():
    for tool in tracks.get(path, []):
        guide = os.path.join(ROOT, guide_dir, tool["slug"] + ".md")
        if not os.path.exists(guide):
            fail(
                f"{path}: missing generated guide {rel(guide)} — run the matching build script"
            )

# Category membership and per-category count consistency.
main_tools = tracks.get("data/tools.json", [])
main_data = (
    json.load(open(os.path.join(ROOT, "data", "tools.json"), encoding="utf-8"))
    if "data/tools.json" in tracks
    else {}
)
categories = [c["key"] for c in main_data.get("categories", [])]
for tool in main_tools:
    cat = tool.get("category")
    if cat not in categories:
        fail(f"data/tools.json {tool.get('name', '?')}: unknown category '{cat}'")

for cat in categories:
    expected = sum(1 for t in main_tools if t["category"] == cat)
    cat_page = os.path.join(ROOT, "docs", "categories", cat + ".md")
    if not os.path.exists(cat_page):
        fail(f"missing category page: docs/categories/{cat}.md")
        continue
    text = open(cat_page, encoding="utf-8").read()
    m = re.search(r"\*\*(\d+) tools? in this category\.\*\*", text)
    if not m or int(m.group(1)) != expected:
        fail(f"docs/categories/{cat}.md: category count mismatch (expected {expected})")

readme_path = os.path.join(ROOT, "README.md")
if os.path.exists(readme_path):
    readme = open(readme_path, encoding="utf-8").read()
    for cat in categories:
        expected = sum(1 for t in main_tools if t["category"] == cat)
        m = re.search(
            r"\]\(docs/categories/" + re.escape(cat) + r"\.md\) — (\d+) tools\.", readme
        )
        if not m or int(m.group(1)) != expected:
            fail(
                f"README.md: count for category '{cat}' does not match data/tools.json (expected {expected})"
            )
    total = sum(len(tracks.get(p, [])) for p, _, _ in FILES)
    for pattern in (
        r"collects \*\*(\d+) AI? tools?\*\*",
        r"covers \*\*(\d+) AI? tools?\*\*",
        r"cover \*\*(\d+) AI? tools?\*\*",
    ):
        for found in re.findall(pattern, readme):
            if int(found) != total:
                fail(
                    f"README.md: total tool count {found} does not match data tracks ({total})"
                )

# Generator/data reproducibility: build_repo.py declarations must match data/tools.json.
generator = os.path.join(ROOT, "scripts", "build_repo.py")
if os.path.exists(generator) and main_tools:
    declared = re.findall(
        r'^tool\(\s*"([^"]+)",\s*"([^"]+)"',
        open(generator, encoding="utf-8").read(),
        re.M,
    )
    expected = [(t.get("name"), t.get("category")) for t in main_tools]
    if declared != expected:
        fail(
            "scripts/build_repo.py tool declarations are out of sync with data/tools.json — rerun the generator"
        )

# No orphan guides or README rows that are not backed by data/tools.json.
main_slugs = {t.get("slug") for t in main_tools}
if main_slugs:
    tools_dir = os.path.join(ROOT, "docs", "tools")
    if os.path.isdir(tools_dir):
        for fn in sorted(os.listdir(tools_dir)):
            if fn.endswith(".md") and fn[:-3] not in main_slugs:
                fail(
                    f"docs/tools/{fn}: generated guide has no matching entry in data/tools.json"
                )
    if os.path.exists(readme_path):
        for slug in re.findall(r"\[Guide\]\(docs/tools/([a-z0-9-]+)\.md\)", readme):
            if slug not in main_slugs:
                fail(
                    f"README.md: guide 'docs/tools/{slug}.md' has no matching entry in data/tools.json"
                )
    for cat in categories:
        cat_page = os.path.join(ROOT, "docs", "categories", cat + ".md")
        if os.path.exists(cat_page):
            cat_text = open(cat_page, encoding="utf-8").read()
            for slug in re.findall(
                r"\[Guide\]\(\.\./tools/([a-z0-9-]+)\.md\)", cat_text
            ):
                if slug not in main_slugs:
                    fail(
                        f"docs/categories/{cat}.md: guide '{slug}' has no matching entry in data/tools.json"
                    )

# Documentation link consistency (relative links only, no network access).
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [
        d
        for d in dirnames
        if d not in (".git", "__pycache__", ".venv", "venv", "node_modules")
    ]
    for filename in filenames:
        if not filename.endswith(".md"):
            continue
        page = os.path.join(dirpath, filename)
        text = open(page, encoding="utf-8").read()
        for match in re.finditer(r"\]\(([^)]+)\)", text):
            target = match.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(dirpath, target))):
                fail(f"{rel(page)}: broken internal link '{target}'")

# Website: generated site sync, hand-authored sources and issue-form alignment.
SITE_URL = "https://chavansrikar.github.io/vibe-coding-tools/"
for path in (
    "docs/assets/site.css",
    "docs/assets/site.js",
    "docs/assets/favicon.svg",
    "docs/.nojekyll",
):
    if not os.path.exists(os.path.join(ROOT, path)):
        fail(f"missing website source file: {path}")
for path in ("docs/index.html", "docs/site-data.js"):
    if not os.path.exists(os.path.join(ROOT, path)):
        fail(f"missing generated website file: {path} — run python3 scripts/build_site.py")
for path in ("README.md", "CONTRIBUTING.md"):
    page = os.path.join(ROOT, path)
    if os.path.exists(page):
        text = open(page, encoding="utf-8").read()
        if SITE_URL not in text:
            fail(f"{path}: missing live website link {SITE_URL}")
for path in (
    "README.md",
    "CONTRIBUTING.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/add-tool.yml",
    ".github/ISSUE_TEMPLATE/update-tool.yml",
    "docs/index.html",
    "docs/site-data.js",
):
    full = os.path.join(ROOT, path)
    if os.path.exists(full):
        text = open(full, encoding="utf-8").read()
        if "/blob/main/" in text:
            fail(f"{path}: links still point at /blob/main/ (default branch is master)")

if not errors:
    import subprocess

    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "build_site.py"), "--check"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        output = (proc.stdout + proc.stderr).strip().replace("\n", " | ")
        fail("website out of sync — " + (output or "scripts/build_site.py --check failed"))

for message in warnings:
    print("WARN:", message)

if errors:
    print(f"FAILED with {len(errors)} error(s) [ROOT={ROOT}]:")
    for error in errors[:60]:
        print(" -", error)
    sys.exit(1)

total = sum(len(tracks.get(p, [])) for p, _, _ in FILES)
print(
    f"PASS: {total} tools across 3 tracks, no duplicate slugs or names, ranks, guides, counts and links valid"
)
