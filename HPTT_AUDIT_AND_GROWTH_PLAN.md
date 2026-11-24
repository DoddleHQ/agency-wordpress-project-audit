# HPTT by Planman's Group — Site Audit & Growth Plan
**Date:** 2026-11-18 · **Site:** https://www.hptourtravel.com · **Prepared from:** live crawl + local project files (HPTT_Packages/)

---

## 1. What the business is

- **HPTT by Planman's Group** — Himachal Pradesh tour operator, HQ **Top Floor, Keonthal Commercial Complex, opp. Co-operative Bank, Khalini, Shimla 171002** (phone +91 7807959741 / +91 9882018002, contact@hptourtravel.com).
- GBP (manager view, 2026-11-18): **4.8★ / 106 Google reviews** · Tour operator in Shimla · ~302 profile views last month · 408 interactions · profile incomplete (see §5).
- Flagship products: Shimla-Manali from (mostly) Delhi/Chandigarh/Mumbai/etc., plus a **pilgrimage vertical**: Himachal Shaktipeeth base tour (2N/3D), and two new extensions published Nov 16–17 2026:
  - `/tour/amritsar-golden-temple-himachal-shaktipeeth/` (4N/5D, ex-₹12,800)
  - `/tour/vaishno-devi-yatra-himachal-shaktipeeth/` (5N/6D, ex-₹16,200)
  These match the drafts in `HPTT_Packages/` — i.e. drafts are already shipped.
- Site claims "80+ reviews" on the base Shaktipeeth product — **verified: base page shows 82 reviews; new pages show 7 (Amritsar) and 2 (Vaishno).**

## 2. Stack & scale

WordPress + Elementor + Ovatheme **Tripgo** theme + WooCommerce (products = tours) + Ovatheme booking plugin (`ovabrw`) + Rank Math SEO + WP Fastest Cache + Buttonizer + Contact Form 7 + jQuery.

| Content | Count |
|---|---|
| Blog posts | 245 |
| Tour products | 147 |
| Destinations | 41 |
| Product categories | 35 |
| Pages | 14 |

~57+ products are **programmatic "ex-<city>" variants** (ex-Delhi, from Mumbai, ex-Chennai by train/flight…). Active publishing continues through Nov 2026.

## 3. Technical findings

**Good:** robots.txt sane; Rank Math sitemaps valid; HTTPS; self-canonicals; `TravelAgency` + `WebSite` + `SearchAction` schema; cache layer present; HTTP 200 everywhere checked; new pages carry proper canonical + index robots directives.

**Weight:** homepage & tour pages ~**180–225 KB HTML**, 2.5–3.1 s full load (curl). Heavy Elementor + WooCommerce + jQuery front-end. Hero slider JPEG 1920×800 preloaded.

**Lighthouse (homepage, no device emulation):**
- Accessibility **0.88** — unnamed buttons (menu toggle, dropdown toggles, booking-widget unit buttons), low-contrast text (booking form placeholders, guests label, counters), `<select>` without label (month/year dropdowns).
- Best practices **1.00**
- SEO **0.83** — **links without descriptive text** (empty anchors); plus the above a11y issues feed SEO.

**Schema gaps:** products emit only the Rank Math default block — no `TouristTrip`/`Product` with offers/aggregateRating surfaced in the checked pages, no `FAQPage` markup despite FAQ sections on tour pages → missed rich-result eligibility.

**On-page (new package pages):**
- Titles are boilerplate `"<Product> » HPTT By Planman's Group"` — no primary keyword targeting in title/H1 patterns; not aligned to search queries like "shaktipeeth tour with amritsar", "vaishno devi tour from chandigarh".
- Meta descriptions are scraped body sentences (auto-generated feel).
- Vaishno page ~1,930 words, Amritsar ~2,650 — decent but thin for competitive pilgrimage queries; no visible internal-link push from the base Shaktipeeth pillar (drafts only note it in a `<small>` SEO footnote, which is correctly *not* on the live page — but the internal linking itself is missing/unverified).
- Strikethrough pricing (₹18,500 → ₹16,200) — ensure claims are genuine (ASCI/MRP rules) or drop the strike-through.
- OG title apostrophe inconsistency: "Planmans' Group" vs "Planman's".

