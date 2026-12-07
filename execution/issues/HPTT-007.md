# HPTT-007 — Entity schema, citability rewrites and llms.txt

- **Epic:** E3 · **Priority:** P1 · **Owner:** SEO · **Effort:** L · **State:** BLOCKED (HPTT-011)
- **Depends on:** HPTT-011 · **Blocked by:** HPTT-011 (do not rewrite Shaktipeeth pages yet)
- **Evidence:** `[THIRD-PARTY]`
- **Source:** `../../audit-data-2026-12/ubersuggest-supplement.md` §6 · audit §7

**Baseline:** 10 prompts, 5 answers, 0 mentions, 0% visibility, 0 share of voice, 0 owned
citations. TravelTriangle 40% visibility / 33.3% SOV. All 16 cited URLs third-party.

**Fix:** stable `@id` + `sameAs` Organization/LocalBusiness signals (`/geo-schema`,
`/geo-brand-entity`); self-contained answer-first passages on the two Shaktipeeth and top route
pages (`/geo-citability`, `/geo-content`); `llms.txt` with key URLs (`/geo-llmstxt`). Add Gemini
and Google AIO tracking (HPTT-018). Do not duplicate Rank Math's existing entities.

**Acceptance:** schema validates; llms.txt reachable; AISV visibility >0% with ≥1 owned citation.

**Verify:** `brand_visibility_overview` + `brand_citations`, same prompts and window.
