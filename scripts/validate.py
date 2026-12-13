#!/usr/bin/env python3
"""Validate every tool data file. Used locally and in CI on every pull request."""
import json
import os
import re
import sys

ROOT = "/home/srikar/vibe-coding-tools"
FILES = [
    ("data/tools.json", None, None),
    ("data/priority_tools.json", "priority_tools.json", 30),
    ("data/ai_tools_extra.json", "ai_tools_extra.json", 25),
]
REQUIRED = ["name", "slug", "category", "description", "url", "pricing", "free_status", "limits", "best_for"]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
errors = []
all_slugs = {}
all_names = {}


def fail(message):
    errors.append(message)


for path, label, expected_count in FILES:
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        fail(f"missing file: {path}")
        continue
    data = json.load(open(full, encoding="utf-8"))
    tools = data.get("tools") if isinstance(data, dict) else data
    if not isinstance(tools, list):
        fail(f"{path}: 'tools' must be a list")
        continue
    if expected_count and len(tools) != expected_count:
        fail(f"{path}: expected {expected_count} tools, found {len(tools)}")

    for i, tool in enumerate(tools, 1):
        where = f"{path}[{i}] {tool.get('name', '?')}"
        fields = REQUIRED
        if label:
            fields = [f for f in REQUIRED if f != "category"] + ["group", "why_priority" if label == "priority_tools.json" else "why_added"]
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

    if expected_count:
        ranks = [t.get("rank") for t in tools]
        if ranks != list(range(1, expected_count + 1)):
            fail(f"{path}: ranks must be 1..{expected_count} in order")

        guide_dir = os.path.join(ROOT, "docs", "priority-tools" if label == "priority_tools.json" else "ai-tools-extra")
        for tool in tools:
            guide = os.path.join(guide_dir, tool["slug"] + ".md")
            if not os.path.exists(guide):
                fail(f"{path}: missing generated guide {os.path.relpath(guide, ROOT)} — run the build script")

if errors:
    print(f"FAILED with {len(errors)} error(s):")
    for error in errors[:60]:
        print(" -", error)
    sys.exit(1)

total = sum(len(json.load(open(os.path.join(ROOT, p), encoding="utf-8"))["tools"]) for p, _, _ in FILES)
print(f"PASS: {total} tools across 3 tracks, no duplicate slugs or names, ranks and guides valid")
