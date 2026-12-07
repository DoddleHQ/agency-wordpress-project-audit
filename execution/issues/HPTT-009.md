# HPTT-009 — 301 the 40 legacy 404s, fix 32 broken anchors and two malformed hrefs

- **Epic:** E2 · **Priority:** P1 · **Owner:** Developer · **Effort:** M · **State:** BLOCKED (D-03)
- **Depends on:** HPTT-016 / D-03 · **Blocked by:** D-03 redirect approval
- **Evidence:** `[THIRD-PARTY]`
- **Source:** `../../audit-data-2026-12/ubersuggest-crawl-analysis.md`, `ubersuggest-crawl-snapshot.md`

**Baseline:** 40 hard 404s (legacy `/beta/tour/*`, old `/tour/*`, `/travel/*` articles, category
and pagination URLs, 2 images); 32 pages with anchors pointing at them; 2 malformed URLs where
link-label text leaked into hrefs (`…/langza:%20%22Fossil%20village`,
`…/(opens%20in%20a%20new%20tab`).

**Fix:** 301 dead URLs to live equivalents; repair the 32 source links and the broken markup.
Do not 410 `skiing-solang-valley` until a replacement destination is agreed. Use `/seo/technical`.

**Acceptance:** 0 hard 404s, 0 anchors to dead URLs, no malformed URLs, `/trips/manali/` ranking
preserved.

**Verify:** crawl re-run (404 40→0, broken anchors 32→0) + manual check of the two malformed URLs.
