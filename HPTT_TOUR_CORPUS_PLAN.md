# HPTT /tour/ Corpus Optimization Plan
**Date:** 2026-11-18 · Source: product-sitemap.xml (147 URLs) + live fetch of all 147 pages + GSC/GBP data (see HPTT_AUDIT_AND_GROWTH_PLAN.md §5)
**Nothing on the live site has been changed. Every action below needs WP/Elementor access.**

---

## 1. Corpus snapshot

| Metric | Value |
|---|---|
| Products (`/tour/<slug>/`) | 147 |
| `/tours/` catalogue page | live, paginated, only 18 product links in HTML |
| `/tour/` (bare) | **404** — fine, sitemap uses `/tour/<slug>/` |
| Word count | min 512 · **median 1,605** · max 2,732 |
| Thin (<1200 w) | 10 pages |
| Titles with `»` boilerplate suffix | **90 / 147** |
| Titles >60 chars | **111 / 147** |
| Meta desc >160 chars | 42 · missing 1 |
| Missing/empty H1 | 9 |
| **FAQ schema blocks** | **0 / 147** |
| Reviews on page | median 17 · **40 pages <10 reviews · 18 with none** |
| Price in structured data | 146 / 147 |
| lastmod before 2026-06-01 | **112 / 147** (stale) |
| City-origin variants (ex-Delhi etc.) | 77 |
| Near-duplicate slug pairs (>0.75 Jaccard) | **26** |
| Junk SKUs (car-rental/bus) | 5 |
| Category mix | shimla-manali/general 57 · Ladakh 16 · honeymoon 13 · pilgrimage 9 · spiti/kinnaur 5 · family 8 · other 22 |

**Why /tour/ matters:** products click far better than traveliq/blog (base tour 8.3%, spiti-shimla 5.0% fragment, jyotirlinga 4.9%, 5-shaktipeeth 5.0% vs 0.27–1.9% for traveliq). They rank position ~5–12 today (site avg 9.8) — i.e. **striking distance**. Gains here convert directly to WhatsApp/call enquiries.

## 2. Tier A — proven impressions, rewrite titles/metas now

GSC (last 3 mo) product pages with click data — plus `» suffix` removal and numbers/year/price:

