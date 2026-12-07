# HPTT by Planman's Group — Full Project Audit (December 2026)

**Site:** https://www.hptourtravel.com · **Workspace:** `/Users/krishandutt/Documents/GIThub/HPTTcom`
**Prepared:** 2026-12-05 · **Finalised:** 2026-12-06 · **Type:** Full 360° (SEO · GEO · Local ·
content · technical · project status)
**Coverage:** balanced, severity-weighted · **Live-site changes made by this repository: none**

> **Status:** complete against all supplied data. The Ubersuggest crawl finished on 2026-12-06
> and its issue-level report is included in §6. Remaining gaps are owner-only GBP fields, GA4,
> sitemaps/WooCommerce/Rank Math data, and business decisions — all listed in Appendix A/C.

> **Execution:** this report is the frozen evidence record. Work is tracked in `execution/` —
> start at `execution/00-README.md`, use `execution/02-ISSUE-REGISTER.csv` as the work queue,
> and check `execution/03-DECISION-LOG.md` before starting any `[DECISION]` / `BLOCKED` task.
> `AGENTS.md` at the repo root defines the rules for automated agents.

---

## 0. How to read this report

| Tag | Meaning |
|---|---|
| `[VERIFIED-DEC]` | Confirmed from first-party exports supplied in December 2026 (GSC, GBP). |
| `[THIRD-PARTY]` | Ubersuggest estimate. Never blended with first-party figures into one score. |
| `[DETERMINISTIC]` | Computed by `dseo` from recorded evidence. |
| `[STALE-NOV]` | Only supported by the Nov 18–25, 2026 audits. Re-verify before acting. |
| `[NOT AVAILABLE]` | No data supplied and no safe way to check. Never guessed. |
| `[DECISION]` | Needs a business decision before action. |

Every percentage carries its window and base. No ratings, prices, rankings, traffic figures or
competitor facts have been invented. DoddleOS skills are named where their rules were applied.

---

## 1. Executive summary

The site has **two proven demand pockets** — Shaktipeeth/pilgrimage and "how to reach" route
queries — but they are held back by a site-wide **snippet/CTR emergency**, a **spam-heavy backlink
profile**, **critical mobile performance**, and **complete absence from AI answers**. Clicks are
flat month over month; the composition is shifting from pilgrimage toward route queries, and the
route pages that rank well are the ones losing the most potential traffic.

**Verdict on the five `publish/` drafts:** all pass offline QA, but **none are cleared for
publication**. Three are blocked on WooCommerce price basis and two on unverified factual claims;
live SEO changes already made on some pages need reconciliation first. `[STALE-NOV]` + `[DECISION]`

### Top findings

| # | Severity | Area | Finding | Evidence |
|---|---|---|---|---|
| 1 | P0 | Search | Site CTR **0.45% upper bound**; 532 cannibalising queries (11.1%); top-ranking queries such as `chandigarh to shimla distance` (7,675 imp, pos 1.6) get 0.18% CTR | `[VERIFIED-DEC]` + `[DETERMINISTIC]` |
| 2 | P0 | Technical | Mobile LCP **13.6 s**, TTI 13.9 s (lab), field LCP/FCP SLOW; 601 ms of redirect time. 70.6% of GBP views are mobile | `[THIRD-PARTY]` + `[VERIFIED-DEC]` |
| 2b | P0 | Technical | Crawl: **8,093 issues**, score 78 unchanged; 2,135 long titles, 1,924 missing H1, 1,893 empty metas, 1,910 thin pages — template-level, not page-level | `[THIRD-PARTY]` |
| 3 | P0 | GEO | **0% AI visibility, 0 mentions, 0 citations** across 10 tracked prompts; 16 cited URLs in AI answers, none ours | `[THIRD-PARTY]` |
| 4 | P1 | Off-page | DA 18 with 5,009 backlinks; **436 of 1,384 referring domains (31.6%)** use explicit link-selling/PBN anchors; 0 gov/edu | `[THIRD-PARTY]` |
| 5 | P1 | Local | GBP: 795 views / 154 interactions, **76.6% are directions**, 0 bookings, 0 messages — a wayfinding profile, not a booking channel | `[VERIFIED-DEC]` |
| 6 | P1 | Content | Shaktipeeth page lost 57 clicks MoM (193 → 136) yet still converts at 3.63%; route pages gained but at 0.1% CTR | `[VERIFIED-DEC]` |
| 7 | P1 | Technical | 40 hard 404s, 360 redirects, 32 broken internal anchors; Rohtang/Sangla pages carry the Dharamshala meta description | `[THIRD-PARTY]` |

---