**Content hygiene:**
- ~147 products include obvious junk: `dzire-suri-tour-shimla-manali-maruti-dzire-lxi`, `alto-love-sharma-…`, `suv-japji-trevler-…` — car-rental SKUs polluting the tour catalogue (sitemap lastmod 2026-04).
- 245 posts, many dated 2022–2023 with no evident refresh cadence.
- Local assets in `Wordpress/HPTT/` (Jispa, Phuktal, Chandra-Taal-type JPGs, 300–400 KB each, filenames with spaces) — unoptimized, unnamed URLs.
- `HPTT_Packages/` is **not a git repo**, has `.DS_Store`s, and drafts that were published without any version trail.

## 4. Growth plan (adapted from the Doddle travel-growth framework)

### P0 — this week (quick wins, data-backed)
1. **CTR rewrite sprint** (biggest ROI): titles + metas for the 10 money pages in §5 — numbers/year/price/location modifiers. Targets: shakti-peeth blog (38.7K imp), delhi-to-dharamshala (42.6K), himachal-in-october (12.2K), himachal-in-november (9.7K), base tour, 5-shaktipeeth, dalhousie-khajjiar, 12-jyotirlinga.
2. **404 cleanup**: export 450 URLs from GSC → 301 to nearest live equivalent; spot-check 22 redirect errors; investigate 237 × 401.
3. **Fix the live SEO/a11y defects**: accessible names on buttons, label month/year selects, contrast on booking form + counters, descriptive link text / empty-anchor audit. (One template-level fix propagates site-wide.)
4. **Rewrite titles + metas** for the two new Shaktipeeth extensions and the base page around actual queries:
   - Base: "Himachal Shaktipeeth Tour Package – 5 Devi Darshan (2N/3D) Ex-Chandigarh"
   - Amritsar: "Shaktipeeth + Golden Temple Tour – 4N/5D Ex-Chandigarh | HPTT"
   - Vaishno: "Himachal Shaktipeeth + Vaishno Devi Tour – 5N/6D Ex-Chandigarh"
5. **Add schema**: `TouristTrip`/`Product` with offers + aggregateRating, `FAQPage` on all three Shaktipeeth pages; fix 9 invalid Product snippets + 1 unparsable item.
6. **Interlink the pilgrimage cluster**: base page → Amritsar & Vaishno extensions ("extend your yatra" module), both extensions → base, pillar → `/tour/12-jyotirlinga-tour-package/` and `/tour/5-shaktipeeth-tour-package/`.
7. **Prune junk SKUs** (car-rental products) — unpublish/410 or noindex; de-duplicate or genuinely differentiate ex-city pages.

### P1 — 2–4 weeks
6. **GBP + reviews engine**: complete the profile (exterior photo, map/directions module, Google QR, services list, weekly Posts/offers), then **post-trip WhatsApp review ask** (script + link) with a 24h review-response playbook. Goal: GBP 106 → 150+ reviews; replicate on-site 82-review base asset onto GBP. Also: cross-link Instagram (@hptourtravel, 2.1K) from profile + site.
7. **Content refresh**: update the `/traveliq/` seasonal set (delhi-to-dharamshala, himachal-in-october/november, chandigarh-to-shimla +118%) — 2026 dates, CTR rewrites, internal links to product pages. Prune/merge thin posts.
8. **Performance / mobile LCP (0 good URLs)**: convert hero + slider images to WebP/AVIF with proper `width/height`, lazy-load below fold, audit Elementor widgets for unused JS, re-measure LCP on mobile (goal < 2.5 s). This also clears the GSC "100% slow (LCP)" recommendation.
9. **Launch GSC/GA4 dashboards**: track the ~10 money queries, CTR, and call/WhatsApp click conversions per template.

