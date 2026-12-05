# History

What was built, newest first. Append-only. Only `scribe` edits this file.

**Read this before redesigning anything.** The `Cost` line on each entry is the
point of the file — it is where the sessions that already tried the obvious
approach tell you what happened.

Do not load this file to find out whether something exists. It grows without
bound. `HISTORY-INDEX.md` carries one row per entry; scan that, then grep this
file for the exact heading it names. Every entry added here gets its index row
in the same commit.

<!--
## YYYY-MM-DD — <what landed>
<Two or three sentences: what it does now that it did not before.>
**Cost:** <what was hard, what was tried and abandoned, what not to retry.>
-->

## 2026-12-05 — Ecosystem section linked from landing page and docs nav
The landing header now links to `ecosystem/`, the hero says rig runs standalone and the ecosystem components are optional, and every versioned docs build's nav ends with an Ecosystem entry pointing at `https://aindriub.github.io/rig-site/ecosystem/`. `build_nav` in `site-src/build/nav.py` is the single source, so all versions get it. Task 19.

**Cost:** The first plan left `test_core_pipeline.py` out of Owns, but `build_nav` now appends the entry and `test_core_generated_nav` had to expect it; the user widened Owns on 2026-12-05 (f-ca0a). Open: f-ajcx (NOTE from the reviewer), and the hero sentence's line break falls oddly after "and the" (`hero.html:7-8`).

## 2026-12-05 — What's new in rig 1.1 on the landing page
The landing page has a "What's new in rig 1.1" section after "What it prints". It shows real rig 1.1.0 output for the grouped `rig --help` screen and `rig workflow show --tree` and `--graph`, and links to the Ecosystem section and the changelog. `load_captures` now reads `captures/whats-new/` as well as `captures/`, with one shared duplicate-name check. Task 21.
**Cost:** The captures are static text, not typed out: `landing.js` types every `.term-block` and that class wraps lines, which would break the tree and graph, so the section uses its own `wn-block` class with `white-space: pre` and sideways scroll. The captures sit in a subfolder so the existing three-file capture test stays unchanged. The captures are rig 1.1.0 output and are not refreshed on a rig release.

## 2026-11-30 — Ecosystem section at /ecosystem/
The site now has an unversioned, hand-written `/ecosystem/` section: an overview saying rig works alone and rig-relay, rig-hq and the planned rig-ui are optional, with a pre-rendered Mermaid diagram, and a rig-hq page describing v0.2.0 (install, pointing rig-relay at hq). `site-src/ecosystem/build.py` builds it with strict MkDocs and the site theme, and `root.py` places it at `ecosystem/` beside `changelog/`. Task 18; nothing links to it yet (task 19).
**Cost:** The root min-passing count had to be amended from 5 to 4 (f-bzmy), and the build needed a venv environment fix (f-590r). The pages are hand-written from rig-hq's README and design doc, so nothing rebuilds them on a rig-hq release. Open: f-0ggm (P3) mermaid errors cite the generated file and are off by 2 lines from the `NAV_LINKS` header; the `== 3. landing and changelog` comment in `build.sh` is stale.

## 2026-11-30 — GitHub-compatible heading anchors
Generated mkdocs configs now set the toc `slugify` to `pymdownx.slugs.slugify` (lower case), so heading ids match GitHub's and rig's `#--once-make-a-write-safe-to-repeat` links resolve under mkdocs strict mode. This fixes the Pages workflow, which had failed on every rig-release dispatch since 2026-11-28 (run 46462972197) because the 0.8 build aborted. Task 20, PR #7.
**Cost:** The default Python-Markdown slugify collapses `--` to `-`; do not loosen strict mode to get past it. `yaml.safe_dump` cannot emit the Python tag, so the config is written with a `SafeDumper` subclass and a marker object. Open: f-73rd (`site-src/changelog/build.py` still uses the default slugify), f-td7b (duplicate-heading suffix is `_1` where GitHub uses `-1`), f-aftw (layout nits).

## 2026-11-24 — Release dispatch live
The owner set `RIG_SITE_DISPATCH_TOKEN` on the rig repo, so a rig release now triggers a site rebuild. Rig's `site-dispatch` workflow triggered rig-site pages run 45510354455, which deployed successfully.
**Cost:** None; the only blocker was the owner setting the secret.