## 2. Scope, method & data ledger

### 2.1 Sources

| Source | File / tool | Window | Status |
|---|---|---|---|
| GSC 30-day | `audit-data-2026-12/HPTT Search Console Data Dec 2026 - SAS_2026-12-05_16-53-19.csv` | 2026-11-01 → 12-03 | `[VERIFIED-DEC]` clicks complete |
| GSC 60-day | `..._16-52-31.csv` | 2026-10-01 → 12-03 | `[VERIFIED-DEC]` |
| GSC prior 30d (derived) | `gsc-prior-30d-2026-10.csv` | 2026-10-01 → 10-31 | `[VERIFIED-DEC]` |
| GSC 12-month (cross-check) | `..._16-19-53.csv` | 2025-12-01 → 2026-12-03 | Capped; CTR withdrawn |
| GBP Performance | `GMB insights (Performance Report) … 2026-9-4 - 2026-12-2 ….csv` | 2026-09-04 → 12-02 | `[VERIFIED-DEC]` |
| Ubersuggest crawl snapshot | MCP `site_audit_pages` | 2026-12-05 | `[THIRD-PARTY]` |
| Ubersuggest issue report | MCP `site_audit` / `site_audit_status` / `site_audit_results` | completed 2026-12-06 | `[THIRD-PARTY]` · `ubersuggest-crawl-analysis.md` |
| Ubersuggest CWV | MCP `pagespeed_audit` | 2026-12-05 | `[THIRD-PARTY]` |
| Backlinks + anchors | MCP `backlinks_overview`, `anchor_texts` | 2026-12-05 | `[THIRD-PARTY]` |
| Domain + competitors | MCP `domain_overview`, `competitors` | 2026-12-05 | `[THIRD-PARTY]` |
| GEO / AISV | MCP `brand_visibility_overview`, `brand_prompts`, `brand_citations` | 2026-11-05 → 12-05 | `[THIRD-PARTY]` |
| Tracked rankings | MCP `project_position_info` | 2026-11-05 → 12-05 | `[THIRD-PARTY]` |
| Prior audits | `HPTT_*_AUDIT*.md`, `implementation/`, 2026-11 GSC export | 2026-11-18 → 11-25 | `[STALE-NOV]` |
| DoddleOS framework | `.claude/skills/` (43), `.claude/agents/` (13), `.opencode/commands/` (27), `scripts/dseo` v0.3.0 | installed 2026-12-05 | Verified |

### 2.2 Method

- Promote `[STALE-NOV]` claims only when December data supports them.
- Keep DoddleOS evidence classes separate: **deterministic** (`dseo`), **live** (first-party
  exports), **third-party** (Ubersuggest), **stale**. Never merge into one score.
- Toolkit used: `dseo gsc-import` (9/9 signals on the 30-day comparison), `dseo score` smoke test,
  plus reporting/strategy/onpage/SXO/GEO/Local skill rules.
- The repo's convention is preserved: `publish/` files are prototypes, not live edits; schema
  fragments must not duplicate Rank Math's existing `Product` / `Offer` / `AggregateRating` /
  `BreadcrumbList` / `ItemPage`.

### 2.3 Critical data caveat — read before using any CTR number

All three GSC exports are capped at **25,000 rows** and sorted by clicks descending. In every
file, all click-bearing rows are present but impression-only rows are truncated:

- 30-day: 435 click-bearing rows, 24,565 impression-only rows truncated.
- 60-day: 852 click-bearing rows; prior-30-day derivation: 468 clicks.
- **Clicks are complete and consistent across files** (12-month Oct+Nov+Dec = 945 = 60-day;
  Nov+Dec = 477 = 30-day).
- **Impressions, CTR and position are NOT comparable across windows** — the current file shows
  105,417 impressions vs 44,893 in the prior file, a truncation artifact. Absolute CTR 0.45%
  is an **upper bound**; true CTR is lower. The earlier 12-month-derived 7.16% CTR was badly
  inflated and is withdrawn.

---

## 3. Business, stack & goal alignment

- **Listing verified:** HPTT by Planman's Group, Top Floor, Keonthal Commercial Complex, opp.
  Co-operative Bank, Khalini, Shimla, Himachal Pradesh 171002. `[VERIFIED-DEC]`
- **Stack `[STALE-NOV]`:** WordPress + Elementor + Ovatheme Tripgo + WooCommerce (tours as
  products) + OVABRW booking + Rank Math + WP Fastest Cache + Contact Form 7.
- **Scale `[STALE-NOV]`:** 147 tour products, 245 blog posts, 41 destinations, 35 categories.
- **Commercial goal:** enquiries and bookings, not clicks. The GBP and PageSpeed findings both
  indicate the current site leaks at the last step of that journey.
