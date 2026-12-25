# PR #3 & Seele AI — Evidence-Based Repository Audit

**Repository:** `https://github.com/chavansrikar/vibe-coding-tools`
**PR:** #3 — "Add Seele AI to Game, 3D & creative builders" by `AleksChen`
**Branch investigated:** `audit/pr-3-seele-ai` (based on merge commit `97b283b`)
**Investigation date:** 2026-12-25
**Evidence standard:** Distinguishes verified facts, vendor claims, contributor claims, and unverified assumptions. No secrets or tokens are included.

---

## 1. Executive summary

- **What happened:** `AleksChen` contributed a single new tool entry for Seele AI (PR #3, commit `e3b308e`), explicitly disclosing "I work on Seele AI" in the PR body. The PR was merged into `master` via merge commit `97b283b` by `chavansrikar`.
- **CI failure root cause (proven):** Not caused by the contributor's Seele AI content. `scripts/validate.py:8` hardcoded `ROOT = "/home/srikar/vibe-coding-tools"`. On the GitHub Actions runner the checkout lives at `/home/runner/work/vibe-coding-tools/vibe-coding-tools`, so all three data files were reported missing and the process exited 1. The contributor explicitly worked around this locally ("I used a local working directory for the scripts' hardcoded root during validation"), which explains why their local run passed for 211 tools.
- **Contribution verdict:** Acceptable with documentation improvements. The generator change was a clean single `tool(...)` declaration (no special-case hack), the entry was relevant, and the PR disclosure was honest. The original guide was thin and used generic category templates; it has been corrected against official Seele sources.
- **Name visibility question:** `AleksChen` **is** recorded in Git history (`e3b308e`) and in GitHub's Contributors API (1 contribution). Their name does not appear in the merge commit header (authored by the maintainer), nor anywhere in the repository's documentation, because the project has no contributor-credits file or per-guide attribution. A contributor-disclosure field has now been added to the Seele AI guide.
- **Fixes implemented:** portable root in all four scripts, strengthened validator, dynamic tool counts, accurate Seele AI guide + disclosure, Node-24-compatible Actions versions, and `master` push trigger.

## 2. Timeline of events (UTC unless noted)

| Time | Event | Evidence |
|---|---|---|
| 2026-12-13 | Three-track infrastructure (210 tools) established on `master` | `d9a3fed`, `33b257a` |
| 2026-12-21 09:35:28Z | CI run `50771381827` created for `e3b308e`; attempt 1 = `action_required` (first-time contributor workflow approval) | GitHub Actions run API |
| 2026-12-21 17:35:20 +0800 | `e3b308e` authored by `AleksChen` on `docs/add-seele-ai` (09:35:20Z) | `git show --format=fuller e3b308e` |
| 2026-12-25 04:37:39Z–04:37:49Z | Attempt 2 of run `50771381827` executed `python3 scripts/validate.py` and failed in <1 s with exit code 1 | `gh run view 50771381827 --log-failed` |
| 2026-12-25 04:38:15Z | PR #3 merged into `master` as `97b283b` (merge commit authored by `chavan srikar`, committed by `GitHub`) | `git show --format=fuller 97b283b` |
| 2026-12-25 | Independent audit on branch `audit/pr-3-seele-ai`; official Seele pages reviewed | This report |

## 3. PR and commit reconstruction

- **PR source branch:** `docs/add-seele-ai`; head SHA `e3b308eabfb903ecc596b1f683885ecee3fca15a`.
- **Merge commit:** `97b283b69aa8a98ff7af52d46dccb2ba76dd4d4c`; `Merge: 33b257a e3b308e` (true merge commit, not squashed).
- **Merge commit message:** `Merge pull request #3 from AleksChen/docs/add-seele-ai / Add Seele AI to Game, 3D & creative builders.... Thank you Seele AI`.
- **PR body (verbatim key lines):** "I work on Seele AI. I added a guide for building and playtesting a web game, including how starter credits and web publishing work. Closes #2"; "The generator writes `data/tools.json` from its tool declarations, so I added the entry there as well to preserve it on rebuild. I used a local working directory for the scripts' hardcoded root during validation and kept the upstream paths in the patch"; "`python3 scripts/validate.py` passed for 211 tools across three tracks."
- **Changed files (5):** `README.md` (+2/−1), `data/tools.json` (+11), `docs/categories/games.md` (+2/−1), `docs/tools/seele-ai.md` (+63), `scripts/build_repo.py` (+1). Total 79 insertions, 2 deletions.

## 4. Five-file change analysis

| File | What changed | Necessary? | Conventions / consistency | Future build impact |
|---|---|---|---|---|
| `scripts/build_repo.py:504` | Added one `tool("Seele AI", "games", ..., pricing="https://www.seeles.ai/upgrade")` declaration at end of games section | **Yes** — generator is authoritative for `data/tools.json` | Follows existing signature/style; no special case, no conditional, no hardcoded output file | Generator reproduces `data/tools.json` including Seele AI (verified idempotent) |
| `data/tools.json:1665-1674` | Added Seele AI object with slug `seele-ai`, category `games`, `url`, `pricing`, `free_status: "Free credits"`, qualitative limits | **Yes** — generated artifact kept in sync | All required fields present; slug kebab-case; HTTPS links; unique across all 3 tracks | No duplicate slug/name; total 211 |
| `README.md:60,206` | Games category count 9→10; added Seele AI row to master table | **Yes** — generated artifact | Matches generator output | None |
| `docs/categories/games.md:5,18` | Category count 9→10; added Seele AI row | **Yes** — generated artifact | Matches generator output | None |
| `docs/tools/seele-ai.md` (new, 63 lines) | Individual guide from `games` category template + contributor-supplied description/limits | **Yes** — repo requires one guide per tool | Used existing template consistently; **but** inherited generic games prose ("Usually simple prototypes", "Free credits are usually available to start") and generic 5-step install that did not reflect Seele's actual plan gates, engine exports, terms, or affiliation | No technical breakage; documentation accuracy improved in this audit |

**Generator correctness:** verified `python3 scripts/build_repo.py` is idempotent and does not overwrite or remove the Seele AI entry (`data/tools.json` and `docs/tools/seele-ai.md` hashes unchanged across a second run; validator generator-sync check passes).

## 5. Contributor-affiliation assessment

**Disclosure:** `AleksChen` stated "I work on Seele AI" in the PR description and ticked the checklist item for no credentials/PII. This is a transparent, upfront disclosure — not deceptive. No evidence of misconduct.

**Relevance:** Seele AI is a prompt-based AI game maker, directly relevant to the "Game, 3D & creative builders" category.

**Balance of original guide:** Partially balanced but too generic. It included "Further edits and project downloads may require a subscription" and "Commercial use may require a paid plan" (correct direction, but understated — see §7), and omitted that project downloads require a paid plan, commercial use requires Pro+, the API is billed separately, and the platform takes a model-training licence. It did not disclose the affiliation inside the guide.

**Policy recommendation:** Require an optional `affiliation` field when a submitter works for the listed product, render it as a "Contributor disclosure" row in the guide, and keep the PR disclosure. Apply uniformly to all product-affiliated submissions.

### Why AleksChen's name did not appear after the merge

Investigated with `git show --format=fuller`, `git shortlog -sne`, `gh api repos/chavansrikar/vibe-coding-tools/contributors`, and `gh api .../issues/3/timeline`:

1. **It *is* recorded in Git and GitHub:** `e3b308e` has `Author: AleksChen <65015793+AleksChen@users.noreply.github.com>`; `git shortlog` shows 1 commit; the Contributors API returns `{"login":"AleksChen","contributions":1,"type":"User"}`.
2. **The visible merge commit is authored by the maintainer:** `97b283b` has `Author: chavan srikar <chavansrikar@gmail.com>` and `Commit: GitHub <noreply@github.com>`. In the default commit list/history view, the top entry shows the maintainer, not the contributor; you must open the merge to see `e3b308e`.
3. **No documentation credits the contributor:** there is no `CONTRIBUTORS.md`, no "Contributors" section in README, and `docs/SEO.md:70` explicitly lists automated contributor recognition as *optional* (not implemented). The PR timeline records only `committed`, `merged` (actor `chavansrikar`), `closed`.
4. **Possible UI lag:** GitHub's Contributors sidebar/insights can be cached; the API is authoritative and confirms attribution.

**Fix applied:** the Seele AI guide now carries `| **Contributor disclosure** | Submitted by AleksChen, who disclosed in PR #3 that they work on Seele AI. |` rendered from an optional `affiliation` field in `data/tools.json` and `scripts/build_repo.py`. A `CONTRIBUTORS.md` generated from Git history remains a maintainer-level enhancement (§15).

## 6. Seele AI product research (official sources, checked 2026-12-25)

**Official site:** `https://www.seeles.ai/` (operator: SEELE Technology Limited; states it is independent of `seele.ai`, `seeleai.cn`, Summer Engine). **Pricing:** `https://www.seeles.ai/upgrade`. **Terms:** `https://www.seeles.ai/terms-of-service` (updated 2026-11-26). **API:** `https://www.seeles.ai/features/api`, `https://www.seeles.ai/docs/api`, MCP `https://openapi.seeles.ai/mcp`. **Help center:** `https://help.seeles.ai` (agent-search index at `https://help.seeles.ai/.well-known/search`). **Solutions:** `https://www.seeles.ai/solutions/indie`. **Download:** `https://www.seeles.ai/download`.

- **Product:** Proprietary AI game maker ("SeeleAgent") for indie developers and small studios. Not open source; the `eva01` 3D model is described as "Open-source soon".
- **Capabilities (vendor claims on official site):** text or image/sketch → playable 2D/3D browser game with code, 3D assets, animation and audio; browser playtesting/play-by-link; conversational editing with hot-reload and Git-style version rollback; 3D asset generation with auto-rigging and PBR textures; multiplayer/netcode, payments (Stripe/PayPal/Alipay), ads, leaderboards; one-click publishing to Seele Game, Steam, Google Play, App Store (plan-dependent).
- **Export engines (official claims):** Unity (C#, `.unitypackage`, Unity 2022 LTS+ / Unity 6), Unreal 5 (C++, `.uproject`, Blueprints), Godot, Three.js; asset formats FBX, GLB/GLTF, OBJ, PNG, WAV. **Important plan caveat:** the pricing table lists "Three.js / Unity / Godot generation" as Included on Free, "Unreal game generation" only from Standard, and "Project downloads" only from Standard+; `solutions/indie` FAQ states "affordable Pro plans add faster models and Unity export", which conflicts with the pricing table. Treat exact export availability per plan as vendor-dependent and verify in-workspace before relying on it.
- **Free plan:** `$0`, **360 Koins on sign-in**, no credit card; `Seele03-Flash` included on every plan; "Basic" playable games from text or images, limited live preview, limited 3D generation/auto-rigging, 5 GB storage, 7-day canvas history, web publishing and community Remix, Creator Program. No project downloads, no Pro/Ultra models, no parallel tasks, no asset downloads.
- **Paid plans (vendor pricing on `/upgrade`):** Standard $20/mo ($200/yr) — full game generation, Seele03-Pro, project downloads, unlimited asset downloads, Unreal generation, Android builds; Pro $100/mo ($936/yr) — Seele03-Ultra, commercial licence, iOS builds, subscriptions/ads, 100 CCU; Ultra $200/mo ($2,000/yr) — all-channel commercial use, asset resale, 1,000 CCU, private cloud. Enterprise custom.
- **Ownership / IP / legal (Terms §§4.2, 8, 11.3):** users retain ownership of input and AI output; **commercial use requires an active Pro or higher subscription** (content published while Pro is active may continue to be monetised after cancellation); no IP protectability guarantee; user grants Seele a broad licence including marketing and **model training** (opt-out by emailing `support@seeles.ai`, non-retroactive); age 13+ (parental consent under 18); **not available in mainland China**; one signed-in device at a time; no watermark on exported games; binding Hong Kong arbitration; liability capped at greater of 3 months' payments or HKD 500.
- **Developer integrations:** async REST job API (`POST /v2/api/jobs`, `GET /v2/api/jobs/{id}`) and hosted MCP for Claude Code/Codex/OpenClaw; **API billed separately on every plan**; `Seele03-flash` default, `Seele03-pro` requires subscription; generation 2–30 min.

*All capability and pricing statements above are vendor claims from official pages; no independent hands-on benchmark was performed in this audit.*

## 7. Claim-verification table

| Claim | Source URL | Evidence | Status | Checked |
|---|---|---|---|---|
| AI game maker from prompt; playable in browser | `https://www.seeles.ai/` | "Build and Ship Games with AI", "Playable on generation", "Play by link" | Verified vendor claim | 2026-12-25 |
| Target users: indie developers & small studios | `https://www.seeles.ai/` (FAQ, JSON-LD) | "Seele is an AI game maker for indie developers and small studios" | Verified vendor claim | 2026-12-25 |
| Image-to-game | `https://www.seeles.ai/` | "Images and sketches become games"; `/upgrade` "Playable games from text or images" (Basic on Free) | Verified vendor claim | 2026-12-25 |
| Browser playtesting | `https://www.seeles.ai/features/api`, `/` | "Playtest right in the browser", cloud sandbox, shareable link | Verified vendor claim | 2026-12-25 |
| Conversational editing | `https://www.seeles.ai/` | "Edit your game by chatting", "Updated 3 files · hot-reloaded", version rollback | Verified vendor claim | 2026-12-25 |
| 3D asset generation | `https://www.seeles.ai/`, `/solutions/indie` | `eva01`, auto-rigging, PBR, FBX/GLTF/OBJ | Verified vendor claim | 2026-12-25 |
| Unity, Unreal, Godot, Three.js support | `/`, `/features/api`, `/upgrade`, `/solutions/indie` | Named on homepage and API page; pricing table restricts Unreal generation & project downloads to Standard+; indie FAQ says Pro adds Unity export | Verified as advertised, **plan availability inconsistent across pages** | 2026-12-25 |
| API & developer integrations | `/features/api`, `/docs/api`, `/upgrade` | REST + MCP, `Seele API / OpenAPI: Billed separately` | Verified vendor claim; **no free API tier stated** | 2026-12-25 |
| Free credits & restrictions | `/upgrade` | Free $0, 360 Koins, Seele03-Flash, Basic generation, 5 GB, 7-day history, no downloads/parallel tasks | Verified vendor claim | 2026-12-25 |
| Subscription required for downloads | `/upgrade`, `/solutions/indie` | "Project downloads —Not included— / Included [Standard+]"; "affordable Pro plans add ... Unity export" | Verified vendor claim; contributor's "may require" was too soft | 2026-12-25 |
| Ownership & commercial use | `/terms-of-service` §§4.2, 8.2; `/upgrade` FAQ | "You own the output"; "active paid subscription at the Pro tier or above" for commercial use; §8.3 model-training licence with email opt-out | Verified legal terms | 2026-12-25 |
| No watermark | `/upgrade` Billing FAQ | "Seele doesn't add a watermark to exported games on any plan" | Verified vendor claim | 2026-12-25 |
| Account / geographic restrictions | `/terms-of-service` §§1.1, 3.1, 4.4; `/upgrade` FAQ | 13+, parental consent <18, not available in mainland China, one device at a time | Verified legal terms | 2026-12-25 |
| Open source | `/` ("eva01 Open-source soon"), `/terms-of-service` §14 | Seele platform is proprietary; no source repository published | **False** (proprietary) | 2026-12-25 |
| "3M+ creators", "4.7/5 Trustpilot", partner logos | `/`, `/upgrade` | Marketing statements on official pages | Unverified vendor marketing claims | 2026-12-25 |
| Contributor local validation 211 tools | PR #3 body; local `python3 scripts/validate.py` | 156 + 30 + 25 = 211; local validator passes on author's machine | Verified | 2026-12-25 |

## 8. CI failure investigation

**Workflow:** `.github/workflows/validate.yml` (original): `actions/checkout@v4`, `actions/setup-python@v5` (Python `3.11`), `run: python3 scripts/validate.py` (line 17), on `push: [main]` and `pull_request`.

**Actual CI log** (`gh run view 50771381827 --log-failed`, job `159902834054`, step 4, 2026-12-25T04:37:47Z):

```text
Run python3 scripts/validate.py
shell: /usr/bin/bash -e {0}
env:
  pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64
FAILED with 3 error(s):
 - missing file: data/tools.json
 - missing file: data/priority_tools.json
 - missing file: data/ai_tools_extra.json
##[error]Process completed with exit code 1.
```

**Warning (non-fatal):** Node.js 20 deprecation for `actions/checkout@v4` and `actions/setup-python@v5`, forced onto Node 24 by the runner.

**Exact failing command / line:** `python3 scripts/validate.py`; `scripts/validate.py:8` (original) `ROOT = "/home/srikar/vibe-coding-tools"`, used at line 26 `full = os.path.join(ROOT, path)` and line 27 `if not os.path.exists(full): fail(f"missing file: {path}")` (original numbering), then lines 72–76 `sys.exit(1)`.

**Local reproduction:** On the author's machine `/home/srikar/vibe-coding-tools` exists, so `python3 scripts/validate.py` passes (211 tools). In a copied checkout at `/tmp/opencode/ci-sim/vibe-coding-tools`, executing `validate.py` with `ROOT` replaced in memory by the runner path `/home/runner/work/vibe-coding-tools/vibe-coding-tools` reproduced the exact three `missing file` errors and exit code 1. After the fix, running `python3 scripts/validate.py` from `/tmp/opencode/ci-sim-fixed/vibe-coding-tools` passed with exit 0.

**Other possible causes checked and excluded:** JSON syntax (all 3 files parse), duplicate slugs/names (none), ranks (1..30 and 1..25 verified), generated guides (all present), category membership (all valid), working directory (irrelevant — the hardcoded absolute path overrides CWD), Python version (3.11 locally and in CI).

## 9. Exact root cause / unresolved limitation

**Root cause (proven):** Pre-existing hardcoded absolute `ROOT` in `scripts/validate.py:8` (and identically in all three build scripts), authored before PR #3. PR #3 content did not cause the failure; the contributor even documented their local workaround for that hardcoded root.

**Unresolved limitations:** The original attempt-1 log (`action_required`) is not retrievable via the jobs logs API (404); attempt 2 is the executed validation and is fully evidenced. No independent hands-on Seele AI product test was performed — product capabilities are vendor claims verified against official pages.

## 10. Repository-wide consistency findings

| Item | Before audit | Authoritative value | Finding |
|---|---|---|---|
| Full directory (`data/tools.json`) | 156 | 156 | Correct after PR #3 |
| Priority / extra tracks | 30 / 25 | 30 / 25 | Correct |
| Total across 3 tracks | 211 | **211** | README & repo description said 210; stale by 1 |
| Games category | 10 | 10 | Updated correctly by PR #3 |
| Category counts in `docs/categories/*.md` | 19,18,14,12,27,18,9,12,10,9,8 | same | Correct; validator previously did not check them |
| Duplicate slugs / names | none | none | Clean |
| Duplicate URLs | 2 shared product-family URLs | Lovable/Lovable Spark; GitHub Copilot/Copilot Workspace | Intentional, now warned (non-fatal) not errored |
| `free_status` vs `data/schema.json` enum | 3 pre-existing values outside enum | Softgen "Free trial credits", Hostinger "Paid bundle", Unity Sentis "Free / package" | Pre-existing, unrelated tools left unchanged; warnings only |
| Broken internal markdown links | 0 | 0 | Clean (validator now checks this continuously) |
| Workflow push trigger | `main` only | default branch is `master` | Push validation never ran on `master`; fixed |
| PDF | 13 pages, 155 tools | 155 tools | Intentionally documents original 155; statements clarified |
| GitHub repository description | "210 free AI tools..." | 211 | Stale; **not modified** per audit restriction §13 (maintainer action required) |

## 11. Security assessment

- Diff contains no API keys, tokens, private credentials, or personal data — pattern scan of all 46 changed files returned 0 hits.
- Seele AI URLs (`https://www.seeles.ai/`, `https://www.seeles.ai/upgrade`) use HTTPS; all data file URLs use HTTPS.
- GitGuardian/secret-scanning check on PR #3 succeeded (per task observations; not a file in this repository).
- No shell command in the updated Seele guide installs untrusted software or asks for secrets; install steps direct users to the official signup and explain paid gates.
- One pre-existing `http://localhost:8000` in `docs/priority-tools/playwright-mcp.md` is an intentional local test URL, not an external link.
- **Legal/security consideration for users:** Seele Terms §8.3 grant a model-training licence with email opt-out, and §4.4 prohibits mainland China access — now surfaced in the guide's limitations.

## 12. Implemented changes (branch `audit/pr-3-seele-ai`)

1. **Portable ROOT** in `scripts/validate.py`, `scripts/build_repo.py`, `scripts/build_priority.py`, `scripts/build_extra.py` → derived from `__file__`, fixing CI and fork/checkout portability.
2. **Strengthened `scripts/validate.py`** without weakening existing checks: reports resolved `ROOT` on failure; JSON error handling; validates generated guides for **all three tracks**; category membership and category-count checks; README count checks; generator/declaration sync check; internal markdown link check; non-fatal warnings for duplicate URLs and schema-enum drift.
3. **Accurate Seele AI documentation** in `scripts/build_repo.py` (and regenerated `data/tools.json`, `docs/tools/seele-ai.md`, `README.md`, `docs/categories/games.md`): exact capabilities, plan gates (downloads from Standard+, commercial use from Pro+), API billing, ownership/training licence, geographic/device restrictions; tool-specific pros, cons, install steps and example prompt; optional `affiliation` field rendered as "Contributor disclosure".
4. **Dynamic counts** in `scripts/build_repo.py`, `scripts/build_priority.py`, `scripts/build_extra.py`; updated `README.md`, `llms.txt`, `docs/FAQ.md`, `docs/SEO.md`, `docs/PRIORITY-30.md`, `docs/AI-TOOLS-EXTRA.md` and priority-tool guide footers to 211 total / 156 full directory. Text noting the PDF covers the original 155 preserved.
5. **`data/schema.json`**: added optional `affiliation` property.
6. **`.github/workflows/validate.yml`**: `actions/checkout@v5`, `actions/setup-python@v6` (Node 24 runtime, removing deprecation warning), and `push: [main, master]` so validation also runs on the default branch.

No Seele AI entry was removed, no checks were disabled, no unrelated tool entries were altered, and no files were pushed to `master`.

## 13. Before-and-after test results

| Test | Before fixes (on `97b283b`) | After fixes (on `audit/pr-3-seele-ai`) |
|---|---|---|
| JSON parse (3 tracks + schema) | OK: 156/30/25 | OK: 156/30/25 |
| `python3 scripts/validate.py` (author checkout) | `PASS: 211 tools ...` (3 enum warnings) | `PASS: 211 tools across 3 tracks, no duplicate slugs or names, ranks, guides, counts and links valid` (3 enum warnings) |
| CI-path reproduction (`ROOT` = runner path, original script) | `FAILED with 3 error(s): missing file: ...`, exit 1 | — |
| Validator in independent checkout `/tmp/opencode/ci-sim-fixed/vibe-coding-tools` | Not possible (hardcoded ROOT) | `PASS: 211 tools ...`, exit 0 |
| `python3 scripts/build_repo.py` | Exit 0; Seele retained | Exit 0; Seele retained |
| Generator idempotency (2 runs, SHA-256 of every file) | Not tested before | **No hashes changed**; Seele present in JSON + guide |
| Internal link consistency | 0 broken (standalone check) | 0 broken (inside validator + standalone check) |
| Category count validation | 10/10 correct manually | 11/11 checked automatically in validator |
| Total tool count | 210 in README/description vs 211 actual | 211 in README/llms/FAQ/SEO; validator enforces; repo description still 210 (not changed) |
| `git diff --check` | — | Clean |
| Workflow YAML parse | Valid YAML; Node 20 warning; `push: [main]` | Valid YAML; `checkout@v5`, `setup-python@v6`, `push: [main, master]` |
| Secret-pattern scan of changed files | — | 46 files scanned, 0 hits |

## 14. Remaining risks

1. **Repository description still says 210 tools** — cannot be changed under audit restriction §13; maintainer should update to 211 (and `docs/SEO.md` sample description now expects 211).
2. **Three pre-existing `free_status` values outside `data/schema.json` enum** are warnings, not errors; left untouched per "do not change unrelated tools". Maintainer can either extend the enum or normalise those entries.
3. **Seele plan/export wording conflict** on the vendor's own pages (pricing table vs indie FAQ regarding Unity/export tiers) — mitigated by conservative wording and the pricing-page link; may need future correction.
4. **External link liveness** is not checked by CI (no network dependency by design); broken vendor links can appear over time.
5. **Attempt-1 CI log** (`action_required`) unavailable via API; no impact on root-cause proof.
6. **No hands-on Seele product verification** — capabilities are vendor claims; readers should test free credits themselves.

## 15. Recommendations for future maintainers

- **Contribution policy:** keep explicit affiliation disclosure in PRs; add an optional `affiliation` field for product-affiliated entries (now supported); consider a `CONTRIBUTORS.md` generated from `git shortlog` so contributors are visible in the repository itself.
- **CI:** run `python3 scripts/build_repo.py` in a non-destructive check (`git diff --exit-code`) on PRs to catch generator/data drift; keep validator read-only and network-free; consider `actionlint` for workflow linting.
- **Merge visibility:** when merging third-party PRs, include the contributor's handle in the merge commit message (e.g. `Co-authored-by: AleksChen <...>`) so attribution appears in the top-level history view.
- **Counts:** keep all totals derived from `data/*.json` (now implemented) instead of hand-edited numbers.
- **Review of affiliated submissions:** accept them when transparently disclosed, but verify claims against official pricing/terms and avoid marketing superlatives — as done here.