### P2 — ongoing
10. **Scale the pilgrimage vertical** (proven winner: 82 reviews on base): Manimahesh, Shrikhand Mahadev, Churdhar, Kalpa/Kinnaur yatra packages; a "Devi Darshan Circuit" pillar page consolidating all pilgrimage products.
11. **Zanskar/Lahaul cluster** using the local JPG assets (Phuktal, Jispa, Shinku La) — strong 2026 interest, low competition vs Manali/Shimla.
12. **Process**: make `HPTT_Packages` a git repo; stage → review → publish workflow so drafts stop shipping untracked; image-optimization pass on all new uploads.

## 5. Live data verified 2026-11-18 (GSC + GBP, logged in read-only)

**GSC (sc-domain:hptourtravel.com), last 3 months (Aug 17 – Nov 16, 2026):**
- **3.29K clicks · 615K impressions · 0.5% CTR · avg position 9.8**
- Top queries: shaktipeeth cluster dominates — `shakti peeth in himachal pradesh` 68/2,232 · `shaktipeeth in himachal pradesh` 65/2,212 · `himachal pradesh shakti peeth` 48/1,278 · `shaktipeeth in himachal` 41/2,215 · `himachal shakti peeth tour package` 34/143 · `shakti peeth in himachal` 30/1,394 · `himachal shakti peeth` 28/1,773 · `himachal in november` 24/528 · `12 jyotirlinga tour package by bus` 23/148 · `5 devi darshan in himachal package` 22/220
- Top pages: `/traveliq/shakti-peeth-in-himachal-pradesh/` **754 clicks / 38,688 imp (1.9% CTR)** · `/tour/himachal-shakti-peeth-devi-darshan/` 353 / 4,263 (8.3% CTR) · `/` 230 / 6,940 · `/tour/dalhousie-khajjiar-tour-package/` 160 / 5,801 · `/traveliq/delhi-to-dharamshala/` 113 / **42,642 imp (0.27% CTR)** · `/tour/spiti-valley-tour-from-shimla/` 95 / 1,895 · `/traveliq/himachal-in-november/` 91 / 9,749 · `/tour/12-jyotirlinga-tour-package/` 89 / 1,824 · `/traveliq/himachal-pradesh-in-october/` 88 / 12,235 · `/tour/5-shaktipeeth-tour-package/` 74 / 1,484
- **Shaktipeeth cluster ≈ 1,181 clicks ≈ 36% of all organic clicks** (blog 754 + base 353 + 5-shaktipeeth 74)
- GSC flagged: `/traveliq/chandigarh-to-shimla/` +118% impressions recently
- Indexing: **2,021 indexed vs 7,138 not indexed** — Page with redirect 1,970 · Alt w/ proper canonical 1,399 · Blocked by robots.txt 1,007 · **404s 450** · noindex 366 · **401s 237** · redirect errors 22 · dup w/o canonical 13 · soft 404 2
- Core Web Vitals (CrUX, 11/9/26): **Mobile — 335 poor URLs, 0 good** (100% slow LCP) · Desktop — 335 need improvement, 0 good
- Rich results: Product snippets 238 valid / 9 invalid · Merchant listings 238/1 · **Review snippets 2,840 valid** · Breadcrumbs 392 · Q&A 16 · 1 unparsable structured data

**GBP (verified, manager view):**
- **4.8★ / 106 Google reviews** (not 4.9/81 — that third-party figure was stale) · Category: Tour operator in Shimla · Khalini address · Open till 9pm
- **~302 people saw the profile last month · 408 customer interactions (period unclear, likely trailing window)**
- Profile strength incomplete — Google prompts: add exterior photo, add map/directions to website, Google QR code, complete info, weekly-ish Posts, offers
- Instagram @hptourtravel 2.1K followers
- Calls/site clicks/directions not broken out in the panel without deeper drill-down — but GBP answers "yes, verified" and shows *low-but-real* engagement