- `[NOT AVAILABLE]` current rating/review count, product counts as of December, and any change
  log for 2026-11-24 → 12-05.

---

## 4. Search performance

### 4.1 Current vs prior 30 days

| Metric | 2026-11-01 → 12-03 | 2026-10-01 → 10-31 | Comparable |
|---|---:|---:|---|
| Clicks | 477 | 468 | **Yes** (+1.9%) |
| Impressions | 105,417 | 44,893 | No (truncation) |
| CTR | 0.45% (upper bound) | 1.04% | No |
| Avg position | 7.77 | 9.49 | No |

### 4.2 The CTR emergency

Ten highest-impression queries in the current window:

| Query | Imp | Clicks | CTR | Pos |
|---|---:|---:|---:|---:|
| chandigarh to shimla distance | 7,675 | 14 | 0.18% | 1.6 |
| jwalamukhi temple | 5,028 | 9 | 0.18% | 3.5 |
| delhi to kasol | 4,608 | 5 | 0.11% | 1.0 |
| delhi to manali distance | 4,288 | 0 | 0.00% | 9.7 |
| chandigarh to shimla | 3,139 | 4 | 0.13% | 1.6 |
| delhi to dharamshala train | 2,306 | 2 | 0.09% | 9.7 |
| chandigarh to shimla train | 2,142 | 5 | 0.23% | 2.8 |
| gobind sagar lake | 1,955 | 0 | 0.00% | 9.1 |
| chamunda devi temple | 1,907 | 2 | 0.10% | 4.7 |
| airport in himachal pradesh | 1,888 | 0 | 0.00% | 4.2 |

Worst pages: `/traveliq/chandigarh-to-shimla/` 20,072 imp / 0.13% CTR;
`/destination/jwalamukhi/` 7,572 imp / 0.15%; `/traveliq/things-to-do-in-kalpa-kinnaur/`
6,553 imp / 0.18%. `[VERIFIED-DEC]`

Toolkit counts: **10,957** CTR-anomaly rows at position ≤5, **6,310** striking-distance rows
(pos 8–20), **532 cannibalising queries (11.1%)**. `[DETERMINISTIC]`

### 4.3 Winners and losers (click-based, comparable)

Winners by query: `chandigarh to shimla distance` +14, `chennai to manali train` +8,
`manali tour package from delhi for 3 days` +8, `jwalamukhi temple` +7,
`chandigarh to shimla train` +5.
Losers: `himachal pradesh shakti peeth` −13, `himachal in november` −10,
`himachal shakti peeth name` −9, `shaktipeeth in himachal pradesh` −9,
`shaktipeeth in himachal` −7.

Winners by page: `/traveliq/chandigarh-to-shimla/` +25,
`/tour/manali-tour-package-from-chennai-by-train/` +13,
`/tour/shimla-manali-package-from-surat/` +12, `/tour/manali-package-for-3-days/` +10.
Losers: `/traveliq/shakti-peeth-in-himachal-pradesh/` **−57** (193 → 136),
`/traveliq/himachal-in-november/` −12, `/traveliq/delhi-to-dharamshala/` −11,
`/tour/himachal-shakti-peeth-devi-darshan/` −10.

Some of this is seasonal (October vs November) and cannot be separated without a prior-year view.

### 4.4 The asset to defend

`/traveliq/shakti-peeth-in-himachal-pradesh/` still converts at **3.63% CTR** (136 clicks from
3,743 impressions) despite the decline; `/tour/himachal-shakti-peeth-devi-darshan/` at **9.56%**
(39 from 408). These are an order of magnitude above site average. Do not rewrite them
wholesale — investigate the click drop first. `[VERIFIED-DEC]`

### 4.5 Tracked rankings and long-run scope `[THIRD-PARTY]`

| Keyword | Vol | Position | Note |
|---|---:|---:|---|
| himachal travel agency | 720 | 2 | New entry (was unranked) |
| himachal pradesh travel agency | 880 | 4 | Unchanged |
| manali tour package | 49,500 | 23 | URL `/trips/manali/` — old taxonomy |
| kullu manali holiday package | 49,500 | — | Not ranking |
| kullu manali tour package | 74,000 | — | Not ranking |
| spiti package | 8,100 | — | Not ranking |

Long-run ranking-keyword count: 10,404 (Dec 2024) → 2,653 (Nov 2026); top-tier keywords 55 → 8.
Traffic estimates are unusable (provider gaps). The `/trips/manali/` ranking is a direct
constraint on the pending `/trips/*` → `/tours/*` redirect plan.

