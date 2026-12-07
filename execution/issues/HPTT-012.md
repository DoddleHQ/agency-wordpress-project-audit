# HPTT-012 — Apply WordPress archive settings and re-verify the heading patch map

- **Epic:** E2 · **Priority:** P2 · **Owner:** Developer · **Effort:** M · **State:** READY
- **Depends on:** HPTT-005 · **Blocked by:** none
- **Evidence:** `[STALE-NOV]` + `[THIRD-PARTY]` crawl
- **Source:** `implementation/README.md`, `wordpress/tripgo-heading-fix.md`, audit §5.4

**Fix:** Rank Math → Titles & Meta → Misc Pages → **Noindex Subpages = ON** for archives;
WooCommerce archive shows 16–24 products on page 1, sorted curated/popularity; verify the
selector-level heading patch map against the current live template (H1 → H2 → H3; no H6 quick
facts, no inverted related-tour titles).

**Acceptance:** settings applied in WP/Rank Math; heading hierarchy correct on 5 sample product
pages; `/tours/` category count and minimum price still match the live site.

**Verify:** staging crawl + manual check. Record settings changes in `../05-CHANGELOG.md`.
