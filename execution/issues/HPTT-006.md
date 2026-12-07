# HPTT-006 — Correct wrong duplicate meta descriptions

- **Epic:** E5 · **Priority:** P0 · **Owner:** Content · **Effort:** S · **State:** READY
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[THIRD-PARTY]` — verify in live HTML before editing
- **Source:** `../../audit-data-2026-12/ubersuggest-crawl-analysis.md` · audit §6.1

**Problem:** `/destination/rohtang-pass/` and `/destination/sangla-valley/` both use the
**Dharamshala** description ("Know everything about Dharamshala…"); `/locations/tibetan-wood-carving-center/`
uses "Jubbarhatti Airport (Shimla)". 41 duplicate meta descriptions in total.

**Fix:** write accurate, unique descriptions for the affected URLs. Do not simply truncate the
wrong text. Use `/seo-onpage`.

**Acceptance:** each affected URL has a description matching its subject;
`duplicate_meta_descriptions` 41 → 0 for these URLs.

**Verify:** crawl re-run + manual check of the 3 named URLs. Changelog surface = WordPress.