---

## 5. Content & on-page

### 5.1 Corpus health `[STALE-NOV]`

From `HPTT_TOUR_CORPUS_PLAN.md`: 147 products; word count median 1,605 (10 thin <1,200);
90/147 titles with `»` boilerplate; 111/147 titles >60 chars; 42 metas >160 chars, 1 missing;
9 missing/empty H1s; **0/147 FAQ schema blocks**; 40 pages with <10 reviews, 18 with none;
112/147 stale `lastmod` (before 2026-06-01); 77 city-origin variants; 26 near-duplicate slug
pairs (>0.75 Jaccard).

December corroboration: **532 cannibalising queries (11.1%)** from the 30-day GSC export
`[DETERMINISTIC]` — the duplicate/thin-content problem is live, not historical.

### 5.2 Heading / UX `[STALE-NOV]`

`HPTT_HEADING_UX_AUDIT.md` documents a consistent Tripgo template failure: H1 → H6 quick-fact
labels, duplicate "Tour Overview" H2s, mixed H3–H6 price headings, inverted related-tour
hierarchy, and an itinerary archive with no H1. **Not re-verified in December** — confirm against
the live template before issuing selector patches (`wordpress/tripgo-heading-fix.md`).

### 5.3 Publish prototypes

Five cleaned files in `publish/` pass `python3 scripts/qa_html.py publish` (5 PASS, 0 errors;
one expected WordPress-only pagination warning). `[STALE-NOV]` Their FAQ schema is synchronized
to visible copy, internal notes removed, canonicals added. Prices and factual claims were left
unchanged and remain blocked on decisions in §10.

### 5.4 Category architecture

`/tours/shimla-manali-packages` is the priority category (live count 39, minimum ₹9,300,
`[STALE-NOV]`). Archive settings (noindex subpages, 16–24 products on page 1, curated sort) are
WordPress/Rank Math settings, not representable in the standalone HTML. `[DECISION]`

---

## 6. Technical SEO

### 6.1 Crawl overview and issue inventory `[THIRD-PARTY]`

Completed 2026-12-06 (`ubersuggest-crawl-analysis.md`): **health score 78 — unchanged from the
previous crawl**. 10,000 URLs: 9,600 × 200, 188 × 301, 172 × 302, 40 × 404, 0 blocked.
**8,093 issues**: 2,052 errors, 6,041 warnings, 0 recommendations.

| Severity | Issue | Count | Impact |
|---|---|---:|---|
| Error | `content_count_words` (thin content) | **1,910** | high |
| Error | `have_title_duplicates` | 101 | high |
| Error | `duplicate_meta_descriptions` | 41 | high |
| Warning | `title_long` | **2,135** | medium |
| Warning | `absent_h1_tags` | **1,924** | medium |
| Warning | `meta_description_empty` | **1,893** | medium |
| Warning | `response_code_4xx` | 35 | medium |
| Warning | `have_broken_links_anchor` | 32 | medium |
| Warning | `seo_non_friendly_url` | 10 | medium |
| Warning | `title_short` / `duplicate_meta_description_tags` | 8 / 4 | medium |

Checks that **pass** (0 issues): sitemap present, valid SSL, pages allowed, no high load time
reported by the crawler, no empty/duplicate title tags. `have_sitemap: 0` is a crawler-level pass;
the sitemap files themselves were not supplied to this audit.

**Template-level, not page-level.** Missing H1s, empty meta descriptions and long titles cluster
on destination/archive/culture templates (e.g. `/culture/` 67 words, `/destination/` 63 words,
`/contact/` 110 words; no H1 on `/contact/`, `/adventure-explore/`, `/destination/chamba/`).
Fixing the shared templates fixes thousands of URLs at once — far higher leverage than editing
the five `publish/` prototypes.

**Wrong duplicate descriptions are an accuracy defect:** `/destination/rohtang-pass/` and
`/destination/sangla-valley/` both use the *Dharamshala* meta description;
`/locations/tibetan-wood-carving-center/` uses "Jubbarhatti Airport (Shimla)". Fix before any
promotion push. Duplicate `-2` Q&A URLs corroborate the 532 cannibalising queries in GSC.

### 6.1b Dead URLs, redirects and broken anchors `[THIRD-PARTY]`

- **40 404s** in three clusters: legacy `/beta/tour/*` and old `/tour/*` products; 17 legacy
  `/travel/*` and `/traveliq/*` articles; category/pagination/image URLs including
  `/tours/himachal/shimla-packages/`, `/tours/spiti-valley-tours/`, `/ideas/page/8/`,
  `/wp-content/uploads/2012/08/Chail1.jpg`.
