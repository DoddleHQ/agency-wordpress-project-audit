# Playbook — SEO owner

**Your source of truth:** `../02-ISSUE-REGISTER.csv` rows where Owner role = SEO or SEO/PR.
**Your evidence:** `../audit-data-2026-12/gsc-30d-analysis.md`, `ubersuggest-supplement.md`,
`ubersuggest-crawl-analysis.md`, and `../HPTTcom_FULL_PROJECT_AUDIT.md` §§4, 7, 9.

## Tasks you own
HPTT-001 (CTR rewrites), 007 (GEO entity/citability/llms.txt), 008 (backlink cleanup),
010 (duplicate titles + cannibalisation), 011 (Shaktipeeth investigation), 018 (GEO providers),
020 (clean GSC export), 021 (sitemap coverage, shared with developer).

## Tools and commands
- DoddleOS: `/seo/sxo`, `/seo/onpage`, `/seo/keyword-clustering`, `/seo/strategy`,
  `/geo/citability`, `/geo-brand-entity`, `/geo-llmstxt`, `/geo-monitor`, `/seo-backlinks`.
- Toolkit: `python3 scripts/dseo gsc-import …`, `python3 scripts/dseo cannibalize <rows.json>`.
- Ubersuggest MCP: `brand_visibility_overview`, `brand_citations`, `anchor_texts`, `competitors`.

## Definition of done
- Every changed title/meta has a first-party GSC reason (query, impressions, position, CTR).
- No `[THIRD-PARTY]` number is copied into a live page without verification.
- Cannibalisation fixes record which URL is canonical and why.
- GEO work states which skill rule was applied and re-measures with the same prompts.

## Blocked tasks
HPTT-007 is blocked by HPTT-011 — diagnose the Shaktipeeth click drop before rewriting those pages.
HPTT-010 depends on HPTT-001 for verification, not for starting.

## Escalate
Any price, train, permit or redirect decision → `../03-DECISION-LOG.md`. Do not guess.
