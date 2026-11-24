# WordPress Handoff Bundle

**Generated:** 2026-11-24 · **Live changes:** none.

## Files

| File | Use |
|---|---|
| `seo-field-deltas.csv` | Current live vs proposed title/meta, WP IDs, Woo price vs table price, review counts, blockers |
| `rankmath-candidate.csv` | Candidate `URL,Title,Description` import rows. **Do not bulk-import until blocked rows are approved.** |
| `redirect-map.csv` | Pending taxonomy 301s and junk-SKU 410s |
| `schema/faq-*.json` | FAQPage fragments; questions/answers exactly match the cleaned visible HTML |
| `schema/category-faq.json` | Category FAQPage fragment |
| `schema/category-itemlist.json` | ItemList fragment only — avoids duplicating the live CollectionPage entity |

## Safe schema workflow

The live product pages already emit Rank Math `Product`, `Offer`, `AggregateRating` (where reviews exist), `BreadcrumbList` and `ItemPage`. **Do not add those again.**

1. Open the product/category in WordPress.
2. Rank Math → Schema → add **Custom Schema** (`FAQPage`), paste `schema/faq-<slug>.json`.
3. For the category, add the `ItemList` fragment under the existing `CollectionPage` (or as a custom schema only if Rank Math cannot nest it).
4. Test the staged/live URL in Google Rich Results Test.
5. Kolkata has **0 reviews**: do not add `AggregateRating` until ≥5 genuine reviews exist.

## Rollout order

### Ready for SEO-only edits (still verify copy)
- `shimla-tour-package-from-delhi` — title/meta candidate; price ₹7,410 matches WooCommerce.
- `tours/shimla-manali-packages` — title/meta candidate; live category count is 39 and minimum price ₹9,300.

### Blocked pending pricing decision
- `manali-package-for-3-days` — live Woo price ₹7,500 (sale), table starts ₹6,750 (12 pax).
- `shimla-manali-package-from-surat` — live Woo price ₹52,000, table starts ₹15,070; confirm whether ₹52,000 is a 2-pax total.
- `shimla-manali-tour-package-from-kolkata` — live Woo price ₹30,990 (sale), table starts ₹25,620 (15 pax).

### Blocked pending factual verification
- Surat: verify 12925 / 22451 / 12471 / 12903 routing and whether STV–IXC is direct or connecting.
- Kolkata: verify 12311 Netaji Express timings/route and Kalka toy-train connection.
- All: verify Rohtang permit/Tuesday-closure wording against the current Kullu administration rules.

### Blocked pending redirect approval
- `/trips/*` → `/tours/*` taxonomy consolidation.
- Five junk/orphan SKUs → 410. Do not apply `skiing-solang-valley` 410 until a replacement destination is agreed.

## WordPress settings (not encoded in HTML)

- Rank Math → Titles & Meta → Misc Pages → **Noindex Subpages = ON** for archives.
- WooCommerce archive: render 16–24 products on page 1; default sort Curated/Popularity.
- Fix wrong category tags, raw image filenames/alt text and duplicate cards before promoting the category.

## Verification after publishing

1. `python3 scripts/qa_html.py publish`
2. Staging/live Rich Results Test on each URL.
3. GSC → URL Inspection → Request Indexing (≤10 URLs/day).
4. Re-export GSC after 30 days; compare `/tour/` CTR (baseline 1.57%) and category CTR (baseline 0.32%).