- **`/traveliq/himachal-in-november/` is a 404 but still earned 16 clicks across the two
  30-day windows** — residual demand on a dead URL. 301 it to the surviving equivalent.
- **32 pages contain anchors pointing at those 404s** — e.g. `/himachal-tourism/` → its own
  `page/2/`, `/ideas/` → `page/2/` and `page/8/`, `/ideas/chamba-pangi-valley/` →
  `/beta/tour/…/`. Fix the 32 sources and 301-map the targets as one job.
- **Two malformed URLs** from broken markup: `…/traveliq/himachal-in-may/langza:%20%22Fossil%20village`
  and `…/traveliq/himachal-pradesh-in-april/(opens%20in%20a%20new%20tab` — link label text is
  leaking into hrefs. Fix the source posts.
- **360 redirects**, many carrying `?ovabrw_adults=1`; 302s cluster on `/discuss/?ap_page=shortlink`
  and `/checkout/`. Parameterised variants should be canonicalised, not redirected.

`[NOT AVAILABLE]` from the issue report: structured-data validity and per-template grouping
(the breakdown lists URLs, not templates). Core Web Vitals are in §6.2.

### 6.2 Core Web Vitals `[THIRD-PARTY]`

| | Desktop | Mobile |
|---|---|---|
| Field LCP / FCP | AVERAGE / AVERAGE | **SLOW / SLOW** |
| Lab LCP | 2.6 s | **13.6 s** |
| Lab TTI | 2.7 s | **13.9 s** |
| Lab Speed Index | 1.5 s | 5.0 s |
| CLS / INP | 0 / FAST | 0 / FAST |

Opportunities: unused JS 126 KB (650 ms mobile), unused CSS 145 KB (650 ms), unminified CSS
18 KB (150 ms), **redirects 601 ms mobile / 161 ms desktop**. With 70.6% of GBP views on
mobile, this is a conversion defect.

### 6.3 Structured data `[STALE-NOV]`

Rank Math already emits `Product`, `Offer`, `AggregateRating` (where reviews exist),
`BreadcrumbList` and `ItemPage`. Do not add these again. `implementation/schema/` holds FAQPage
fragments for the four products plus category FAQ and ItemList fragments; the category must use
ItemList only to avoid duplicating the live `CollectionPage`. Kolkata has 0 reviews — no
`AggregateRating` until ≥5 genuine reviews exist.

---

## 7. GEO / AI search visibility

Applied `geo-audit`, `geo-brand-entity`, `geo-citability`, `geo-content`, `geo-schema`,
`geo-llmstxt`. All figures `[THIRD-PARTY]`, window 2026-11-05 → 12-05, OpenAI provider only.

- 10 prompts across 7 topics; 5 answers available; **0 answers for 5 prompts**.
- **Brand mentions 0 · visibility 0% · share of voice 0% · average rank null.**
- Competitor visibility: TravelTriangle 40% / 33.3% SOV; Getway India Holidays, Safari Mentor,
  Vishal Tours, Tripoto 20% each / 16.7% SOV.
- **Citation share 0% — 0 of 5 answers cite hptourtravel.com.** All 16 cited URLs are
  third-party: traveltriangle.com (4), bookmydestination.com, fantasyworldholidays.in,
  vibrant.holiday, akbartravels.com, colorstays.in, getwayindiaholidays.com,
  himalayanbrothers.com, humsafarcommunity.com, makemytrip.com, rkholidaysmanali.com,
  safarmentor.com, travelhimalayas.in (last cited 2026-11-28).

**Diagnosis:** the gap is not ranking — it is **entity recognition, quotable content and
third-party citation**. Recommended sequence: stable `@id` + `sameAs` entity signals
(`geo-brand-entity`, `geo-schema`) → self-contained answer-first passages on the Shaktipeeth and
route pages (`geo-citability`, `geo-content`) → `llms.txt` (`geo-llmstxt`) → re-measure
(`geo-monitor`). Configure additional providers (Gemini, Google AI Overviews) — no data existed.

---

## 8. Local / Google Business Profile

Applied `local-gbp`. Data `[VERIFIED-DEC]`, 2026-09-04 → 12-02.

| Metric | Value |
|---|---:|
| Profile views | 795 (Search 489, Maps 306) |
| Calls | 13 |
| Messages | 0 |
| Bookings | 0 |
| Direction requests | 118 |
| Website clicks | 23 |
| Interactions | 154 |

Derived: interaction rate 19.4%; directions = **76.6% of interactions**; calls 8.4%; website
clicks 14.9%; mobile = **70.6% of views**; Maps = 38.5%.

