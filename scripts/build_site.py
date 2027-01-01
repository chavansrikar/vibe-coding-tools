#!/usr/bin/env python3
"""Build the static website (docs/index.html + docs/site-data.js).

The website is a dependency-free single-page app served from docs/ on GitHub
Pages. This script is the single source of truth for the site's generated
content: it reads the three data tracks, parses the generated Markdown guides
so the site always matches the repository guides, and emits:

  docs/site-data.js   combined, structured data for all 212 tools
  docs/index.html     app shell + static header/footer + asset cache busting

Hand-authored assets live in docs/assets/ (site.css, site.js, favicon.svg).
The generator also checks that the GitHub issue forms used for prefilled
contributions stay in sync with the schema and the form options emitted here.

Run `python3 scripts/build_site.py --check` to verify generated files are in
sync without writing anything (also called from scripts/validate.py and CI).
"""

import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/chavansrikar/vibe-coding-tools"
SITE_URL = "https://chavansrikar.github.io/vibe-coding-tools/"
GUIDE_BASE = REPO + "/blob/master/"
PUBLIC_BRANCH = "master"

TRACK_META = {
    "full": {
        "label": "Full directory",
        "short": "157 tools across 11 categories",
        "file": "data/tools.json",
        "guideDir": "docs/tools",
    },
    "priority": {
        "label": "Priority 30",
        "short": "30 hand-picked free-friendly tools in 6 stages",
        "file": "data/priority_tools.json",
        "guideDir": "docs/priority-tools",
    },
    "extra": {
        "label": "AI tools extra",
        "short": "25 extra tools for agents, compute, local AI, frameworks and content",
        "file": "data/ai_tools_extra.json",
        "guideDir": "docs/ai-tools-extra",
    },
}

# Human option labels used in the GitHub Add-tool issue form. The site's
# contribution form uses the exact same strings so query-param prefills select
# the right dropdown option. Kept in sync with .github/ISSUE_TEMPLATE/add-tool.yml
# by load_form_config() below.
FORM_TRACKS = [
    ("full", "Full directory (all categories)"),
    ("priority", "Priority 30 (free tools for efficient building)"),
    ("extra", "AI tools extra (agents, compute, local, frameworks, content)"),
]
FORM_NOT_SURE_CATEGORY = "Not sure / maintainer decides"

# Plain-language glosses for every free_status used in the data, including the
# legacy variants that sit outside the schema enum. build_data() fails if a
# tool uses a status that is missing here, so the site never shows an
# unexplained badge.
STATUS_META = {
    "Free": {
        "tone": "green",
        "short": "No cost",
        "freeRank": 0,
        "gloss": "Free to use without paying for the core tool.",
    },
    "Free tier": {
        "tone": "green",
        "short": "Free plan, with limits",
        "freeRank": 1,
        "gloss": "Has a free plan with usage limits; paid plans unlock more.",
    },
    "Free starter": {
        "tone": "green",
        "short": "Free starting allowance",
        "freeRank": 1,
        "gloss": "A free starting allowance is included; larger use needs a paid plan.",
    },
    "Open source": {
        "tone": "purple",
        "short": "Free to use and self-host",
        "freeRank": 0,
        "gloss": "Source code is open; you can use and self-host it for free.",
    },
    "Free to audit": {
        "tone": "green",
        "short": "Free to audit",
        "freeRank": 0,
        "gloss": "Free to read and audit; optional certificates or extras may cost money.",
    },
    "Free credits": {
        "tone": "blue",
        "short": "Starter credits, then paid",
        "freeRank": 2,
        "gloss": "Comes with free starter credits; more usage usually costs money.",
    },
    "Free / package": {
        "tone": "blue",
        "short": "Free core, paid extras",
        "freeRank": 2,
        "gloss": "Free core access; some packaging, features or commercial use may be paid.",
    },
    "Free trial": {
        "tone": "amber",
        "short": "Free for a limited time",
        "freeRank": 2,
        "gloss": "Free for a limited time or amount; continued use usually needs a paid plan.",
    },
    "Free trial credits": {
        "tone": "amber",
        "short": "Trial credits, then paid",
        "freeRank": 2,
        "gloss": "Free trial credits to start; more usage usually needs a paid plan.",
    },
    "Free / varies": {
        "tone": "neutral",
        "short": "Free options vary",
        "freeRank": 3,
        "gloss": "Some free access exists, but limits vary by use or region.",
    },
    "Limited / paid": {
        "tone": "amber",
        "short": "Partly free, partly paid",
        "freeRank": 3,
        "gloss": "Only part of the tool is free; key features need a paid plan.",
    },
    "Paid": {
        "tone": "red",
        "short": "Reference only",
        "freeRank": 4,
        "gloss": "Not free — listed for reference so you know it exists.",
    },
    "Paid (API)": {
        "tone": "red",
        "short": "Paid API key",
        "freeRank": 4,
        "gloss": "Requires a paid API key or plan — listed for reference only.",
    },
    "Paid bundle": {
        "tone": "red",
        "short": "Paid bundle",
        "freeRank": 4,
        "gloss": "Only available as part of a paid bundle — listed for reference only.",
    },
}