**What the data changes:**
1. **CTR is the #1 site-wide problem** — 0.5% avg with 615K impressions. Rewriting titles/metas on the 10 money pages above (numbers + year + price + location) is the cheapest +30–60% click lever available. The two mega-impression `/traveliq/` seasonal posts (delhi-to-dharamshala 42.6K imp @0.27% CTR; himachal-in-october 12.2K; shakti-peeth blog 38.7K @1.9%) are the priority queue.
2. **Pilgrimage is the engine** — 36% of clicks. The Shaktipeeth extensions (Amritsar/Vaishno) + base page internal linking push is validated; replicate cluster pattern for 12 Jyotirlinga (89 clicks/1,824 imp — page exists and ranks, under-optimized).
3. **CWV mobile = 0 good URLs** — mobile LCP work (hero slider, JPEG→WebP/AVIF, Elementor widget audit, preload cleanup) is no longer optional; it also feeds the "100% pages slow (LCP)" GSC recommendation.
4. **450 live 404s** — pull list from GSC → map to nearest equivalent (301). 1,970 redirects — check for chains/loops (22 redirect errors). 237 × 401 — investigate source (likely `/wp-admin/` pingbacks or hotlink protection).
5. **GBP is underworked**: ~302 views/month with incomplete profile. Complete profile (exterior photo, map, QR, services list), add weekly posts/offers, and run the post-trip WhatsApp review ask — replicate the on-site 82-review asset onto GBP (goal: 106 → 150+).
6. **Fix 9 invalid Product snippets + 1 unparsable item** — quick Rank Math/WO schema cleanup.

## 6. Portfolio-wide, data-backed growth plan (non-pilgrimage included)

*(GSC UI blocks bulk export via automation; top-10 slice + targeted page pulls are what follows. Full 1000-row table still wanted — see §7.)*

### 8.1 The site's real CTR problem — corpus-level, not page-level
615K impressions → 3.29K clicks (0.5%). Position 9.8 means the site earns visibility but writes unclickable titles/metas. Live pulls confirm a pattern:

| Page | Imp | Clicks | CTR | Problem |
|---|---|---|---|---|
| /traveliq/delhi-to-dharamshala/ | 42,642 | 113 | 0.27% | Title has no year/price/number; meta truncated mid-sentence |
| /traveliq/shakti-peeth-in-himachal-pradesh/ | 38,688 | 754 | 1.9% | Question-ish H1, no "tour package/2026/price" hooks |
| /traveliq/himachal-pradesh-in-october/ | 12,235 | 88 | 0.7% | Poetic title; misses "weather/temperature/is it good" |
| /traveliq/himachal-in-november/ | 9,749 | 91 | 0.9% | Same pattern; misses snow/opening-date intent |
| /tour/12-jyotirlinga-tour-package/ | 1,824 | 89 | 4.9% | Decent CTR, but misses "by bus" modifier (its actual query!) |
| /traveliq/chandigarh-to-shimla/ | n/a | n/a | rising +118% | Good H1; add FAQ + product interlink + year |

