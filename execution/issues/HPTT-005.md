# HPTT-005 — Fix shared destination/archive templates (H1, meta, title, thin content)

- **Epic:** E2 · **Priority:** P0 · **Owner:** Developer · **Effort:** L · **State:** READY
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[THIRD-PARTY]` — re-verify on a live sample before bulk edits
- **Source:** `../../audit-data-2026-12/ubersuggest-crawl-analysis.md` · audit §6.1

**Baseline (10,000 URLs):** `absent_h1_tags` 1,924 · `meta_description_empty` 1,893 ·
`title_long` 2,135 · `content_count_words` 1,910. Samples: `/culture/` 67 words,
`/destination/` 63, `/contact/` 110; no H1 on `/contact/`, `/adventure-explore/`,
`/destination/chamba/`. Crawl score 78, unchanged.

**Fix:** edit the shared templates (not individual pages) to emit an H1 and a unique meta
description, enforce title length, and expand or noindex thin archive pages. Use
`/seo/technical`, `/seo-onpage`; cross-check `../wordpress/tripgo-heading-fix.md`.

**Acceptance:** re-crawl shows absent H1 →0, empty meta →0, long titles →0, thin pages
substantially reduced; health score ≥90.

**Verify:** `site_audit` re-run with the same depth + a 5-page manual heading check.