FEATURED_SLUGS = [
    "lovable",
    "bolt-new",
    "chatgpt",
    "claude",
    "cursor",
    "google-ai-studio",
]


# ---------------------------------------------------------------------------
# Markdown guide parsing
# ---------------------------------------------------------------------------
def parse_sections(text):
    """Split a guide into {heading: [lines]} preserving order."""
    sections = {}
    current = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            current = m.group(1).strip()
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return sections


def section_lines(sections, names):
    for name in names:
        if name in sections:
            return sections[name]
    return []


def bullets(lines):
    out = []
    for line in lines:
        m = re.match(r"^\s*[-*]\s+(.*\S)\s*$", line)
        if m:
            out.append(m.group(1).strip())
    return out


def numbered(lines):
    out = []
    for line in lines:
        m = re.match(r"^\s*\d+\.\s+(.*\S)\s*$", line)
        if m:
            out.append(m.group(1).strip())
    return out


def paragraphs(lines):
    out = []
    for line in lines:
        s = line.strip()
        if not s or s.startswith(("- ", "* ", "```", "|", ">")):
            continue
        if re.match(r"^\d+\.\s+", s):
            continue
        out.append(s)
    return " ".join(out).strip()


def code_block(lines):
    m = re.search(r"```(?:text)?\s*\n(.*?)```", "\n".join(lines), re.S)
    return m.group(1).strip() if m else ""


def parse_guide(guide_path):
    text = open(guide_path, encoding="utf-8").read()
    sections = parse_sections(text)
    get_started = section_lines(
        sections, ["How to get started / install", "How to get started"]
    )
    free_lines = section_lines(sections, ["Free plan & limits"])
    return {
        "pros": bullets(section_lines(sections, ["Advantages"])),
        "cons": bullets(section_lines(sections, ["Limitations / things to watch"])),
        "steps": numbered(get_started),
        "prompt": code_block(section_lines(sections, ["Example prompt"])),
        "tips": bullets(section_lines(sections, ["Tips for beginners"])),
        "why": paragraphs(
            section_lines(
                sections,
                ["Why it is high priority", "Why this tool is included"],
            )
        ),
        "free_bullets": bullets(free_lines),
    }


# ---------------------------------------------------------------------------
# Issue-form / schema sync helpers
# ---------------------------------------------------------------------------
def read_text(rel_path):
    with open(os.path.join(ROOT, rel_path), encoding="utf-8") as f:
        return f.read()


def yaml_field_ids(text):
    return re.findall(r"^\s+id:\s*([A-Za-z0-9_]+)\s*$", text, re.M)


