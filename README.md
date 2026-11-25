# HPTT SEO / Tour Optimization Workspace

Local working repository for `hptourtravel.com` — focused on money pages (`/tour/*`) and tour categories (`/tours/*`).

## Start here

1. `HPTT_MONEY_PAGES_REWRITES.md` — strategy and prioritized rewrite queue.
2. `HPTT_TOUR_CORPUS_PLAN.md` — full 147-product corpus audit.
3. `HPTT_KEYWORD_GAP_MAP.md` — GSC-backed keyword/CTR findings.
4. `HPTT_TOUR_CATEGORY_TEMPLATE.md` — category architecture blueprint.
5. `HPTT_EX_CITY_PACKAGE_TEMPLATE.md` — ex-city product architecture blueprint.
6. `implementation/README.md` — WordPress handoff files and blockers.

## Directory map

- `publish/` — cleaned standalone HTML prototypes. FAQ schema is synchronized with visible FAQ copy. These still need factual/price approval before WordPress publication.
- `implementation/` — SEO deltas, Rank Math candidate CSV, schema fragments, redirect map.
- `wordpress/` — selector-level Tripgo template patch map (actual child-theme files not present).
- `scripts/` — repeatable offline QA and publish-preparation tools.
- `hptourtravel.com-Performance-on-Search-2026-11-18/` — raw GSC exports (queries, pages, devices, countries, chart).
- `*.html` (root) — source drafts; some contain internal publishing notes and must not be copied wholesale into WordPress.

## Commands

```bash
# Validate cleaned HTML (title/meta/H1/JSON-LD/FAQ visibility/links/alt)
python3 scripts/qa_html.py publish

# Rebuild a cleaned file from a source draft and sync FAQ schema
python3 scripts/prepare_publish.py source.html publish/output.html https://www.hptourtravel.com/canonical-url/
```

## Current status

- Git baseline: `571e263`
- Cleaned publish files: 5
- Offline QA: 0 errors (one expected WordPress-only pagination warning)
- Live site changes made by this repository: **none**
- Blocking decisions: WooCommerce price basis (Manali / Surat / Kolkata), fare verification, redirect approval, WP/Rank Math access.