## 2026-11-24 — Mermaid diagrams at natural width
Both Mermaid configs now set `useMaxWidth` false for flowchart, sequence and state, so rendered SVGs carry a pixel width and the docs image shows at natural size instead of the 688px column. The live browser check after PRs #2 and #3 had found diagrams still stretched, because Mermaid's default writes width="100%" on the SVG root. Task 11's CSS cap (min(40rem,100%)) could not help: 40rem is 800px at Material's 20px root. Task 17 fixed it; the orchestrator confirms diagram width separately.
The same live check confirmed task 11 and 16 behaviour: the header site-name topic and version selector are hidden when scrolled (visibility hidden), the header logo is 84px at 1440px, the drawer logo 72px at 1024px, the hero pulse is `1.6s ease-out 7 forwards`, and the new `mark.svg` with its track is served.
**Cost:** The orchestrator's task 11 brief diagnosed the symptom as a CSS problem without checking the SVG's width attribute; check the SVG root attributes before reaching for CSS on rendered diagrams.

## 2026-11-24 — Brand mark: dots on a track
The brand mark and favicons are now horizontal dots joined by a #667080 track (owner's option C, chosen over a vertical traffic-signal design). The brand test reads the favicon PNG with the standard library.
**Cost:** Task 16 was redesigned mid-task after the owner saw the first mark. The test decodes the PNG itself because the CI venv has no Pillow; do not add Pillow for it. Open follow-ups: f-sen8 (P3) nothing checks that the committed `favicon.png` matches what `make_favicon.py` produces; f-79pq (P3) the circle regex in `test_brand_mark.py` matches one attribute order only.

## 2026-11-24 — Theme header and diagram sizing
The Material header logo is 1.4rem (about 84px) and the drawer logo 1.2rem (about 72px). Mermaid images are capped at min(40rem,100%) and centred via their parent paragraph, and the first header topic is hidden while the page title is shown.
**Cost:** Task 11's AC4 was amended twice. The first amendment assumed a 16px root font; Material's root is 20px (font-size 125%), so the sizes had to be restated (f-e0aa, then f-8fxn). Compute rem sizes against 20px on this site. Browser checks of the built site are still pending: the orchestrator will do them after the PR build and deploy, so the header, scroll and diagram behaviour is verified from selectors and text tests only. The whole-session pytest failure (f-gqdv) was the old f-bthm collision on a branch cut before task 15, not a new fault.

## 2026-11-24 — Follow-up sweep: motion, landing guards, render, pytest session
Four small tasks closed fifteen follow-ups. The hero CI pulse now stops after a bounded count and the centred forges note has a class (12); the landing build fails on duplicate capture names and the srcset, `@import`, inline-colour and push-panel guards were tightened (13); the Mermaid render and lifecycle transform findings from tasks 04 and 05 were fixed (14); and loading the changelog build by path lets one `pytest site-src` session pass (root `pytest.ini` added), with the deploy concurrency key made per-ref (15). `rig owns` for task 10 was updated, closing f-xcb0.
**Cost:** Open follow-ups: f-2p6e (P3, from 12); f-vfzw and f-thea (P3, from 14); f-0gn1 (NOTE, from 15); their wording is in the verify reports, not copied here. The f-bthm collision was fixed by loading the changelog `build.py` by path in its test (`test_changelog.py`) rather than renaming either file; `pytest.ini` only sets `norecursedirs`.

## 2026-11-24 — Pages deploy workflow
`.github/workflows/pages.yml`, `build.sh` and `root.py` build the whole site and deploy it to Pages from main only, with the site guards run before deploy; `check_site.py` and the landing header partial were amended into Owns and edited. Merged through PR #1.
**Cost:** The decorative-image guard had to allow `aria-hidden` imgs with an empty alt. Follow-ups, all open: f-bthm (P3) `site-src/landing/build.py` and `site-src/changelog/build.py` are both imported as top-level `build`, so `pytest site-src` in one session collides (4 failed, 9 errors); each directory passes alone, so rename one or import by path (`test_landing.py:13`); f-p9ze (P3) the concurrency key sends a `workflow_dispatch` on a non-main ref into the deploy group, where it can cancel a pending main run whose content is then not published; key the group on `refs/heads/main` too (`pages.yml:25`); f-xcb0 (NOTE) `rig owns` lists only the original five paths, so a gate reading it will flag `check_site.py` and `header.html` until the field is updated.