def yaml_field_options(text, field_id):
    """Return the dropdown options for a field id in a simple issue-form YAML."""
    pattern = re.compile(
        r"^\s*- type:\s*\w+\s*\n\s+id:\s*"
        + re.escape(field_id)
        + r"\s*\n(.*?)(?=^\s*- type:\s|\Z)",
        re.M | re.S,
    )
    m = pattern.search(text)
    if not m:
        return None
    lines = m.group(1).splitlines()
    options = []
    in_options = False
    options_indent = None
    for line in lines:
        if re.match(r"^\s*options:\s*$", line):
            in_options = True
            options_indent = len(line) - len(line.lstrip())
            continue
        if not in_options:
            continue
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent <= options_indent:
            break
        if re.match(r"^\s*-\s+", line):
            options.append(re.sub(r"^\s*-\s+", "", line).strip())
    return options


def load_form_config(full):
    """Read the issue forms and prove the site's prefill fields match them."""
    schema = json.loads(read_text("data/schema.json"))
    status_enum = schema["properties"]["free_status"]["enum"]
    categories = [c["title"] for c in full["categories"]]
    category_options = [FORM_NOT_SURE_CATEGORY] + categories
    track_options = [value for _, value in FORM_TRACKS]

    add_path = ".github/ISSUE_TEMPLATE/add-tool.yml"
    update_path = ".github/ISSUE_TEMPLATE/update-tool.yml"
    config_path = ".github/ISSUE_TEMPLATE/config.yml"
    for rel_path in (add_path, update_path, config_path):
        if not os.path.exists(os.path.join(ROOT, rel_path)):
            raise SystemExit(f"Missing required issue-form file: {rel_path}")

    add_text = read_text(add_path)
    update_text = read_text(update_path)
    config_text = read_text(config_path)

    required_add = [
        "track",
        "name",
        "url",
        "pricing",
        "free_status",
        "category",
        "description",
        "best_for",
        "limits",
        "disclosure",
        "checks",
    ]
    add_ids = yaml_field_ids(add_text)
    missing = [field_id for field_id in required_add if field_id not in add_ids]
    if missing:
        raise SystemExit(f"{add_path}: missing field id(s): {', '.join(missing)}")

    if yaml_field_options(add_text, "track") != track_options:
        raise SystemExit(
            f"{add_path}: 'track' options are out of sync with FORM_TRACKS in scripts/build_site.py"
        )
    if yaml_field_options(add_text, "free_status") != status_enum:
        raise SystemExit(
            f"{add_path}: 'free_status' options must match data/schema.json enum exactly"
        )
    if yaml_field_options(add_text, "category") != category_options:
        raise SystemExit(
            f"{add_path}: 'category' options are out of sync with data/tools.json categories"
        )

    update_ids = yaml_field_ids(update_text)
    required_update = ["tool", "site", "update", "source"]
    missing_update = [
        field_id for field_id in required_update if field_id not in update_ids
    ]
    if missing_update:
        raise SystemExit(
            f"{update_path}: missing field id(s): {', '.join(missing_update)}"
        )

    if "/blob/main/" in config_text:
        raise SystemExit(
            f"{config_path}: links still point at blob/main (default branch is master)"
        )
    if SITE_URL not in config_text:
        raise SystemExit(f"{config_path}: missing website contact link {SITE_URL}")

    return {
        "tracks": [{"key": key, "value": value} for key, value in FORM_TRACKS],
        "statuses": status_enum,
        "categories": category_options,
        "notSureCategory": FORM_NOT_SURE_CATEGORY,
        "addTemplate": "add-tool.yml",
        "updateTemplate": "update-tool.yml",
        "addFields": required_add,
        "updateFields": required_update,
    }


# ---------------------------------------------------------------------------
# Data assembly
# ---------------------------------------------------------------------------
def load_json(rel_path):
    with open(os.path.join(ROOT, rel_path), encoding="utf-8") as f:
        return json.load(f)


def clean_title(title):
    return re.sub(r"^\d+\.\s*", "", title).strip()


