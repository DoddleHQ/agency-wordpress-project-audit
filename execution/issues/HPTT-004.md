# HPTT-004 — 301 `/traveliq/himachal-in-november/` 404 to the surviving page

- **Epic:** E2 · **Priority:** P0 · **Owner:** Developer · **Effort:** S · **State:** READY
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[VERIFIED-DEC]` clicks + `[THIRD-PARTY]` 404
- **Source:** `../../audit-data-2026-12/ubersuggest-crawl-snapshot.md`, `gsc-30d-analysis.md` §4.3

**Problem:** the URL is a hard 404 yet earned 14 clicks in the prior 30 days and 2 in the current
window — residual demand on a dead page.

**Fix:** 301 to the correct live November article; update any internal anchor pointing at the old
URL. Do not 410. Use `/seo/technical`.

**Acceptance:** old URL returns 301; target returns 200; no anchor points to the old URL; clicks
retained in the next GSC export.

**Verify:** crawl re-run (`response_code_4xx` 35 → 34) + GSC 30-day re-export.
