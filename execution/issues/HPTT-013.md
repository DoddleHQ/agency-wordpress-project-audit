# HPTT-013 — Publish the five cleaned prototypes after sign-off

- **Epic:** E5 · **Priority:** P2 · **Owner:** Content · **Effort:** L · **State:** BLOCKED (D-01/02/03/04)
- **Depends on:** HPTT-014, 015, 016, 017 · **Blocked by:** D-01 price, D-02 facts, D-03 redirects, D-04 access
- **Evidence:** `[DECISION]` + `[STALE-NOV]`
- **Source:** `implementation/README.md`, `HPTT_IMPLEMENTATION_QA.md`, `publish/`

**Scope:** `publish/manali-package-for-3-days.html`, `shimla-manali-package-from-surat.html`,
`shimla-manali-tour-package-from-kolkata.html`, `shimla-tour-package-from-delhi.html`,
`tours-shimla-manali-packages.html`.

**Fix:** apply approved SEO deltas and FAQ/ItemList schema fragments via Rank Math; apply approved
redirects; publish only after prices and facts are verified. Do **not** copy root drafts — they
contain internal notes. Kolkata has 0 reviews: no `AggregateRating` until ≥5 genuine reviews.

**Suggested order (D-05):** Delhi + category first (no price blocker), then the other three.

**Acceptance:** `python3 scripts/qa_html.py publish` still 5 PASS; Rich Results Test valid on each
URL; changelog entry per live page.

**Verify:** offline QA + Rich Results Test + GSC indexing requests (≤10 URLs/day).