**Finding:** the profile works as a wayfinding tool and not as a booking channel. `[VERIFIED-DEC]`
A public crawl of the listing on 2026-12-06 (`gbp-public-crawl.md`) shows a booking link **does
exist** — but it points to `https://www.hptourtravel.com/contact/`, a contact page, not a
reservation flow. That explains the zero bookings. The fix is a real booking URL / Reserve with
Google (Very High impact per `local-gbp`), then messaging with auto-reply, weekly posts, seeded
Q&A, and fresh photos. Verify messaging in the manager view — the export only proves zero activity.

**Public listing fields recovered 2026-12-06 `[VERIFIED-DEC]`:** rating **4.8 / 107 reviews**
(Nov 18: 4.8 / 106 → +1 review in ~19 days); distribution 5★ 93 / 4★ 10 / 1★ 4; primary category
**Tour operator**; full weekly hours (Sun/Wed 11 AM–9 PM, other days 9 AM–9 PM); phone
078079 59741; **165 photos**; owner post dated Oct 22, 2026; attribute "LGBTQ+ friendly"; no
wheelchair-accessible seating or toilet; owner replies to reviews. Google's review-topic labels:
trip planning 13, well-organized 14, helpful team 12, budget-friendly 9, Himachal trip 5,
Shaktipith tour 2, no hidden charges 2, customized tours 2, friendly guides 2. The 4 one-star
reviews (3.7%) warrant a `local-reviews` response/theme review.

`[STALE-NOV]` conflict: the Nov 18 audit recorded ~302 views "last month" and 408 interactions
against this export's 90-day totals — different windows/definitions, so **no trend can be
computed**. A third-party web result ("4.9 / 81") refers to a different entity and is rejected.

`[NOT AVAILABLE]` even after the public crawl: secondary categories, full attributes,
description, services/products with prices, Q&A, complete post history, photo recency, messaging
status, review response rate, local-pack ranks, search terms. Owner login or API needed.

---

## 9. Off-page / backlinks

All `[THIRD-PARTY]`: DA 18 · 5,009 backlinks · 1,384 referring domains · 3,670 follow /
1,339 nofollow · **0 gov/edu**.

Top anchors by referring domains:

| Anchor | Domains |
|---|---:|
| `professional link building services helping hptourtravel.com websites grow` | 308 |
| `high quality dofollow backlinks da 50 pa 40 premium pbn network service …` | 128 |
| `reliable guest post service to improve citation flow…` | 13 |
| `hptourtravel.com` (branded) | 7 |

**436 of 1,384 domains (31.6%) carry explicit link-selling anchors.** This explains DA 18
despite 5,009 links. Actions: stop any paid-link activity, run a disavow review, and replace
with real editorial links (digital PR, itinerary assets, local citations).

Competitors worth tracking (Ubersuggest-detected): `travelcoffee.in` (DA 9, 87 common keywords),
`tourmyindia.com` (DA 60, 178 common), `yatra.com`, `makemytrip.com`, `tripadvisor.com`. The
project currently has **0 competitors configured** out of 15 slots.

---

## 10. Conversion & commercial

- **Booking funnel `[NOT AVAILABLE]`** — GA4 property 290751065 is linked in Ubersuggest but no
  GA4 report tool is configured in this session. No sessions, conversions or revenue figures.
- **Price blockers `[DECISION]`:** Manali (Woo ₹7,500 vs table from ₹6,750), Surat (₹52,000 vs
  ₹15,070 — confirm whether 2-pax total), Kolkata (₹30,990 vs ₹25,620).
- **Factual blockers `[DECISION]`:** Surat train numbers 12925/22451/12471/12903 and direct vs
  connecting; Kolkata 12311 Netaji Express and Kalka toy train; Rohtang permit/Tuesday-closure
  wording. Verify against current Kullu administration rules.
- **Reviews `[STALE-NOV]`:** median 17 per product, 40 pages <10, 18 with none; Kolkata 0.
- **Redirects `[DECISION]`:** `/trips/*` → `/tours/*` (must preserve the `/trips/manali/`
  ranking at pos 23 for a 49,500-volume term) and five junk SKUs → 410; do not 410
  `skiing-solang-valley` until a replacement destination is agreed.
- **Access `[DECISION]`:** WordPress / Rank Math access needed to apply any change.

---

## 11. Project, repository & implementation status

- Repo renamed to **HPTTcom**; branch `main`; baseline commit `571e263`; no commits made by the
  audit; working tree contains only the new framework/report files and the `.gitignore` change.
