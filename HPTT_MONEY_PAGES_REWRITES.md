# Money Pages Rewrite Brief — /tour/ (147) + /tours/ categories (35)
**Date:** 2026-11-18 · **Status: REVIEW ONLY — nothing has been changed on the live site.**
Implement via Rank Math (title/meta) + Elementor/HTML (FAQ blocks) + Redirection (410s/301s). Fill `₹__` with the real price from WooCommerce at edit time — do not publish a placeholder.

**GSC reference (3 mo to 2026-11-16):** /tour/ 1,182 clicks / 75K imp / 1.57% CTR · /tours/ categories 36 clicks / 11K imp / 0.32% CTR.
**Success targets (90 d):** product CTR ≥ 2.5% · category CTR ≥ 1.5% · ≥ 60 products with FAQ rich results earning impressions.

## Global rules for every page below
1. Title ≤ 60 chars · format `Keyword – differentiator | HPTT` · **no `»` suffix** on non-branded
2. Meta ≤ 155 chars · `<specific answer + price/duration + CTA + phones>`
3. H1 = the query phrase (one H1; keep brand out of H1)
4. `aggregateRating` JSON-LD with the true on-site count — **only where ≥5 reviews exist**
5. 3–6 visible FAQ Q&As + `FAQPage` schema
6. "Next departure / price from / N reviews" badge in hero; next-departure date on group products
7. Descriptive internal anchors (kills Lighthouse link-text failures)

---

## A. Tier 1 /tour/ products — rewrite now

### 1. manali-tour-package-from-chennai-by-train — 34c, 6,885i, 0.49%, pos 9.0, 33 rev — **highest /tour/ opportunity**
- Current title: `Manali Tour Package From Chennai By Train - [7Nights / 8Days] » HPTT By Planman's Group` (78c)
- **Title:** `Manali 7N/8D Package from Chennai by Train – ₹__ | HPTT`
- **Meta:** `Train to Chandigarh + Volvo/cab to Manali. 7N/8D Chennai→Manali package — hotels, meals, transfers, driver. Prices from ₹__ PP. ☎ 7807959741`
- Notes: mention train numbers/days if real (do NOT fabricate). FAQ: train duration? which station? flight alternative? price 2-pax?

### 2. gobind-sagar-lake-bhakhra-dam-tour — 4c, 6,601i, 0.06%, pos 9.7, 12 rev
- Current: `Gobind Sagar Lake & Bhakhra Dam Tour Package By HPTT`
- **Title:** `Gobind Sagar Lake & Bhakhra Dam 1-Day Tour – ₹__ | HPTT`
- **Meta:** `Same-day Gobind Sagar + Bhakhra Dam excursion from Chandigarh/Una. Includes dam views, lake cruise add-on, transport. From ₹__ PP. ☎ 7807959741`
- Notes: both spellings **Gobind/Govind** must appear in meta/body (misspelling variants are in queries). FAQ: cruise timing? distance Chandigarh? dam entry?

### 3. dalhousie-khajjiar-tour-package — 160c, 5,801i, 2.76%, pos 10.2 (current title has »; keep CTR momentum)
- Current: `Dalhousie Khajjiar Tour Package From Delhi – [2Night / 3Days] » HPTT By Planman's Group`
- **Title:** `Dalhousie Khajjiar 2N/3D from Delhi – ₹__ | HPTT`
- **Meta:** `Delhi→Dalhousie Khajjiar package: Kalatop, Dainkund, Panchpula, Khajjiar meadow. MAP meals, AC vehicle, driver. From ₹__ PP. ☎ 7807959741`

### 4. himachal-shakti-peeth-devi-darshan — 353c, 4,263i, 8.28%, pos 6.6 — light touch
- Keep 8.3% CTR. **Title:** `Himachal Shaktipeeth Tour – 5 Devi Darshan 2N/3D Ex-Chandigarh | HPTT` (drops », keeps winning phrase)
- Add: priceValidUntil, aggregateRating (82 rev), extension links → Amritsar + Vaishno pages ("Extend your yatra").