**Fix library to apply site-wide:**
- Drop/shorten the boilerplate `» HPTT By Planman's Group` suffix on non-branded money pages (it eats ~30 chars of title budget)
- Title formula: `<Primary keyword> – <duration/price/year/number> | HPTT`
- Meta formula: answer + specificity (price band, duration, what's included) + CTA, ≤155 chars, no truncated sentences
- Description is being auto-scraped from body — write manual metas for every page ≥500 imp
- Front-load year (2026) and real numbers — CTR data across travel verticals consistently rewards this

### 8.2 Cluster strategy by impressions (not by gut)
1. **Seasonal evergreen** (`himachal in <month>` × 12, plus "himachal in winter/snow" etc.) — 12+13K+9.7K+ impressions sitting at <1% CTR. Refresh each with 2026-dated practical answers (open status, temps, road status, price), internal-link to 2–3 relevant packages, FAQ schema. Aim CTR ≥2.5% → **+400–600 clicks/quarter** from this set alone.
2. **How-to-reach / route (`X to Y`)** — 42.6K+ impressions on one page (delhi-to-dharamshala), more across the `/traveliq/` library (chandigarh-to-shimla +118%). These are top-of-funnel; add: fare/mode table, journey time, booking CTA to city-origin packages, FAQ schema, strong H1 with year. This is the cheapest impression-to-click engine on the site.
3. **Destination packages** (Dalhousie-Khajjiar 5.8K imp, Spiti-from-Shimla, Manali-ex-*, Shimla-manali variants) — consolidate ex-city near-duplicates where they add no unique value; differentiate or noindex the rest. Fix titles (year/price/rating), add review schema.
4. **Pilgrimage** — keep the push (36% of clicks) but it's the *proved* cluster, not the *only* one. Extend to 12 Jyotirlinga ("by bus" intent — bus yatra pages for Manimahesh/Shrikhand Mahadev/Churdhar already exist and rank).
5. **Emerging** (ranks #1-page-adjacent, under-optimized): `traveliq/chandigarh-to-shimla` +118% — watch 28-day windows and promote fast.

### 8.3 Content operations (the boring half that makes the above stick)
- **Refresh calendar**: seasonal posts refreshed 6–8 weeks before each month; 2026 dates everywhere; stale 2022–23 posts pruned or merged (target: no post answering a 2026 query with 2023 pricing)
- **Query-to-intent map**: every ≥500 imp query gets assigned (a) matching page, (b) meta rewrite, (c) FAQ entry. ~150 queries covers the bulk of impressions; export the full table to finish this
- **Junk SKU purge** (car-rental listings) — done in P0
- **Indexation hygiene**: 450 404s → 301 to nearest equivalent; verify 1,970 redirect-flagged URLs aren't chains (22 errors); review the 1,007 robots-blocked URLs are intentionally blocked (`/wp-admin/`, cart params fine; `product_cat` pages — check)
- **Schema**: 9 invalid Product snippets + 1 unparsable item; add FAQPage to top 30 impressions pages; earn more than the current 2,840 review snippets by keeping on-site review volume growing

### 8.4 GA4 / conversion plumbing (prerequisite for judging any of this)
GSC measures visibility; bookings come via call/WhatsApp/form. Without events, "did the rewrite work?" is unanswerable. Set up:
- GA4 (or GTM + gtag) `whatsapp_click`, `call_click` (tel:), `cf7_form_submit`, `wc_enquiry_submit` as **key events**
- Per-template conversion reporting (product vs traveliq vs blog)
- 30/60/90-day CTR + conversion re-measure vs baseline (0.5% CTR; 9.8 avg position)

### 8.5 Suggested order of attack (2 sprints)
**Sprint 1 (week 1–2):** CTR rewrites for the ~10 pages in §5/§6.1 · title/meta template fix (drop suffix) · schema repairs · 404→301 pass · FAQPage on top 15 pages · P0 a11y.
**Sprint 2 (week 3–4):** seasonal corpus refresh (12 pages, 2026) · how-to-reach CTA/interlink template · GBP completion + review-ask flow · GA4 key events · monthly GSC export automation (Google Sheets → weekly delta) — then re-baseline.
**Then:** portfolio expansion decisions (bus yatra cluster, new route pages) driven by the refreshed 90-day CTR data.

### 8.6 Explicitly NOT recommended now
- Publishing more Shaktipeeth pages — law of diminishing returns; optimize what ranks #8–15 first
- Dropping brand suffix everywhere on branded queries — keep for branded
- Bulk AI-generated rewrites without human price/availability checks — thin content penalty risk on an already-flagged 7,138 not-indexed corpus

## 7. Open questions / not available
- ~~GBP verified access?~~ **Yes — verified; 4.8★/106 reviews; profile incomplete.**
- ~~GSC/GA4 access~~ **GSC yes (domain property). GA4 NOT checked yet** — still unknown whether GA4/GTM events exist for call/WhatsApp/form clicks; bookings come via forms/WhatsApp/call so conversion visibility depends on this.
- Which pages drive bookings today (WooCommerce order source report)? **Not yet available** — needs WooCommerce Orders screen or GA4.
- ~~Strikethrough MRP genuine?~~ **Yes — keep, with schema Offer + priceValidUntil.**
- Actual hosting/PHP/cache config for the speed work; whether Elementor Pro/Tripgo child theme is in use (needed for P0 a11y fixes).

## 8. Local drafts vs live
`shaktipeeth-amritsar-tour.html` / `shaktipeeth-vaishno-devi-tour.html` → correspond to the two pages live since 2026-11-16/17. They are **not duplicates to republish** — any copy changes should be applied to the live pages (via WP/Elementor or the source HTML → WP), then the local drafts archived or turned into the canonical working copies in a git repo.