- **Live changes made by this repository: none.** All prior work is prototypes/handoff files.
- `publish/` = 5 cleaned prototypes; root `*.html` = drafts containing internal notes; do not
  copy wholesale into WordPress.
- `implementation/` = SEO deltas, Rank Math candidate (blocked rows flagged), redirect map,
  6 schema fragments.
- `wordpress/tripgo-heading-fix.md` = selector-level patch map; re-verify against live template.
- `scripts/qa_html.py` and `prepare_publish.py` are repeatable offline tools; `scripts/dseo` +
  `scripts/doddle_seo/` are the installed DoddleOS toolkit.
- Audit artifacts: `gsc-30d-analysis.md`, `gsc-initial-analysis.md` (superseded),
  `gbp-initial-analysis.md`, `gbp-public-crawl.md`, `ubersuggest-supplement.md`,
  `ubersuggest-crawl-snapshot.md`, `ubersuggest-crawl-analysis.md`.

---

## 12. Prioritized roadmap

| Priority | Action | Area | Evidence | Owner | Verify by |
|---|---|---|---|---|---|
| P0 | Rewrite titles/metas for the 10 high-impression, low-CTR queries | SXO | `[VERIFIED-DEC]` | SEO | GSC CTR re-export, 30 days |
| P0 | Fix mobile LCP/TTI: unused CSS/JS, redirect chains | Technical | `[THIRD-PARTY]` | Dev | PageSpeed mobile re-run |
| P0 | Replace GBP `/contact/` booking link with a real reservation flow; enable messaging | Local | `[VERIFIED-DEC]` | GBP manager | Bookings/messages > 0 in 30 days |
| P0 | Fix shared destination/archive templates: H1, meta description, title length, thin content | Technical/Content | `[THIRD-PARTY]` crawl | Dev | Re-crawl: H1 1,924→0, empty meta 1,893→0, long titles 2,135→0 |
| P0 | Correct wrong duplicate descriptions (Rohtang/Sangla → Dharamshala text) | Content | `[THIRD-PARTY]` crawl | SEO | Re-crawl duplicate-meta count 41→0 |
| P0 | Resolve `/traveliq/himachal-in-november/` 404 → 301 to live equivalent | Technical | both | Dev | URL returns 301; clicks retained |
| P1 | Entity schema + citability rewrites on Shaktipeeth and route pages; `llms.txt` | GEO | `[THIRD-PARTY]` | SEO | AISV visibility > 0%, citations ≥1 |
| P1 | Disavow review; stop paid-link activity; begin editorial outreach | Off-page | `[THIRD-PARTY]` | SEO/PR | Anchor profile re-check, 90 days |
| P1 | 301 the 40 legacy 404s; fix 32 broken anchors and two malformed hrefs | Technical | `[THIRD-PARTY]` | Dev | Crawl re-run: 0 hard 404s, 0 broken anchors |
| P1 | Consolidate 101 duplicate titles and 532 cannibalising queries | Content | `[DETERMINISTIC]` + crawl | SEO | Both counts down |
| P1 | Investigate Shaktipeeth −57 clicks before any rewrite | Content | `[VERIFIED-DEC]` | SEO | Prior-year 30-day view |
| P2 | Apply WordPress archive settings and re-verify the heading patch map | Implementation | `[STALE-NOV]` + crawl | Dev | Template re-crawl |
| P2 | Publish the 5 prototypes after price/fact sign-off | Content | `[DECISION]` | Business/SEO | QA + Rich Results Test |

### 30 / 60 / 90 days

- **30 days:** P0 items; clean GSC re-export with device/country dimensions; verify fixes.
- **60 days:** GEO entity/citability work; backlink cleanup; cannibalisation consolidation;
  category archive settings.
- **90 days:** re-measure all baselines; publish approved prototypes; review GBP rating/reviews.

### Measurement plan

- GSC: re-export after 30 days using the **same window length and dimensions**; compare clicks
  only until the cap is removed (use fewer dimensions if needed).
- PageSpeed: mobile LCP target < 2.5 s; re-run after CSS/JS and redirect work.
- GBP: bookings/messages > 0; interaction mix shift away from 77% directions.
- GEO: AISV visibility > 0%, owned citations ≥ 1; configure Gemini + Google AIO tracking.
- Schema: Rich Results Test on each staged URL; ≤10 indexing requests/day.

---

## Appendix A — data freshness & gaps