## 2026-11-24 — Landing visuals
Narrow push panel, two forge panels and state visuals were added to the landing page as SVG partials with their own styles.
**Cost:** Follow-ups, all open: f-qk6m (P3) `test_push_panel_accepts_and_refuses` checks "a force push" against the whole refused column, so replacing it in the list still passes; scope to the `<li>` elements (`test_visuals_3_5.py:33`); f-0ky3 (P3) the centred "direct, no gh or glab" note is keyed on `text.note[x="360"]` rather than a class, so moving it drops its `text-anchor` (`forges.css:12`).

## 2026-11-24 — Landing page
`site-src/landing/build.py` assembles the landing page from partials and terminal captures, with a hero animation and guards against external references and colour literals.
**Cost:** Follow-ups, all open: f-qx4j (P3) the CI pulse animates forever after the card is done, which contradicts the svg desc and fails WCAG 2.2.2; bound the iteration count (`hero.css:22`); f-sfkd (P3) `load_captures` strips the `NN-` prefix, so `01-push.txt` and `04-push.txt` collide silently; fail on duplicates (`build.py:32`); f-mr59 (P3) the external-ref guard checks only the start of a srcset value and matches `@import` case-sensitively (`test_landing.py:182`); f-4n0e (P3) the colour guard misses named colours in inline `style` attributes on properties outside PAINT_CSS (`test_landing.py:256`); f-gd7q (NOTE) AC6 wording should name `tests/` as exempt from the colour-literal rule (`test_landing.py:239`).

## 2026-11-24 — Offline Mermaid rendering
`transforms/50_mermaid.py` and `site-src/build/mermaid/` replace every ```` ```mermaid ```` fence with a light and a dark SVG, rendered offline in the pinned mermaid-cli image (`--network none`, `-b transparent`) with rig-palette configs and swapped by scheme through `#only-light` / `#only-dark`. SVGs are cached by the hash of the fence, the config bytes and the image pin; a fence without `%% alt:` or a render error fails the build with page and line.
**Cost:** Two review rounds; the AC3 colour scan was widened from the theme variables to the whole config (f-rs3n) and rendered SVGs are now validated for `foreignObject`, scripts and external URLs. Follow-ups, all open: f-drha (P3) a fence indented 4 or more spaces, such as inside an admonition, is skipped silently and fails only later in task 08 with no page:line, so decide whether to render it with its indent or fail the build (`render.py:20`); f-fdg2 (P3) the cache key omits the docker flags, so changing `docker_argv` serves stale SVGs from a persistent local `.build/cache`; CI is unaffected (`render.py:64`); f-r5zg (P3) the colour scan in `test_mermaid.py:163` misses upper-case function names, `color()` and CSS system colours, so compile with `re.I` and extend the lists; f-r6fy (NOTE) `validate_svg` matches `https?://` case-sensitively and checks only cache misses (`render.py:91`). None occurs in a current rig ref.

## 2026-11-24 — Unversioned changelog page
`site-src/changelog/build.py` builds rig `main`'s `CHANGELOG.md` into a strict MkDocs page at `/rig-site/changelog/` in the shared theme, with relative links rewritten to blob URLs on `main` and links back to the landing page and docs. If rig `main` has no `CHANGELOG.md` it builds a placeholder page linking to GitHub releases and prints `::warning::`.
**Cost:** The first `rig task finish` was refused because an untracked `.venv2/` in the worktree counted as uncommitted changes; the stray environment was removed and finish re-run with the same sha. The worktree `.venv` also had to be rebuilt with python3.12 from `site-src/requirements.txt` (f-g622, environment only). No open findings.

## 2026-11-24 — Lifecycle diagram from each version's basic preset
`site-src/build/lifecycle.py` converts a version's `basic.json` preset into a `stateDiagram-v2` fence with a generated `%% alt:` line, and `transforms/30_lifecycle.py` inserts it at the end of the "## The `basic` preset" section of that version's `workflows.md`. Versions without `workflows.md` (v0.1.0) are skipped; a missing preset or heading fails naming the version.
**Cost:** The 04 fence contract said one-sentence alt text, but an alt naming every state and route needs several, so the contract was amended to a single-line alt (f-6g0r). Follow-ups, all open: f-1zbs (P3) `test_inserts_when_section_is_last` asserts only `endswith(fence)` so the newline handling at `30_lifecycle.py:31-32` is unguarded (`test_lifecycle.py:72`); f-q2vc (NOTE) the section scan is not fence-aware, so a `## ` line inside a code fence in the basic section would end it early, unreachable at any current rig ref (`30_lifecycle.py:27`).