def build_data():
    full = load_json("data/tools.json")
    priority = load_json("data/priority_tools.json")
    extra = load_json("data/ai_tools_extra.json")
    form = load_form_config(full)

    tracks = [
        {
            "key": "full",
            "label": TRACK_META["full"]["label"],
            "short": TRACK_META["full"]["short"],
            "description": (
                "The original, broad directory: prompt-to-app builders, AI editors, "
                "chat assistants, design tools, no-code apps, automation, agents, "
                "games, local models and free learning resources."
            ),
            "count": len(full["tools"]),
            "collections": "categories",
            "dataFile": TRACK_META["full"]["file"],
            "guideDir": TRACK_META["full"]["guideDir"],
        },
        {
            "key": "priority",
            "label": TRACK_META["priority"]["label"],
            "short": TRACK_META["priority"]["short"],
            "description": priority["description"],
            "note": priority["note"],
            "count": len(priority["tools"]),
            "collections": "stages",
            "dataFile": TRACK_META["priority"]["file"],
            "guideDir": TRACK_META["priority"]["guideDir"],
        },
        {
            "key": "extra",
            "label": TRACK_META["extra"]["label"],
            "short": TRACK_META["extra"]["short"],
            "description": extra["description"],
            "note": extra["note"],
            "count": len(extra["tools"]),
            "collections": "groups",
            "dataFile": TRACK_META["extra"]["file"],
            "guideDir": TRACK_META["extra"]["guideDir"],
        },
    ]

    collections = []
    collection_lookup = {}

    def add_collection(track, key, title, description, kind, label):
        namespaced = f"{track}:{key}"
        item = {
            "key": namespaced,
            "track": track,
            "trackLabel": TRACK_META[track]["label"],
            "sourceKey": key,
            "title": title,
            "description": description,
            "kind": kind,
            "label": label,
            "count": 0,
        }
        collections.append(item)
        collection_lookup[namespaced] = item
        return item

    for cat in full["categories"]:
        add_collection(
            "full", cat["key"], cat["title"], cat["description"], "category", "Category"
        )
    for g in priority["groups"]:
        add_collection(
            "priority",
            g["key"],
            clean_title(g["title"]),
            g["description"],
            "stage",
            "Stage",
        )
    for g in extra["groups"]:
        add_collection(
            "extra",
            g["key"],
            clean_title(g["title"]),
            g["description"],
            "group",
            "Group",
        )

    tools = []
    by_slug = {}

    def add_track(track_key, data, why_field):
        meta = TRACK_META[track_key]
        for order, t in enumerate(data["tools"], 1):
            slug = t["slug"]
            if track_key == "full":
                coll_key = f"full:{t['category']}"
            else:
                coll_key = f"{track_key}:{t['group']}"
            coll = collection_lookup[coll_key]
            guide_rel = f"{meta['guideDir']}/{slug}.md"
            guide_path = os.path.join(ROOT, guide_rel)
            if not os.path.exists(guide_path):
                raise SystemExit(
                    f"Missing guide: {guide_rel} — run the build scripts first"
                )
            parsed = parse_guide(guide_path)
            if not parsed["steps"]:
                raise SystemExit(f"{guide_rel}: no numbered steps parsed")
            if not parsed["prompt"]:
                raise SystemExit(f"{guide_rel}: no example prompt parsed")
            if not parsed["tips"]:
                raise SystemExit(f"{guide_rel}: no beginner tips parsed")
            if t["free_status"] not in STATUS_META:
                raise SystemExit(
                    f"{slug}: unknown free_status '{t['free_status']}' — add a plain-English "
                    "gloss to STATUS_META in scripts/build_site.py"
                )
            record = {
                "id": slug,
                "slug": slug,
                "name": t["name"],
                "track": track_key,
                "trackLabel": meta["label"],
                "collection": coll_key,
                "collectionTitle": coll["title"],
                "collectionDescription": coll["description"],
                "collectionKind": coll["kind"],
                "collectionLabel": coll["label"],
                "rank": t.get("rank")
                or (order if track_key in ("priority", "extra") else None),
                "description": t["description"],
                "url": t["url"],
                "pricing": t["pricing"],
                "free_status": t["free_status"],
                "limits": t["limits"],
                "best_for": t["best_for"],
                "why": t.get(why_field, "") if why_field else "",
                "pros": parsed["pros"],
                "cons": parsed["cons"],
                "steps": parsed["steps"],
                "prompt": parsed["prompt"],
                "tips": parsed["tips"],
                "disclosure": t.get("affiliation", ""),
                "guideUrl": GUIDE_BASE + guide_rel,
                "guidePath": guide_rel,
                "related": [],
            }
            tools.append(record)
            by_slug[slug] = record
            coll["count"] += 1

    add_track("full", full, None)
    add_track("priority", priority, "why_priority")
    add_track("extra", extra, "why_added")

    # Related tools: next tools in the same category/stage/group, wrapping around.
    by_collection = {}
    for t in tools:
        by_collection.setdefault(t["collection"], []).append(t["slug"])
    for t in tools:
        group = by_collection[t["collection"]]
        siblings = [slug for slug in group if slug != t["slug"]]
        if not siblings:
            continue
        pos = group.index(t["slug"])
        rotated = siblings[pos:] + siblings[:pos] if pos < len(siblings) else siblings
        t["related"] = rotated[:4]

    # Recommended order for "All": Priority 30 first (hand-picked), then the
    # full directory in its original order, then the extra track.
    order = {"priority": 0, "full": 1, "extra": 2}
    ranked = sorted(
        tools,
        key=lambda t: (
            order[t["track"]],
            (t["rank"] if t["track"] in ("priority", "extra") else tools.index(t)),
        ),
    )
    for i, t in enumerate(ranked):
        t["recommendedRank"] = i

    for slug in FEATURED_SLUGS:
        if slug not in by_slug:
            raise SystemExit(f"Featured slug not found in data: {slug}")

    total = len(tools)
    assert total == sum(x["count"] for x in tracks), "track counts do not add up"
    assert total == sum(x["count"] for x in collections), (
        "collection counts do not add up"
    )
    for tr in tracks:
        assert tr["count"] == sum(1 for t in tools if t["track"] == tr["key"])
    assert len({t["slug"] for t in tools}) == total, "duplicate slugs in site data"

    used_statuses = {t["free_status"] for t in tools}
    status_order = [status for status in STATUS_META if status in used_statuses]
    statuses_in_data = {t["free_status"] for t in tools}
    assert set(status_order) == statuses_in_data

    return {
        "siteUrl": SITE_URL,
        "repo": REPO,
        "branch": PUBLIC_BRANCH,
        "totals": {
            "all": total,
            "full": tracks[0]["count"],
            "priority": tracks[1]["count"],
            "extra": tracks[2]["count"],
            "categories": len(full["categories"]),
            "collections": len(collections),
            "tracks": len(tracks),
        },
        "tracks": tracks,
        "collections": collections,
        "featured": FEATURED_SLUGS,
        "statuses": STATUS_META,
        "statusOrder": status_order,
        "form": form,
        "tools": tools,
    }