| Source | Fresh | What we have | Gap / limitation |
|---|---|---|---|
| GSC 30-day (`..._16-53-19.csv`) | Yes (2026-12-05) | 2026-11-01 → 12-03; 477 clicks, 105,417 imp, 4,798 queries, 510 pages; CTR 0.45% upper bound | 25k cap: all click-bearing rows present, impression-only rows truncated; no device/country dimensions |
| GSC 60-day + derived prior 30d | Yes (2026-12-05) | 2026-10-01 → 12-03; prior Oct window 468 clicks; valid click-based winners/losers | Same 25k cap; impression/CTR/position deltas across windows not comparable |
| GSC 12-month (cross-check) | Yes but capped | 2025-12-01 → 2026-12-03; 12,751 clicks; used only to verify click completeness | 25k cap inflated CTR to 7.16% — figure withdrawn; see superseded `gsc-initial-analysis.md` |
| **GBP insights export** | Yes (2026-09-04 → 12-02) | 795 views, 154 interactions, 118 directions, 13 calls, 23 website clicks, 0 messages, 0 bookings | No prior period; no rating/review fields, categories, hours or photos in the export |
| **GBP public crawl** | **Yes (2026-12-06)** | **4.8★ / 107 reviews (5★93, 4★10, 1★4); category Tour operator; full weekly hours; 165 photos; booking link → `/contact/`; Oct 22 2026 owner post; LGBTQ+ friendly attribute; review topics; owner replies** | Owner-only fields hidden by sign-in: secondary categories, description, services/products, Q&A, full post history, photo recency, messaging status, review response rate, local-pack ranks, search terms |
| Ubersuggest crawl | Yes (complete 2026-12-06) | 10,000 URLs (9,600/360/40); score 78 unchanged; 8,093 issues — thin 1,910, long titles 2,135, no H1 1,924, empty meta 1,893, duplicate titles 101, 404s 35, broken anchors 32 | Schema validity and per-template grouping not in the report; `ubersuggest-crawl-analysis.md` |
| Ubersuggest PageSpeed | Yes (2026-12-05) | Mobile LCP 13.6 s / TTI 13.9 s, field LCP+FCP SLOW; desktop LCP 2.6 s | Lab + field estimates, not first-party CrUX export |
| Ubersuggest backlinks | Yes (2026-12-05) | DA 18, 5,009 links, 1,384 ref domains, 31.6% PBN anchors, 0 gov/edu | Third-party index; no toxic-link verdict without manual review |
| Ubersuggest GEO / AISV | Yes (2026-11-05 → 12-05) | 10 prompts, 5 answers, 0% visibility, 0 citations; competitor visibility and 16 cited URLs | OpenAI only; 5 prompts had no answers; no Gemini/AIO data |
| Ubersuggest positions | Yes (2026-11-05 → 12-05) | 6 tracked keywords; 1 up, 5 unchanged; `/trips/manali/` at pos 23 | Only 6 keywords tracked; 0 competitors configured |
| GA4 | No | Property 290751065 linked in Ubersuggest but no report tool in this session | Sessions, conversions, revenue, landing pages `[NOT AVAILABLE]` |
| Sitemaps, WooCommerce export, Rank Math settings, change log | No | Not supplied | Blocks price/factual decisions and indexation checks |
| Nov audits | Stale (2026-11-18 → 11-25) | Corpus, heading/UX, implementation QA, keyword gap, money-page rewrites | Re-verify before acting; price and factual claims unresolved |

## Appendix B — applied skill rules

| Skill | Rule applied | Section |
|---|---|---|
| `seo-reporting` | window + base on every figure; four standard checks; evidence classes kept separate | §4 |
| `seo-sxo` / `seo-onpage` | CTR anomalies only at position ≤5; snippet fixes before ranking pushes | §4, §12 |
| `seo-audit` / `seo-technical` | crawl status, 404s, redirects, canonicalisation | §6 |
| `seo-schema` | don't duplicate Rank Math entities; Kolkata review rule | §6.3 |
| `geo-*` | entity → citability → content → llms.txt → monitor sequence | §7 |
| `local-gbp` | completeness, booking link, messaging, mobile-first | §8 |
| `local-reviews` / `travel-growth` | review velocity and local-pack prominence | §8, §9 |
| `seo-strategy` | impact ÷ effort ordering with owners and verification | §12 |

## Appendix C — unresolved questions

1. Will you supply a GSC export with fewer dimensions so impressions are complete and CTR is exact?
2. What is the agreed WooCommerce price basis for Manali, Surat and Kolkata?
3. Can the Surat/Kolkata train and Rohtang facts be verified against current sources?
4. Approve `/trips/*` → `/tours/*` redirects with the `/trips/manali/` ranking preserved?
5. Can GA4, WooCommerce and Rank Math access be provided to close the conversion section?
6. Should the redundant `doddle-travel-skills-reference/` folder be removed now that the skills
   are installed in `.claude/skills/`?