## 2026-11-24 — Site guards
`site-src/checks/check_site.py` fails the build on external script or image references and checks the version page names and bundle allowlist; `check_actions_pinned.py` refuses any workflow `uses` that is not a pinned ref, scanning both `*.yml` and `*.yaml`.
**Cost:** The actions-pin reader is line-based and took three review rounds of patching YAML shapes one at a time (f-4waa); the settled rule is fail closed, so an unreadable `uses` layout is refused rather than passed. Do not add more per-shape patches; if it needs more, use a real YAML parser. A `.pytest_cache/` was committed by accident (f-27my) and removed. Follow-ups, all open: f-yf2h (P3) the external-URL normaliser does not strip leading C0 controls as WHATWG does, so a raw `\x01//cdn...` src exits 0 (`check_site.py:39`); f-vrbn (P3) the duplicate-attribute tests lack the `returncode == 1` assertion (`test_check_site.py:104`); f-2aqy (P3) a `uses` value with a trailing `,`, `'`, `#` or `}` is read as a prefix and a mutable ref passes (`check_actions_pinned.py:9`); f-afm3 (NOTE) two tests check two behaviours each against `docs/conventions.md` (`test_check_site.py:13`, `:85`). 09-changelog-page was verified in the same wave but is not merged yet.

## 2026-11-24 — Versioned docs pipeline
`site-src/build/` now assembles each rig version's docs from its git ref (`sources.py`, `assemble.py`, `links.py`, `nav.py`, `context.py`) and deploys every version with mike (`versions.py`) into a scratch site repo under `.build/`, never this repository's own `gh-pages`. Relative links are rewritten to blob URLs at the ref and relative image references fail the build.
**Cost:** Review fixed several link-rewrite bypasses (f-bn3s among them); the image-reference refusal is regex-based and still has gaps, so a parser-based check may be the next step rather than more regexes. Follow-ups, all open: f-q8hy (P3, raised by f-3fey NOTE) a missing `--transforms` dir is skipped silently and exits 0, a `docs/conventions.md` Errors break to fix before 04 and 05 add transforms (`assemble.py:67`); f-a9kh (P3) `unquote()` leaves raw spaces in rewritten link destinations (`links.py:103`); f-9b8s (P3) nav titles strip emphasis markers inside code spans (`nav.py:18`); f-w8fb (P3) raw HTML `<img>` with a relative src is neither refused nor rewritten (`links.py:153`); f-dmvq (P3) image-ref refusal bypassed by whitespace runs in labels and `![p] [x]` (`links.py:14`); f-qzch (NOTE) subprocesses inherit `GIT_DIR`/`GIT_WORK_TREE`, so drop them from the subprocess env (`versions.py:62`). None occurs in any current rig ref.

## 2026-11-24 — rig identity and Material theme
`site-src/theme/` now holds one token file (`tokens.css`, dark and light sets, signal-amber accent), self-hosted IBM Plex fonts with OFL text and sha256 sources, the lowercase `rig` wordmark and three-dot mark, `mkdocs.theme.yml` and overrides for the build to inherit. `site-src/checks/check_contrast.py` proves the contrast pairs in both sets and exits 1 naming failures.
**Cost:** Review round 1 fixes landed on the branch. The contrast script's `REQUIRED` list covers only the 11 tokens in the AC5 pairs, so `--rig-code-bg` and the font tokens can vanish from the light set unnoticed. Follow-ups, all open: f-48xr (NOTE) add code-bg and font tokens to the required set or cover them in the 08 guards (`check_contrast.py:31`); f-hr3e (NOTE) commit 5a851ab subject uses the slug rather than `<task-id>:` per `docs/conventions.md:15`, left as is because history is already merged.

## 2026-11-24 — Kit scaffold filled and toolchain pinned
`docs/conventions.md`, `docs/architecture.md` and `docs/release.md` now describe rig-site: the directory layout later tasks build into, repository topology, the release-to-Pages flow and the pytest and error-reporting rules. `site-src/requirements.txt` pins mkdocs, mkdocs-material, mike, pymdown-extensions and pytest, and `.gitignore` covers build scratch and worktrees.
**Cost:** Nothing abandoned. The pipeline must never write this repository's own `gh-pages` ref, because worktrees share refs: mike runs against a scratch repo under `.build/`. Do not use a default-deny `/*` rule in `.gitignore`.