# ---------------------------------------------------------------------------
# Output generation
# ---------------------------------------------------------------------------
def version_of(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]


def render_site_data_json(data):
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Keep the script-safe line separators escaped.
    text = text.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    text = text.replace("</script", "<\\/script")
    return (
        "/* Generated by scripts/build_site.py from data/*.json and the docs guides — do not edit directly. */\n"
        "window.VIBE_SITE_DATA = " + text + ";\n"
    )


def render_index(data, css_version, data_version, js_version):
    total = data["totals"]["all"]
    full = data["totals"]["full"]
    priority = data["totals"]["priority"]
    extra = data["totals"]["extra"]
    categories = data["totals"]["categories"]
    page = INDEX_TEMPLATE
    replacements = {
        "@@TOTAL@@": str(total),
        "@@FULL@@": str(full),
        "@@PRIORITY@@": str(priority),
        "@@EXTRA@@": str(extra),
        "@@CATEGORIES@@": str(categories),
        "@@SITE_URL@@": SITE_URL,
        "@@REPO@@": REPO,
        "@@CSS_VERSION@@": css_version,
        "@@DATA_VERSION@@": data_version,
        "@@JS_VERSION@@": js_version,
    }
    for key, value in replacements.items():
        page = page.replace(key, value)
    if "@@" in page:
        leftover = re.findall(r"@@[A-Z_]+@@", page)
        raise SystemExit(f"Unreplaced placeholders in index template: {leftover}")
    return page


