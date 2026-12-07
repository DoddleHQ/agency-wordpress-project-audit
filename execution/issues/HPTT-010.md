# HPTT-010 — Consolidate 101 duplicate titles and 532 cannibalising queries

- **Epic:** E1 · **Priority:** P1 · **Owner:** SEO · **Effort:** L · **State:** READY
- **Depends on:** HPTT-001 for verification · **Blocked by:** none
- **Evidence:** `[DETERMINISTIC]` + `[THIRD-PARTY]`
- **Source:** `../../audit-data-2026-12/gsc-30d-analysis.md` §4.2, `ubersuggest-crawl-analysis.md`

**Baseline:** 532 cannibalising queries (11.1%), 101 duplicate titles. Examples: `chandigarh to
shimla distance` (3 pages), `delhi to manali distance`, `chicham bridge`, `chamunda devi temple`,
`delhi to mcleodganj`. `/activities/` and `/activity/` share a title; `-2` Q&A URLs duplicate the
originals.

**Fix:** merge or differentiate pages; canonical where merging is inappropriate. Use
`/seo-keyword-clustering`, `/seo-strategy`. Record the chosen canonical URL for every cluster.

**Acceptance:** duplicate-title count down; no contested top-5 query split across multiple URLs.

**Verify:** `python3 scripts/dseo cannibalize <rows.json>` + crawl `have_title_duplicates` 101→0.
