# Installed DoddleOS skills and commands

**Updated:** 2026-12-07 · Sources:
- [DoddleHQ/DoddleOS](https://github.com/DoddleHQ/DoddleOS) — SEO/GEO v0.3.0, Local v1.0.0, partial Marketing v1.5.1; **Travel is an optional vertical pack**
- [DoddleHQ/doddle-social-media-skills](https://github.com/DoddleHQ/doddle-social-media-skills) — Social v0.1.0

OpenCode reads `.claude/skills/` directly. Slash commands live in `.opencode/commands/`,
organised by group: core `/seo/…`, `/geo/…`, `/local/…`, `/social/…`, `/content/…`,
`/agency/full-audit`; optional vertical `/travel/…` (loaded only after site classification).

**75 skills · 41 commands · 18 agents · 3 toolkits** (74 + 1 custom skill)

The per-pack agent counts add up to more than 18 because `copywriter`, `email-wizard` and
`planner` ship in more than one pack; they are installed once, so 18 files are unique.

| Pack | Version | Skills | Agents | Commands | Toolkit |
|---|---|---:|---:|---:|---|
| `doddle-seo-geo-skills` | 0.3.0 | 32 | 5 | 16 (seo, geo) | `dseo` v0.3.0 |
| `doddle-local-skills` | 1.0.0 | 5 | 6 | 5 (local) | — |
| `doddle-travel-skills` (optional vertical) | — | 6 | 5 | 6 (travel) | — |
| `doddle-social-media-skills` | 0.1.0 | 30 | 5 | 3 (social) | `dsocial` v0.1.0 |
| `doddle-marketing-skills` (partial) | 1.5.1 (skill; pack 1.6.0) | 1 (`content-strategy`) | 0 | 10 (content) | — |
| **custom (this workspace)** | 1.0.0 | 1 (`agency-project-audit`) | 0 | 1 (agency) | `agency_audit.py` v1.0.0 |

The Social pack's `common/` references were installed as `.claude/skills/social-common/` so they
do not overwrite the SEO/GEO pack's `common/` files. No social skill references `../common/`.

**Core vs vertical:** core skills are SEO/GEO, Local, Social, Content, Marketing and the custom
agency skill. Travel skills are optional and loaded only via `verticals/travel/manifest.yaml` after
the audit classifies the site. `verticals/_TEMPLATE/` is the blank manifest for any other industry;
`ecommerce`, `healthcare`, `legal`, `saas` and `local-services` are further examples. See
`.claude/skills/agency-project-audit/references/vertical-adaptation.md`.

**Platform packs:** `platforms/` holds optional stack manifests (`wordpress`, `shopify`, `magento`,
`wix`, `squarespace`, `webflow`, plus `_TEMPLATE`). No platform skill is required by the core audit;
the upstream `wordpress-agent-skills` pack is optional and not installed here. See
`.claude/skills/agency-project-audit/references/platform-adaptation.md`.

## Not installed: WordPress

The DoddleOS WordPress pack (`wordpress-agent-skills`, 20 skills + 3 agents) is
**GPL-2.0-or-later**, so it is deliberately not vendored here - install it separately (see the
README's *WordPress sites* section) to keep this repository MIT.

## Current inventory

Full details are also generated in the client workspace as `execution/06-SKILLS-INVENTORY.md`
(`execution/` is a workspace artifact and is not part of this repository).

## SEO (21)

| Skill | Path | Purpose |
|---|---|---|
| `seo-audit` | `.claude/skills/seo-audit/SKILL.md` | When the user wants a full SEO audit of a site: technical health, indexability, on-page basics, structured data, and priorities. Also use when the user ... |
| `seo-backlinks` | `.claude/skills/seo-backlinks/SKILL.md` | When the user wants to analyse a backlink profile or plan link building: referring domains, anchor diversity, profile health, and prospecting. Also use ... |
| `seo-competitor` | `.claude/skills/seo-competitor/SKILL.md` | When the user wants a competitor SEO analysis or comparison pages: keyword-gap analysis, the queries rivals rank for that you do not, and building 'vs' ... |
| `seo-content-brief` | `.claude/skills/seo-content-brief/SKILL.md` | When the user wants a content brief for a page: target intent, outline, entities to cover, questions to answer, internal links, schema, and a success me... |
| `seo-digital-pr` | `.claude/skills/seo-digital-pr/SKILL.md` | When the user wants to earn links and coverage through digital PR: linkable-asset ideas, outreach, journalist and HARO-style pitching, and what actually... |
| `seo-ecommerce` | `.claude/skills/seo-ecommerce/SKILL.md` | When the user wants to improve e-commerce SEO: Product and Offer structured data, category versus product-page intent, faceted navigation and pagination... |
| `seo-geo-fundamentals` | `.claude/skills/seo-geo-fundamentals/SKILL.md` | When the user wants to orient themselves in SEO or GEO: how the two disciplines differ, which one a problem belongs to, or which skill to use next. Also... |
| `seo-hreflang` | `.claude/skills/seo-hreflang/SKILL.md` | When the user wants to set up or debug international SEO and hreflang: x-default, self-referencing tags, return tags, and canonical consistency across l... |
| `seo-internal-linking` | `.claude/skills/seo-internal-linking/SKILL.md` | When the user wants to design or fix internal linking: hub-and-spoke architecture, anchor text strategy, orphan pages, and click depth. Also use when th... |
| `seo-keyword-clustering` | `.claude/skills/seo-keyword-clustering/SKILL.md` | When the user has recorded SERP results or a Search Console export and wants keywords grouped into same-intent clusters, plus cannibalisation found: whi... |
| `seo-keyword-research` | `.claude/skills/seo-keyword-research/SKILL.md` | When the user wants keyword research: seed ideas, search volume, difficulty, intent, and clustering into a URL plan of pages to create, optimise, or con... |
| `seo-local` | `.claude/skills/seo-local/SKILL.md` | When the user wants to improve local search visibility: Google Business Profile, NAP consistency, LocalBusiness structured data, service-area pages, and... |
| `seo-migration` | `.claude/skills/seo-migration/SKILL.md` | When the user is moving a site — changing domain, replatforming, restructuring URLs, or redesigning — and wants to protect organic search. Also use when... |
| `seo-onpage` | `.claude/skills/seo-onpage/SKILL.md` | When the user wants to improve a page's on-page SEO: match search intent, tighten the title and meta description, fix heading structure, and mirror the ... |
| `seo-programmatic` | `.claude/skills/seo-programmatic/SKILL.md` | When the user wants to build programmatic SEO pages at scale from a template and a dataset, or to audit pages already generated that way. Also use when ... |
| `seo-reporting` | `.claude/skills/seo-reporting/SKILL.md` | When the user wants an SEO performance report or forecast: organic clicks, impressions, CTR, average position and conversions, current vs previous perio... |
| `seo-schema` | `.claude/skills/seo-schema/SKILL.md` | When the user wants to earn rich results with structured data: Article, Product and Offer, FAQPage, HowTo, BreadcrumbList, and Review markup, plus valid... |
| `seo-strategy` | `.claude/skills/seo-strategy/SKILL.md` | When the user wants an SEO strategy, roadmap, or a prioritised plan of what to do next. Also use when the user mentions 'SEO roadmap', 'SEO strategy', '... |
| `seo-sxo` | `.claude/skills/seo-sxo/SKILL.md` | When the user wants search experience optimisation: winning SERP features (featured snippets, People Also Ask, AI Overviews, sitelinks) and improving cl... |
| `seo-technical` | `.claude/skills/seo-technical/SKILL.md` | When the user wants to fix technical SEO on a page or site: indexability, canonicalisation, rendering, mobile, Core Web Vitals signals, crawl paths. Als... |
| `seo-topical-map` | `.claude/skills/seo-topical-map/SKILL.md` | When the user wants a topical authority map: content clusters, hub-and-spoke architecture, coverage gaps, and cannibalisation checks. Also use when the ... |

## GEO (11)

| Skill | Path | Purpose |
|---|---|---|
| `geo-audit` | `.claude/skills/geo-audit/SKILL.md` | When the user wants a full GEO / AI-search audit of a site: crawl it, score citability, technical and schema across every page, and rank the fixes by wh... |
| `geo-brand-entity` | `.claude/skills/geo-brand-entity/SKILL.md` | When the user wants their brand recognised as a real entity by AI engines, or asks why ChatGPT, Perplexity, Gemini or Copilot does not seem to know thei... |
| `geo-citability` | `.claude/skills/geo-citability/SKILL.md` | When the user wants to know whether a single page can be cited by AI engines, or asks to improve its quotability for ChatGPT, Claude, Perplexity, Gemini... |
| `geo-content` | `.claude/skills/geo-content/SKILL.md` | When the user wants to rewrite page content so AI engines can quote it — self-contained passages, answer-first sections, and evidence density. Also use ... |
| `geo-crawlers` | `.claude/skills/geo-crawlers/SKILL.md` | When the user wants to audit or fix which AI crawlers may access a site, understand search/answer vs training vs user-initiated bots, or write robots.tx... |
| `geo-llmstxt` | `.claude/skills/geo-llmstxt/SKILL.md` | When the user wants to validate or draft an llms.txt file so AI engines can find a site's key pages. Also use when the user mentions 'llms.txt', 'llms.t... |
| `geo-monitor` | `.claude/skills/geo-monitor/SKILL.md` | When the user wants to monitor AI visibility over time — how much traffic ChatGPT, Perplexity, Gemini, Claude and Copilot send them and which pages thos... |
| `geo-platform` | `.claude/skills/geo-platform/SKILL.md` | When the user wants their content optimised for a specific AI engine — ChatGPT, Perplexity, Google AI Overviews, Bing Copilot, Claude or Gemini — or ask... |
| `geo-report` | `.claude/skills/geo-report/SKILL.md` | When the user wants a client-ready GEO / AI-search report turned from a deterministic audit into a deliverable. Also use when the user mentions 'GEO rep... |
| `geo-schema` | `.claude/skills/geo-schema/SKILL.md` | When the user wants AI engines to understand a site's entities and authorship through structured data: Organization identity, stable @id, sameAs, knowsA... |
| `geo-visibility` | `.claude/skills/geo-visibility/SKILL.md` | When the user wants to measure what AI engines actually say about them — brand mention rates, citation rates, competitor gaps, and per-engine visibility... |

## LOCAL (5)

| Skill | Path | Purpose |
|---|---|---|
| `local-ads` | `.claude/skills/local-ads/SKILL.md` | When the user wants to run local paid ads, get more booked jobs from Google or Meta, or split budget across LSA, search, and retargeting. Also use when ... |
| `local-booking` | `.claude/skills/local-booking/SKILL.md` | When the user wants more bookings, calls, quote requests, or appointments for a local service business. Also use when the user mentions "booking rate," ... |
| `local-gbp` | `.claude/skills/local-gbp/SKILL.md` | When the user wants to optimize their Google Business Profile, rank in the local pack / map pack, or get more calls from Google Maps. Also use when the ... |
| `local-pages` | `.claude/skills/local-pages/SKILL.md` | When the user wants to build location pages, service-area pages, or city pages that rank in local organic search. Also use when the user mentions "locat... |
| `local-reviews` | `.claude/skills/local-reviews/SKILL.md` | When the user wants more Google reviews, higher star rating, faster review velocity, or response templates for reviews. Also use when the user mentions ... |

## TRAVEL (6 — optional vertical pack, not core)

| Skill | Path | Purpose |
|---|---|---|
| `travel-booking` | `.claude/skills/travel-booking/SKILL.md` | Hold, confirm, change travel with accuracy gates + policy compliance. Use when ready to ticket leisure or corporate trips, group splits, or changes/canc... |
| `travel-growth` | `.claude/skills/travel-growth/SKILL.md` | Grow a travel business via GBP, reviews, itineraries, programmatic SEO. Use when marketing a travel agency, tour operator, or DMC. For pure trip plannin... |
| `travel-itinerary` | `.claude/skills/travel-itinerary/SKILL.md` | Build day plans (leisure) and trip chains (corporate) with routing + buffers. Use when shortlist chosen and plan needed, or multi-city travel unclear. F... |
| `travel-reviews` | `.claude/skills/travel-reviews/SKILL.md` | Capture post-trip reviews, referrals, loyalty. Use when trips complete and proof thin, or repeat bookings flat. For leisure UGC and corporate program fe... |
| `travel-search` | `.claude/skills/travel-search/SKILL.md` | Compare flights, stays, activities on price + policy + loyalty. Use when planning leisure trips or corporate travel, or when fares/policies unclear. For... |
| `travel-support` | `.claude/skills/travel-support/SKILL.md` | Handle disruption, visa/docs, expense for booked trips. Use when flights change, documents unclear, or corporate reconciliation pending. For rebooking l... |

## SOCIAL (30)

| Skill | Path | Purpose |
|---|---|---|
| `social-analytics` | `.claude/skills/social-analytics/SKILL.md` | When the user wants to understand what their social numbers mean: read a post export, explain the cadence, caption-compliance, alt-text, hashtag-fit and... |
| `social-audit` | `.claude/skills/social-audit/SKILL.md` | When the user wants a social media account audit: ingest their post export and score cadence, caption compliance, hashtag fit, alt-text coverage and eng... |
| `social-brand-voice` | `.claude/skills/social-brand-voice/SKILL.md` | When the user wants a social brand voice and tone guide with do and don't examples for captions and replies. Also use when the user mentions 'brand voic... |
| `social-captions` | `.claude/skills/social-captions/SKILL.md` | When the user wants social captions or post copy written or reviewed for a specific platform. Also use when the user mentions 'write a caption', 'Linked... |
| `social-community-management` | `.claude/skills/social-community-management/SKILL.md` | When the user wants a community management system: a reply taxonomy (answer, thank, route, hide, escalate), rules of engagement, and response-time expec... |
| `social-competitor` | `.claude/skills/social-competitor/SKILL.md` | When the user wants to benchmark their social account against named competitors from a provided export. Also use when the user mentions 'competitor anal... |
| `social-compliance` | `.claude/skills/social-compliance/SKILL.md` | When the user wants social content reviewed for disclosure, accessibility and claim safety: #ad and paid-partnership labels, alt text, captions, colour ... |
| `social-content-calendar` | `.claude/skills/social-content-calendar/SKILL.md` | When the user wants a dated social content calendar or posting schedule built from a start date, a horizon and a posting cadence. Also use when the user... |
| `social-creative-brief` | `.claude/skills/social-creative-brief/SKILL.md` | When the user wants a creative brief for a designer or videographer that carries the correct aspect ratio, duration and hook. Also use when the user men... |
| `social-crisis` | `.claude/skills/social-crisis/SKILL.md` | When the user wants a social media crisis plan or a response to a reputational event: severity levels, who speaks, on which channel, when, and a holding... |
| `social-employee-advocacy` | `.claude/skills/social-employee-advocacy/SKILL.md` | When the user wants an employee advocacy or employee-generated content program — turning employees into credible voices with guidelines and a shareable ... |
| `social-hashtags` | `.claude/skills/social-hashtags/SKILL.md` | When the user wants a hashtag set for a post or platform, or wants an existing caption's tags counted, deduped and checked against the platform cap and ... |
| `social-hooks` | `.claude/skills/social-hooks/SKILL.md` | When the user wants to write or sharpen the first line, first second or opening shot of a social post so it earns the scroll-stop. Also use when the use... |
| `social-influencer` | `.claude/skills/social-influencer/SKILL.md` | When the user wants an influencer or creator marketing plan — selecting creators, briefs, deliverables and disclosure. Also use when the user mentions '... |
| `social-instagram` | `.claude/skills/social-instagram/SKILL.md` | When the user wants to plan, write or review content for Instagram specifically: feed posts, carousels, Reels, Stories, captions, hashtags and cover tex... |
| `social-linkedin` | `.claude/skills/social-linkedin/SKILL.md` | When the user wants to plan, write or review content for LinkedIn specifically: text posts, articles, documents and carousels, from a company page or a ... |
| `social-linkedin-ads` | `.claude/skills/social-linkedin-ads/SKILL.md` | When the user wants to plan, build or read LinkedIn B2B ad campaigns — targeting, formats, creative and measurement caveats. Also use when the user ment... |
| `social-listening` | `.claude/skills/social-listening/SKILL.md` | When the user wants a social listening setup or report: query sets, monitoring and measurement separated, and a clear statement of what was measured ver... |
| `social-meta-ads` | `.claude/skills/social-meta-ads/SKILL.md` | When the user wants to plan, build or read Meta (Facebook and Instagram) ad campaigns — campaign structure, audiences, creative within spec and measurem... |
| `social-paid-strategy` | `.claude/skills/social-paid-strategy/SKILL.md` | When the user wants a paid social strategy — objective, campaign structure, audience, creative direction, budget allocation and measurement across platf... |
| `social-pinterest` | `.claude/skills/social-pinterest/SKILL.md` | When the user wants to plan, write or review Pinterest Pins as visual search: keyworded titles and descriptions, destination links, board choice and ima... |
| `social-reporting` | `.claude/skills/social-reporting/SKILL.md` | When the user wants a client-ready social media report built from an insights export, with every number tied to a named time window and an explicit comp... |
| `social-repurposing` | `.claude/skills/social-repurposing/SKILL.md` | When the user wants to atomise one long-form asset (a blog post, video, webinar, podcast or whitepaper) into platform-native social posts, or says 'repu... |
| `social-seo` | `.claude/skills/social-seo/SKILL.md` | When the user wants their social content found through search: keyworded profiles, Pinterest and YouTube treated as search surfaces, and hashtags used a... |
| `social-strategy` | `.claude/skills/social-strategy/SKILL.md` | When the user wants a social media strategy that turns business goals into an audience definition, a platform mix, four content pillars and a measuremen... |
| `social-tiktok` | `.claude/skills/social-tiktok/SKILL.md` | When the user wants to plan, write or review a TikTok video: the hook, the caption, sounds and trends used safely. Also use when the user mentions 'TikT... |
| `social-tiktok-ads` | `.claude/skills/social-tiktok-ads/SKILL.md` | When the user wants to plan, build or read TikTok ad campaigns — native creative, hooks, campaign structure and measurement caveats. Also use when the u... |
| `social-ugc` | `.claude/skills/social-ugc/SKILL.md` | When the user wants to source, brief, clear rights for and reuse user-generated content (UGC) and customer posts. Also use when the user mentions 'UGC',... |
| `social-x` | `.claude/skills/social-x/SKILL.md` | When the user wants to plan, write or review posts and threads for X (formerly Twitter): single posts, threads, replies and quote posts. Also use when t... |
| `social-youtube-shorts` | `.claude/skills/social-youtube-shorts/SKILL.md` | When the user wants to plan, write or review a YouTube Short: the vertical creative, the title, the description and its hashtags, and loop-friendly hook... |

## CONTENT (1)

| Skill | Path | Purpose |
|---|---|---|
| `content-strategy` | `.claude/skills/content-strategy/SKILL.md` | Content planning, creation, and distribution strategy. Use when planning content calendars, developing content pillars, creating editorial strategies, o... |

## AGENCY (1 — custom)

| Skill | Path | Purpose |
|---|---|---|
| `agency-project-audit` | `.claude/skills/agency-project-audit/SKILL.md` | Full 360° project audit that produces a frozen evidence record plus an executable work pack. `/agency/full-audit`. |

## Toolkits

- `scripts/agency_audit.py` → `python3 scripts/agency_audit.py check <workspace>` — intake gate: data inventory and GSC 25k-row-cap detection.
- `scripts/dseo` → `python3 scripts/dseo <command> --json` — SEO/GEO evidence (audit, gsc-import, cannibalize, score, report).
- `scripts/doddle_seo/` — 18 stdlib-only modules.
- `scripts/dsocial` → `python3 scripts/dsocial <command>` — social evidence (`version`, `specs`, `validate-post`, `hashtags`, `calendar`, `audit`, `report`, `doctor`).
- `scripts/doddle_social/` — 10 stdlib-only modules.

Smoke tests: `python3 scripts/dseo version`, `python3 scripts/dsocial doctor`,
`python3 scripts/agency_audit.py check .`.