INDEX_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Free Vibe Coding AI Tools — Plain-English Guides to @@TOTAL@@ AI Tools</title>
  <meta name="description" content="Plain-English guides to @@TOTAL@@ free and open AI tools for vibe coding: what each tool does, honest free limits, beginner steps, example prompts, and a pre-filled GitHub form to suggest a new tool.">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#f5f7f9" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0c131a" media="(prefers-color-scheme: dark)">
  <link rel="canonical" href="@@SITE_URL@@">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Vibe Tools">
  <meta property="og:title" content="Free Vibe Coding AI Tools — Plain-English Guides to @@TOTAL@@ AI Tools">
  <meta property="og:description" content="Find the right AI tool to build your idea — even if you don't code. @@TOTAL@@ plain-English guides with honest free limits, steps and example prompts.">
  <meta property="og:url" content="@@SITE_URL@@">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="Free Vibe Coding AI Tools — @@TOTAL@@ Plain-English Guides">
  <meta name="twitter:description" content="What each AI tool does, whether it's really free, and how to start. Search, filter and contribute via a pre-filled GitHub form.">
  <script>
    (function () {
      var theme = null;
      try { theme = localStorage.getItem('vibe-theme'); } catch (e) {}
      if (theme !== 'light' && theme !== 'dark') {
        theme = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
      }
      document.documentElement.setAttribute('data-theme', theme);
    })();
  </script>
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/site.css?v=@@CSS_VERSION@@">
  <script defer src="site-data.js?v=@@DATA_VERSION@@"></script>
  <script defer src="assets/site.js?v=@@JS_VERSION@@"></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="#/" aria-label="Vibe Tools — home">
        <span class="brand__mark" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.3L19 10l-5.1 1.7L12 17l-1.9-5.3L5 10l5.1-1.7L12 3z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16z"/></svg>
        </span>
        <span class="brand__text">
          <span class="brand__name">Vibe Tools</span>
          <span class="brand__tag">Free AI directory</span>
        </span>
      </a>
      <nav class="site-nav" aria-label="Primary">
        <a href="#/tools" data-nav="tools">
          <span class="nav-label nav-label--full">Browse tools</span>
          <span class="nav-label nav-label--short" aria-hidden="true">Browse</span>
        </a>
        <a href="#/about" data-nav="about">
          <span class="nav-label nav-label--full">How it works</span>
          <span class="nav-label nav-label--short" aria-hidden="true">How</span>
        </a>
        <a href="#/contribute" data-nav="contribute" class="nav-cta">
          <span class="nav-label nav-label--full">Suggest a tool</span>
          <span class="nav-label nav-label--short" aria-hidden="true">Suggest</span>
        </a>
        <button type="button" class="icon-button" id="theme-toggle" aria-label="Switch color theme" title="Switch color theme">
          <svg class="icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
        </button>
      </nav>
    </div>
  </header>

  <main id="main" tabindex="-1">
    <div class="container boot-message">
      <p>Loading the directory…</p>
      <noscript>
        <div class="callout callout--warn">
          <strong>JavaScript is needed to search and browse this website.</strong>
          You can still read every guide on GitHub:
          <a href="@@REPO@@#all-tools">browse all @@TOTAL@@ tools in the README</a>.
        </div>
      </noscript>
    </div>
  </main>

  <div id="route-announcer" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div class="footer-brand">
        <a class="brand brand--footer" href="#/" aria-label="Vibe Tools — home">
          <span class="brand__mark" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.3L19 10l-5.1 1.7L12 17l-1.9-5.3L5 10l5.1-1.7L12 3z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16z"/></svg>
          </span>
          <span class="brand__text"><span class="brand__name">Vibe Tools</span></span>
        </a>
        <p>Plain-English guides to @@TOTAL@@ free and open AI tools for building with AI. Search by goal, read the honest limits, and start with a ready-made prompt.</p>
        <p class="footer-counts">@@FULL@@ full directory · @@PRIORITY@@ priority picks · @@EXTRA@@ extra tools · @@CATEGORIES@@ categories</p>
      </div>
      <nav class="footer-col" aria-label="Explore">
        <h2>Explore</h2>
        <ul>
          <li><a href="#/tools">All @@TOTAL@@ tools</a></li>
          <li><a href="#/tools?track=full">Full directory</a></li>
          <li><a href="#/tools?track=priority">Priority 30</a></li>
          <li><a href="#/tools?track=extra">AI tools extra</a></li>
          <li><a href="#/contribute">Suggest a tool</a></li>
          <li><a href="#/about">How it works</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Learn and contribute">
        <h2>Learn &amp; contribute</h2>
        <ul>
          <li><a href="@@REPO@@/blob/master/docs/beginner-walkthrough.md" target="_blank" rel="noopener noreferrer">Beginner walkthrough<span class="sr-only"> (opens in new tab)</span></a></li>
          <li><a href="@@REPO@@/blob/master/docs/FAQ.md" target="_blank" rel="noopener noreferrer">FAQ<span class="sr-only"> (opens in new tab)</span></a></li>
          <li><a href="@@REPO@@/blob/master/CONTRIBUTING.md" target="_blank" rel="noopener noreferrer">Contributing guide<span class="sr-only"> (opens in new tab)</span></a></li>
          <li><a href="@@REPO@@/issues" target="_blank" rel="noopener noreferrer">Issues on GitHub<span class="sr-only"> (opens in new tab)</span></a></li>
          <li><a href="@@REPO@@" target="_blank" rel="noopener noreferrer">Source repository<span class="sr-only"> (opens in new tab)</span></a></li>
        </ul>
      </nav>
    </div>
    <div class="container footer-bottom">
      <p><strong>Honest note:</strong> free plans, credits and limits change often. Every guide links to the official pricing page — always check there before relying on a free tier. This community-maintained directory is not affiliated with the tools listed.</p>
      <p class="footer-meta">Community-maintained · Open source under the MIT License · <a href="@@REPO@@/blob/master/LICENSE" target="_blank" rel="noopener noreferrer">License<span class="sr-only"> (opens in new tab)</span></a></p>
    </div>
  </footer>