### 5. manali-package-for-3-days — 64c, 3,439i, 1.86%, pos 8.2, 74 rev
- **Title:** `Manali Trip 3 Days from Delhi – ₹5,900 | HPTT` *(₹5,900 is your GSC-visible price — verify)*
- **Meta:** `Volvo Delhi→Manali + private cab, 2N/3D: Hadimba, Vashisht, Mall Road, Solang add-on. From ₹5,900 PP. 74 reviews 4.5★. ☎ 7807959741`
- Add sticky "Book Volvo seats — next departure: __" CTA.

### 6. dalhousie-tour-package-from-chandigarh — 24c, 2,308i, 1.04%, pos 6.7, 42 rev
- **Title:** `Dalhousie Khajjiar 4N/5D from Chandigarh – ₹__ | HPTT` *(current 3N/4D; keep 3N/4D if that's the product)*
- **Meta:** `Chandigarh→Dalhousie tour: Kalatop, Khajjiar meadow, Dainkund trek, Panchpula. MAP, AC vehicle. From ₹__ PP. ☎ 7807959741`

### 7. shrikhand-mahadev-trek-yatra — 14c, 1,673i, 0.84%, pos 9.5, 15 rev — **rewrite for trust**
- **Title:** `Shrikhand Mahadev Yatra 2026 — Suspended | 2027 Updates | HPTT`
- **Meta:** `Shrikhand Mahadev Yatra 2026 was suspended by Kullu administration (safety). Read official status, 2027 registration process, route & difficulty. Only book once notified. ☎ 7807959741`
- Body: status box at top (Suspended 28-Jun-2026); what happens next; you do NOT sell it now (disable booking); keep page ranked to capture 2027 intent. **User trust > one sale.**

### 8. spiti-valley-tour-from-shimla — 95c, 1,895i, 5.01%, pos 14.7, 78 rev
- Pos 14.7 = page 2. Push up: add H2s targeting `spiti valley tour package from shimla`, `spiti from shimla by road` (exact queries), route/season FAQ.
- **Title:** `Spiti Valley Tour from Shimla 6N/7D ₹__ | HPTT`
- Add aggregateRating (78).

### 9. 12-jyotirlinga-tour-package — 89c, 1,824i, 4.88%, pos 12.6, 14 rev
- Currently titled "- 18N/19D" (mis-speaks duration for bus variant) → split bus intent:
- **Title:** `12 Jyotirlinga Yatra by Bus – 18N/19D ₹__ | HPTT`
- Add FAQ block: "by bus or train?", "price 2026?", "which jyotirlingas?", "age limit?" + Bus Yatra landing section (next departure, coach class).

### 10. 5-shaktipeeth-tour-package — 74c, 1,484i, 4.99%, pos 8.7, 75 rev
- **Title:** `5 Shaktipeeth Tour 4N/5D – ₹__ | HPTT`
- Add aggregateRating (75) + Navratri 2027 date strip.

### 11. manali-tour-package-ex-mumbai — 11c, 1,446i, 0.76%, pos 13.8, 14 rev
- **Title:** `Manali Package Ex Mumbai by Train – 6N/7D ₹__ | HPTT`
- Meta must name train options + leave-days. FAQ: which train? flight option?

### 12. dharamshala-mcleodganj-tour-package-from-delhi — 13c, 1,412i, 0.92%, pos 9.9, 39 rev
- **Title:** `Dharamshala Mcleodganj Tour from Delhi – ₹__ | HPTT`
- Meta: `Delhi→Dharamshala by bus/Volvo/cab + bundled stay. Dalai Lama Temple, Bhagsu Nag, Namgyal Monastery. From ₹__ PP. ☎ 7807959741`
- Note: position 9.9 with 0.92% CTR — very fixable.

### 13. barot-valley-and-bir-billing-tour — 11c, 1,383i, 0.80%, pos 5.4, 46 rev
- Pos 5.4 is page 1! CTR 0.8% betrays the listing.
- **Title:** `Barot Valley + Bir Billing 4N/5D – ₹__ | HPTT`
- Meta: `Bir paragliding + Barot Valley: tea gardens, fishing, Chinas dhar, Rajgundha. Sightseeing package with transfers. From ₹__ PP. ☎ 7807959741`

### 14. shimla-manali-package-from-surat — 16c, 1,068i, 1.50%, pos 10.3
- Description lies ("Ex-Ahmedabad" for an Ahmedabad-origin query). Fix copy mismatch.
- **Title:** `Shimla Manali 9N/10D from Surat ₹__ | HPTT`
- Meta: actual Surat pickup points + train/flight routing.

### 15. Honeymoon cluster — retitle all 6 (Manali honeymoon)
Category demand: `tours/shimla-manali-honeymoon-packages` = 2,726i @ 0.11% pos 28.7; `tours/himachal-honeymoon-packages` = 291i @ 0.34% pos 22.8; `tours/manali-honeymoon` = 480i @ 0.00% pos 54.9; `tours/shimla-honeymoon-packages` = 64i pos 68.
- `all-season-himachal-honeymoon-tour-package` (52 rev): **Title:** `Himachal Honeymoon 7N/8D Shimla Manali – ₹__ | HPTT`
- `romantic-manali-honeymoon-package` (4 rev): **Title:** `Manali Honeymoon 4N/3D ₹__ | HPTT` → *(3N/4D as per product)*
- `manali-honymoon-tour-package-ex-mumbai` (typo slug; keep URL, fix H1/title): **Title:** `Manali Honeymoon from Mumbai 5N/6D ₹__ | HPTT`
- `shimla-manali-honeymoon-tour-package-8nights-9days-with-train-ex-kolkata`: **Title:** `Shimla Manali Honeymoon by Train 9N/8D from Kolkata – ₹__ | HPTT`
- `shimla-manali-couple-package` **and** `shimla-manali-tour-package-for-couples` — **duplicate intent**: consolidate copy; canonical the weaker (or at least differentiate: "budget" vs "premium" package).
- Category page `tours/shimla-manali-honeymoon-packages/` gets the new title: `Shimla Manali Honeymoon Packages 2026 – from ₹__ | HPTT` + FAQ.

### 16. solo-girls-shimla-manali-tour-package-ex-chandigarh — 20c, 599i, 3.34%, pos 11.1, 31 rev
- Already elite CTR. Only: FAQ schema + "female captain" badge in hero. Do not touch wording.

### 17. himachal-tour-package-from-chandigarh — pos n/a (<10 imp?), 989w, 8 rev
- 989 words is thin for ₹19,900 product @ position? — expand itinerary table, hotel list (budget/deluxe), inclusions icons → ≥1,500 words + FAQ.
- **Title:** `Himachal Tour from Chandigarh 6N/7D – ₹19,900 | HPTT`

### 18. manali-trip-package-from-delhi / manali-tour-package-ex-delhi — striking (0.14% / 0.23% @ pos 55 / 23.7) 
- **Leave for Tier 2** — position too deep for CTR-only fix; rewrite on content refresh.

### 19. Junk SKUs — unpublish + 410/Redirection (5 pages)
`alto-love-sharma…` · `dzire-suri-tour…` · `suv-japji-trevler…` · `volvo-sleeper-bus-dharamshala…` · `skiing-solang-valley` — confirm each is not linked from categories; remove from sitemap.

### 20. Citation gaps — every Tier A page keeps these consistent
Phones +91 7807959741 / +91 9882018002 · Shimla address · GBP link · "82 reviews on base page" social proof · 2026 prices.

---

## B. /tours/ categories — snapshot (GSC 3 mo)
36 clicks / 11,245 imp / 0.32% CTR. Duplicated taxonomy: `/trips/manali/` 3,173i vs `/tours/manali-packages/` 170i — **Google picked /trips/manali**. consolidate.

### B1. Consolidate dual taxonomy — one family survives
Decision table (keep `/tours/` everywhere; 301 `/trips/*` → `/tours/*`):
- trips/manali → tours/manali-packages
- trips/shimla → tours/shimla-packages
- trips/dharamshala-mcleoadganj → tours/dharamshala-packages
- trips/leh-ladakh → tours/leh-ladakh-packages
Also merge `tours/manali-packages` ↔ `tours/kullu-manali-packages` (146i) — keep one.
Also `/tours/shimla-manali-ex-chandigarh/` vs `/tours/shimla-manali-tour-package-ex-chandigarh` (product) — careful to NOT merge category into product; fine as is.

### B2. Rewrite the top-20 category titles/metas (pattern: `<Keyword> 2026 – from ₹__ | HPTT Tours`)
| Category (GSC) | New title |
|---|---|
| trips/manali → tours/manali-packages (11c, 3173i) | `Manali Tour Packages 2026 – from ₹5,900 | HPTT` |
| tours/shimla-manali-ex-ahmedabad (5c, 956i) | `Shimla Manali Package from Ahmedabad 2026 – ₹__ | HPTT` |
| tours/manali-ex-pune (5c, 577i) | `Manali Tour Package from Pune – Flight 2026 ₹__ | HPTT` |
| treks (5c, 548i) | `Himachal Treks 2026 – Triund, Churdhar, Manimahesh | HPTT` |
| tours/manali-ex-chennai (4c, 1097i) | `Manali from Chennai by Train 2026 ₹__ | HPTT` |
| tours/mcleodganj-packages (4c, 287i) | `Mcleodganj Tour Packages 2026 – from ₹__ | HPTT` |
| tours/shimla-manali-honeymoon-packages (3c, 2726i) | `Shimla Manali Honeymoon Packages 2026 ₹__ | HPTT` |
| tours/shimla-manali-ex-chandigarh (3c, 459i) | `Shimla Manali from Chandigarh 2026 ₹__ | HPTT` |
| tours/shimla-manali-packages (2c, 1514i) | `Shimla Manali Tour Packages 2026 – ₹__ | HPTT` |
| tours/spiti-valley-packages (2c, 202i) | `Spiti Valley Packages 2026 – ₹__ | HPTT` |
| tours/shimla-manali-ex-mumbai (1c, 813i) | `Shimla Manali from Mumbai by Train 2026 | HPTT` |
| tours/shimla-manali-ex-kolkata (3c, 206i, 1.46%) | keep—title tweak only `| HPTT 2026` |
| himachal/himachal-religious-tour-packages (1c, 7.69%, pos 12.3) | `Himachal Religious Tours 2026 – Shaktipeeth, Manimahesh | HPTT` — build into **pilgrimage hub** |
| tours/manali-ex-kerala/chennai/mumbai/pune/ahmedabad… | same pattern, keep price |
| tours/kinnaur-packages (5i) | `Kinnaur Kalpa Packages 2026 – ₹__ | HPTT` |
| tours/dalhousie-packages / dharamshala-packages / shimla-packages | same pattern |
| trips/* / tours/*/page/* | **noindex all paginated archives** (11 pages leaking in GSC incl. `tours/page/12` pos 1.9) — replace with rel next/prev or noindex |

Meta for every category ≤155c with price-from + CTA + phone + "N tours listed".

### B3. Category page content structure (apply to all 35)
1. H1 = keyword; 120–180 word intro with 2026 dates/prices/best-time table
2. ItemList schema (all listed products) + BreadcrumbList
3. FAQ: 4 Qs each (best time, price band, inclusions, visa/ID) — FAQPage schema
4. Interlink back to `/tours/` hub ("All Himachal tours →")

### B4. /tours/ hub (cross-ref §6 of TOUR_CORPUS_PLAN.md)
- Title: `Himachal Tour Packages 2026 – Shimla, Manali, Spiti, Ladakh, Pilgrimage | HPTT`
- Meta: `Browse 147 Himachal tour packages 2026 — Shimla Manali from ₹5,900, Shaktipeeth yatra, Spiti, Ladakh, honeymoon. WhatsApp/call 7807959741.`
- ItemList schema; full SSR grid; filter chips (Pilgrimage / Honeymoon / Family / Trek / Spiti/Kinnaur / Ladakh); breadcrumb; noindex pagination.

---

## C. Implementation & QA
1. Backup/export products JSON (WooCommerce) before edits
2. Rank Math title/meta per page; H1 via Elementor; FAQ blocks; aggregateRating/FAQPage/ItemList JSON-LD via Rank Math schema tab or theme snippet
3. Redirection plugin for all 301/410 in B1 + A-19 (test each)
4. Rich Results Test on 5 pilots before/after; then batch
5. GSC → URL Inspection → Request Indexing on edited Tier A pages (batch, ≤10/day)
6. Log changes in the git repo (when created — still pending)

## D. Priority order (1 sprint each)
Sprint 1: A1–A13 (top impressions) · A19 junk · B1 consolidation · B4 hub · B2 top-20 titles · noindex pagination
Sprint 2: A14–A17 + honeymoon cluster · B3 content structure · FAQ on all money pages · 404 sweep