| Slug | GSC (clicks/imp/CTR) | Proposed title (≤60c) |
|---|---|---|
| `himachal-shakti-peeth-devi-darshan` | 353 / 4,263 / 8.3% | `Himachal Shaktipeeth Tour – 5 Devi Darshan 2N/3D Ex-Chandigarh` |
| `dalhousie-khajjiar-tour-package` | 160 / 5,801 / 2.8% | `Dalhousie Khajjiar 2N/3D Tour from Delhi ₹12,xxx | HPTT` |
| `spiti-valley-tour-from-shimla` | 95 / 1,895 / 5.0% | `Spiti Valley Tour from Shimla – 6N/7D | ₹– | HPTT` |
| `12-jyotirlinga-tour-package` | 89 / 1,824 / 4.9% | `12 Jyotirlinga Yatra by Bus – 18N/19D | 2026 | HPTT` (add "by bus" — its actual query) |
| `5-shaktipeeth-tour-package` | 74 / 1,484 / 5.0% | `5 Shaktipeeth Tour – 2N/3D Ex-Chandigarh | ₹– | HPTT` |
| `amritsar-golden-temple-himachal-shaktipeeth` | (new) | `Shaktipeeth + Golden Temple 4N/5D from Chandigarh | HPTT` |
| `vaishno-devi-yatra-himachal-shaktipeeth` | (new) | `Shaktipeeth + Vaishno Devi 5N/6D from Chandigarh | HPTT` |
| `manali-package-for-3-days` | (sitemap #1, refreshed 11/17) | `Manali Trip 2N/3D Ex-Delhi ₹5,900 | HPTT` |
| `shimla-manali-couple-package` / `-for-couples` | twin CTRs | consolidate, see Tier B |
| `himachal-tour-package-from-chandigarh` | thin (989w), <10 reviews | rewrite + expand content |

Meta formula: `[Specific answer] | [Duration] | [Price band] | [What's incl.] | [CTA + phone]` ≤155 chars. Drop auto-scraped descriptions everywhere ≥500 imp.

## 3. Tier B — near-duplicate consolidation (26 pairs)
Keep one canonical per intent; 301 the rest (map in WP with Redirection). Decision rule: keep the one with more reviews/impressions; merge content; never keep both.

Highest-value merges:
- `ladakh-tour-package-from-leh` ↔ `leh-ladakh-tour-package-from-leh` (Jaccard 1.0 — pure duplicates)
- `majestic-himachal-winter-tour-package-4n-5d` ↔ `majestic-snowy-himachal-winter-tour-package-4n-5d`
- `manali-tour-package-chennai-by-flight` ↔ `manali-tour-package-from-chennai-by-flight`
- `manali-tour-package-ex-chennai` ↔ `manali-tour-package-ex-chennai-7days`
- `manali-tour-package-ex-pune` ↔ `manali-tour-package-ex-pune-w-flight` ↔ `…-from-pune-by-flight`
- `shimla-manali-family-tour-package-ex-{delhi,kolkata,chandigarh}` ↔ `shimla-manali-tour-package-ex-{…}` ↔ `shimla-manali-group-tour-package-ex-delhi` — Family/Group/standard triples per city
- `9d-ladakh-tour-package-from-delhi` ↔ `ladakh-tour-package-from-delhi` ↔ `leh-ladakh-tour-ex-delhi` ↔ `leh-ladakh-tour-package-ex-delhi` — 4-way Delhi–Ladakh overlap
- `manali-honymoon-tour-package-ex-mumbai` ↔ `manali-tour-package-ex-mumbai` (typo + intent mismatch)
- `manali-family-tour-package` ↔ `shimla-manali-family-tour-package` ↔ `manali-group-tour-package-ex-ahmedabad` cluster
- `shimla-manali-tour-package-from-{shimla,pune,surat,kolkata,hyderabad}` — these are all the same trip sold per origin; keep one strong page per origin pair or consolidate to `ex-chandigarh/Delhi/Mumbai` only, noindex long-tail origins
- `dharamshala-dalhousie-tour-package` ↔ `shimla-dharamshala-dalhousie-tour-package`
- `unforgettable-himachal-tour-package` ↔ `unforgettable-himachal-winter-tour-package`
- `ladakh-package-ex-manali` ↔ `ladakh-tour-package-ex-manali`
- `manali-honeymoon-tour-package` ↔ `shimla-manali-honeymoon-tour-package`

Expected: ~20 redirects, better crawl budget, no cannibalization.

## 4. Tier C — purge junk SKUs (5)
`alto-love-sharma-shimla-manali-maruti-suzuki-alto-lxi` · `dzire-suri-tour-shimla-manali-maruti-dzire-lxi` · `suv-japji-trevler-shimla-manali-toyota-innova-2-0-gx` · `volvo-sleeper-bus-dharamshala-delhi-volvo-9400xl-bus` · `skiing-solang-valley` (512w, no reviews, orphan intent).
→ Unpublish + 410 (or 301 to nearest relevant package). Removes index bloat from an already 7,138-flagged corpus.

## 5. Corpus-wide mechanical fixes (one template pass)
1. **Strip `» HPTT By Planman's Group` suffix from all 90 non-branded product titles** (keep for branded queries only); get ≥80% of titles ≤60 chars (currently 111/147 over)
2. **Fix 9 pages with missing H1** (audit which: inspect flagged files)
3. **Add FAQ content + FAQPage schema to ALL 147 products** — zero today. 4–6 Q&A per product (best time, inclusions, pickup point, cancellation, senior-friendly) — eligibility for FAQ rich results on an already-clicking corpus; review snippets (2,840 valid on-site) show eligibility works
4. **Fix 9 invalid Product snippets + 1 unparsable item** (from GSC)
5. **Reviews on every money product**: 40 pages <10 reviews + 18 with none → post-trip WhatsApp review ask targeted at these; surface on-site review count in structured data
6. **Stale refresh**: 112 products lastmod before 2026-06 — batch-refresh July/October/winter prices, dates, and “2026” in titles, 20/week
7. **Thin pages** (512–1,198 words): expand to ≥1,500 — add itinerary table, map/distances, FAQ, internal links
8. **Price/offer schema**: add `priceValidUntil` + `availability` from booking engine where genuine

## 6. `/tours/` catalogue page — the unloved hub
- Title: `Himachal Tour Packages 2026 – Shimla, Manali, Spiti, Ladakh & Pilgrimage | HPTT` (drop the » suffix, add year + breadth)
- Meta: answer-style + price-from + CTA + phone
- **Add ItemList schema** (all 147 tours as ListItem with positions) — eligibility for carousel/list rich results + consolidates internal link equity
- **SSR all products**: currently 18 links in HTML; render full grid or server-side paginated links so Googlebot sees all 147 from the hub (or link to per-category hubs)
- **Canonical + rel next/prev strategy** on pagination (or noindex paginated pages ≥2)
- Interlink: hub → 3 money pillars (Shaktipeeth, Shimla-Manali ex-Delhi, Spiti) above the fold; each product links back to hub (“Browse all Himachal tours”)
- Add filter chips server-rendered (pilgrimage / honeymoon / family / trek / Spiti / Ladakh) — UX + internal anchors

## 7. Internal linking blueprint (product-first)
- **Pillar products** (Shaktipeeth base, Shimla-Manali ex-Delhi, Spiti-from-Shimla, Manali 3-day): receive links from header/footer/homepage (already partial), `/tours/` hub, and 3–5 supporting blog posts each
- **Every product** links: (a) same-circuit upsell (base ↔ Amritsar ↔ Vaishno), (b) 1 complementary product (honeymoon → Manali 3-day), (c) `/tours/` hub
- **New FAQ cross-links** use descriptive anchors (fixes Lighthouse “links do not have descriptive text” site-wide)

## 8. Measurement (needs §7 of audit: GA4 + events)
Baseline (3 mo): 3.29K clicks · 0.5% CTR · pos 9.8 · product clicks est. ~800–900.
Targets (90 days after Sprints): CTR ≥1.2% site-wide · ≥1,400 clicks/mo · all Tier A CTR ≥6% · 100% product pages with ≥10 reviews · 0 near-duplicate pairs · FAQ rich results on ≥50 products.
Weekly: GSC Pages report filtered `/tour/` (export CSV Mondays) + GA4 key events (whatsapp/call/form) per template.

## 9. Sprint plan
**Sprint 1 (wk 1–2):** Tier C purge (5) · Tier B redirects (~20) · title/meta rewrite Tier A (~10 pages) + suffix/60-char sweep · 9 H1s · 404 audit · FAQ schema pilot on 15 money products · ItemList schema on /tours/ · /tours/ title/meta.
**Sprint 2 (wk 3–4):** FAQ content on all 147 (templated, human-checked) · review-ask campaign on 58 low-review products · thin-page expansion · stale batch 1 · GA4 events · weekly GSC diff export.
**Re-measure day 30/60/90.**

## 10. What I need
1. WP admin (or Elementor export + hosting) for §2–§6 edits
2. Redirection plugin or .htaccess/Nginx map approval for Tier B/C
3. Confirmation of which Tier B pair is canonical per city (I proposed keep-rules — you confirm)
4. GA4 access / GTM container check
