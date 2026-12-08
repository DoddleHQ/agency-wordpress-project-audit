# Layer → skill → tool → artifact map

| Layer | Skills | Tool / MCP | Evidence record section | Execution tasks | Content workstream |
|---|---|---|---|---|---|
| Frame & scope | `agency-project-audit` | `agency_audit.py check` | §2 scope, method, data ledger | — | — |
| Search | `seo-reporting`, `seo-keyword-clustering`, `seo-sxo`, `seo-onpage`, `seo-strategy` | `dseo gsc-import`, `dseo cannibalize`, GSC export | §4 | CTR rewrites, cannibalisation | Editorial calendar queries |
| Technical | `seo-audit`, `seo-technical`, `seo-schema` | `dseo audit/score`, Ubersuggest `site_audit*`, `pagespeed_audit`, Lighthouse | §6 | Template fixes, 404/redirect, speed | Linking rules |
| GEO | `geo-audit`, `geo-visibility`, `geo-brand-entity`, `geo-citability`, `geo-content`, `geo-schema`, `geo-llmstxt` | Ubersuggest `brand_*` | §7 | Entity/citability/llms.txt | Quotable passages |
| Local | `local-gbp`, `local-reviews`, `seo-local` | GBP export + public listing | §8 | Booking link, messaging, reviews | GBP optimisation → post plan |
| Off-page | `seo-backlinks`, `seo-digital-pr` | `backlinks_overview`, `anchor_texts` | §9 | Disavow review, outreach | Linkable assets |
| Conversion | `seo-reporting`, `measurement-plan` | GA4 / GTM | §10 | GA4 key events | UTM convention |
| Content | `content-strategy`, `seo-content-brief`, `seo-topical-map` | CMS inventory, crawl | §5 | Content plan, publish gates | Website content plan, editorial calendar |
| Social | `social-strategy`, `social-content-calendar`, `social-repurposing`, `social-analytics`, `social-compliance` | `dsocial calendar/specs/validate-post/audit/report` | — (linked) | Social execution, measurement | Social plan, calendar, GBP plan |
| Project/repo | `agency-project-audit` | git, file inventory | §11 | Repo hygiene, skill inventory | — |
| Vertical (optional) | manifest in `verticals/<name>/` | vertical's own checks | extra sections | extra tasks | extra page types/KPIs |
| Platform (optional) | manifest in `platforms/<name>/` | platform markers from crawl/HTML | extra sections | extra tasks | extra page types/KPIs |

## Slash commands

- `/agency/full-audit` — this skill's entry point.
- `/seo/*`, `/geo/*`, `/local/*`, `/social/*`, `/content/*` — core drill-downs.
- `/travel/*` is an **optional vertical drill-down**, loaded only when the site is classified as travel.
- Only the groups `seo` and `geo` ship with DoddleOS; the others are ported from `.claude/commands/`.
- Vertical packs and their rules live in `verticals/`, not in the core skill.

## Toolkit split

- `scripts/dseo` — search/technical/GEO evidence; commands include `audit`, `score`, `gsc-import`,
  `cannibalize`, `report`.
- `scripts/dsocial` — social evidence; `calendar`, `specs`, `validate-post`, `hashtags`, `audit`,
  `report`, `doctor`.
- `scripts/agency_audit.py` — workspace intake gate and GSC cap detection; no network, stdlib only.
