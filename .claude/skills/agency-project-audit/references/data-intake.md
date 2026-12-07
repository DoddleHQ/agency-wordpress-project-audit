# Data intake — what to collect and how to validate it

## Required before analysis

| Layer | First-party source | Third-party fallback | Notes |
|---|---|---|---|
| Search | GSC Performance export, Query+Page+Date, current and prior windows | `domain_overview`, `domain_keywords` | Export must state the exact date range |
| Local | GBP Performance export (90 days) + public listing | — | Public listing gives rating, category, hours, photos, posts, attributes, booking link |
| Technical | Crawl export (status, H1, title, meta, canonical, schema) | Ubersuggest `site_audit` | Same domain and crawl depth on every re-run |
| Speed | GSC Core Web Vitals / field data | `pagespeed_audit` (lab + field), Lighthouse | Lab and field are different evidence; report separately |
| GEO | AISV export if configured | `brand_visibility_overview`, `brand_prompts`, `brand_citations` | Provider coverage must be stated |
| Off-page | Backlink export | `backlinks_overview`, `anchor_texts` | Third-party anchors are estimates, not verdicts |
| Conversion | GA4 report (sessions, events, revenue by landing page) | none | If unavailable, write `not available` |
| Content/social | CMS inventory + platform insights exports | `dsocial audit` on a supplied post export | No export → no engagement baseline |

## GSC row-cap test (run before trusting any CTR)

`dseo gsc-import` or `agency_audit.py check` should report:
- total rows, rows with clicks ≥1, max clicks per row, and whether the click sequence is
  non-increasing.
- If rows = 25,000 and the click sequence is monotone non-increasing, the export was capped:
  **all click-bearing rows are present; impression-only rows are truncated**.
  → clicks are reliable; impressions are undercounted; CTR is an upper bound.
  → never compare impressions, CTR or position across two differently capped exports.
- Remedy: re-export with fewer dimensions or a shorter window, or use the GSC API.

## GBP caveats

- A 90-day Performance export is not comparable to a "last month" manager-view figure.
- The public Google Maps page hides owner-only fields behind sign-in: secondary categories,
  description, services/products, Q&A, full post history, messaging status, review response rate,
  local-pack ranks, search terms. These are `not available` until manager access is granted.
- Never infer a completeness score from a public listing.

## Window discipline

1. Same length and same dimensions for every comparison.
2. Record the window and base beside every percentage in the evidence record.
3. Field data (CrUX) moves on a ~28-day rolling window — a two-day-old fix cannot show yet.
4. If a metric cannot be measured the same way twice, mark it `not available`; do not estimate.

## Intake gate output

Write `audit-data-<YYYY-MM>/DATA-INVENTORY.md` with: source, file/tool, window, row count,
evidence class, status (received / missing / capped), and the exact limitation. This file becomes
Appendix A of the report.
