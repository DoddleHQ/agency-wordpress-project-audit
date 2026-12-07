# Playbook — developer

**Your source of truth:** `../02-ISSUE-REGISTER.csv` rows where Owner role = Developer.
**Your evidence:** `../audit-data-2026-12/ubersuggest-crawl-analysis.md`, `ubersuggest-crawl-snapshot.md`,
`ubersuggest-supplement.md` §2, and `../wordpress/tripgo-heading-fix.md`.

## Tasks you own
HPTT-002 (mobile speed), 004 (november 404), 005 (templates: H1/meta/title/thin),
009 (404s, broken anchors, malformed hrefs — blocked by D-03), 012 (archive settings + headings),
021 (sitemap coverage, shared with SEO).

## Tools and commands
- DoddleOS: `/seo/technical`, `/seo-audit`, `/seo-schema`, `/geo-crawlers`.
- Ubersuggest MCP: `site_audit`, `site_audit_status`, `site_audit_results`, `pagespeed_audit`.
- Re-crawl with the same depth (10,000 URLs) for like-for-like comparison.

## Definition of done
- Fix the shared template, not individual pages, for H1/meta/title issues.
- Every 301 has a verified live target; no anchor points at a 404.
- Parameterised `?ovabrw_adults=1` variants are canonicalised, not redirected.
- Mobile lab LCP/TTI recorded before and after in `../05-CHANGELOG.md`.
- Heading hierarchy verified on 5 sample product pages (H1 → H2 → H3, no H6 quick facts).

## Blocked tasks
HPTT-009 cannot start until D-03 is signed. Do not guess redirect targets — especially
`skiing-solang-valley`, which must not be 410'd until a replacement destination is agreed.

## Do not touch
Rank Math schema entities already emitted by the live theme (`Product`, `Offer`,
`AggregateRating`, `BreadcrumbList`, `ItemPage`). Adding them again creates duplicates.