</body>
</html>
"""


def generate_outputs():
    data = build_data()
    data_js = render_site_data_json(data)
    css_text = read_text("docs/assets/site.css")
    js_text = read_text("docs/assets/site.js")
    index_html = render_index(
        data,
        css_version=version_of(css_text),
        data_version=version_of(data_js),
        js_version=version_of(js_text),
    )
    return {
        "docs/site-data.js": data_js,
        "docs/index.html": index_html,
    }, data


def check_required_site_files():
    # docs/index.html and docs/site-data.js are created by this script; these
    # hand-authored source files must exist before building.
    required = [
        "docs/assets/site.css",
        "docs/assets/site.js",
        "docs/assets/favicon.svg",
        "docs/.nojekyll",
    ]
    missing = [
        path for path in required if not os.path.exists(os.path.join(ROOT, path))
    ]
    if missing:
        raise SystemExit("Missing required website file(s): " + ", ".join(missing))


def main(argv):
    check = "--check" in argv
    check_required_site_files()
    outputs, data = generate_outputs()
    changed = []
    for rel_path, content in outputs.items():
        full_path = os.path.join(ROOT, rel_path)
        current = None
        if os.path.exists(full_path):
            current = open(full_path, encoding="utf-8").read()
        if current != content:
            changed.append(rel_path)
            if not check:
                os.makedirs(os.path.dirname(full_path), exist_ok=True)
                with open(full_path, "w", encoding="utf-8") as f:
                    f.write(content)

    totals = data["totals"]
    summary = (
        f"{totals['all']} tools ({totals['full']} + {totals['priority']} + {totals['extra']}), "
        f"{totals['collections']} collections"
    )
    if check:
        if changed:
            print("SITE OUT OF SYNC: " + ", ".join(changed))
            print("Run: python3 scripts/build_site.py")
            return 1
        print(f"SITE OK: {summary}, docs/index.html + docs/site-data.js in sync")
        return 0

    if changed:
        print("Wrote: " + ", ".join(changed))
    else:
        print("Site already up to date (no changes).")
    print(f"Site data: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
