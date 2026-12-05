# Plan

What is open, in priority order. Only `scribe` edits this file.

Each item: one line of what, one line of why it matters, and its blocker if it
has one. When an item is in flight, mark it with its task ids. Delete items you
no longer want rather than letting them rot — a plan nobody trusts is worse
than no plan.

---

## Now

<!--
### <title>
<What it is.> <Why it matters now.>
**Blocked by:** <or omit>
**In flight:** 01, 02
-->

### Owner action: Pages dispatch token
All site tasks are merged and the rig release dispatch is live: the owner set `RIG_SITE_DISPATCH_TOKEN` on the rig repo on 2026-11-24, and rig's `site-dispatch` workflow triggered rig-site pages run 45510354455, which deployed successfully.

### Follow-ups
All open P3 and NOTE findings, with no blocker; details in HISTORY.md.
- 12: f-2p6e (P3).
- 14: f-vfzw, f-thea (P3).
- 15: f-0gn1 (NOTE).
- 20: f-73rd (`site-src/changelog/build.py` still uses the default slugify), f-td7b (duplicate-heading suffix `_1` vs GitHub `-1`), f-aftw (layout nits).
- 18: f-0ggm (P3: `site-src/ecosystem/build.py:48` mermaid errors cite the generated file and are off by 2 lines from the `NAV_LINKS` header); the `== 3. landing and changelog` comment in `site-src/build/build.sh` is stale (now four parts).
- 16: f-sen8 (P3: no test that the committed `favicon.png` matches `make_favicon.py` output), f-79pq (P3: the circle regex in `test_brand_mark.py` matches one attribute order only).

## Next

### Link the Ecosystem section from the landing page and docs nav
**In flight:** 19 (stopped, not being recorded). Task 19 adds the header, hero, nav and version links to `/ecosystem/`, which is built but not yet reachable from anywhere. **Depends on:** 18 (merged).

### Convert the ecosystem pages to summaries
Once rig-hq has user docs, replace the hand-written rig-hq page (which describes v0.2.0 and is not rebuilt on a rig-hq release) with a summary linking rig-hq's own versioned docs. **Blocked by:** rig-hq user docs.

## Someday
