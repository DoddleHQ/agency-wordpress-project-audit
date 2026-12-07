# HPTT content & social workstream — index

**Version:** 2026-12-07 · **Goal:** qualified enquiries and bookings
**Owner map:** `../execution/playbooks/content.md` (website/blog), `../execution/playbooks/social-manager.md` (social)
**Work queue:** `../execution/02-ISSUE-REGISTER.csv` → HPTT-022…HPTT-025

## Start here by role

| Role | Read | Owns |
|---|---|---|
| Content owner | `00-CONTENT-STRATEGY.md` → `01-WEBSITE-CONTENT-PLAN.md` | HPTT-022, HPTT-023 |
| Social manager | `04-SOCIAL-MEDIA-PLAN.md` → `05-SOCIAL-CALENDAR.csv` | HPTT-024 |
| Developer + SEO | `04-SOCIAL-MEDIA-PLAN.md` §6–7 | HPTT-025 |
| Business owner | `01-WEBSITE-CONTENT-PLAN.md` §4 (publishing gates) | D-01, D-02 |

## Files

| File | Purpose |
|---|---|
| `00-CONTENT-STRATEGY.md` | Audience, five business pillars, funnel map, four social pillars, distribution, measurement |
| `01-WEBSITE-CONTENT-PLAN.md` | Page-type inventory and actions for products, services, categories, destinations and blog |
| `02-EDITORIAL-CALENDAR.csv` | 26 dated website/blog pieces over 13 weeks (2026-12-07 → 2027-03-08) |
| `03-BLOG-REFRESH-QUEUE.csv` | 19 prioritised blog/page refresh rows, including the 404 and thin-content clusters |
| `04-SOCIAL-MEDIA-PLAN.md` | Platform mix, limits from `dsocial specs`, four pillars, cadence, UTM, measurement |
| `05-SOCIAL-CALENDAR.csv` | 104 deterministic slots from `dsocial calendar`, filled with angles, source assets and CTAs |
| `GBP-OPTIMISATION-PLAN.md` | **Read first.** GBP completeness, categories, services, attributes, Q&A, booking, reviews, local pack (O-1…O-14) |
| `06-GBP-POST-PLAN.md` | 8 GBP posts/photo drops for 30 days — downstream of the optimisation plan |

## Evidence behind the plan

- `../audit-data-2026-12/gsc-30d-analysis.md` — 8 demand clusters, 10 CTR-failure queries,
  Shaktipeeth asset (3.63% / 9.56% CTR), 532 cannibalising queries.
- `../audit-data-2026-12/ubersuggest-crawl-analysis.md` — 1,910 thin pages, 1,893 empty metas,
  2,135 long titles, 1,924 missing H1, 41 duplicate metas.
- `../audit-data-2026-12/gbp-public-crawl.md` — 4.8★ / 107 reviews, 165 photos, Instagram signal.
- `../audit-data-2026-12/dsocial-calendar-13w.json` and `dsocial-specs-*.json` — deterministic
  schedule skeleton and platform limits.

## Rules

1. No price or train/permit claim before D-01/D-02 are signed (`../execution/03-DECISION-LOG.md`).
2. Don't add thin pages — 1,910 already exist. Expand or noindex.
3. Defend Shaktipeeth pages; HPTT-011 must finish before rewriting them.
4. Every social caption must pass `python3 scripts/dsocial validate-post --platform <slug>`.
5. Record live changes in `../execution/05-CHANGELOG.md`; never mark a task DONE without QA evidence.
6. Audience segmentation, social insights and GA4 events are `[NOT AVAILABLE]` — never invent them.

## Unresolved questions

1. What services does HPTT actually sell, and are there existing service pages?
2. Real weekly content and social capacity, and named platform owners.
3. Can insights exports and GA4 access be supplied (D-04) before the first campaign?
