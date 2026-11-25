# HPTT Draft QA Report — 2026-11-24

## Scope
Five newer standalone drafts were reviewed against the current live site and WordPress/WooCommerce public APIs.

| Draft | Offline QA | Live state | Main blocker |
|---|---|---|---|
| Manali 3 days | PASS | Live SEO already updated 2026-11-24 | Woo ₹7,500 vs table ₹6,750; anomalous Deluxe tier |
| Shimla–Manali from Surat | PASS | Live SEO/body already updated 2026-11-24 | Woo ₹52,000 vs table ₹15,070; transit claims unverified |
| Shimla–Manali from Kolkata | PASS | Live SEO still old `»` suffix | Woo ₹30,990 vs table ₹25,620; 0 reviews; transit claims unverified; now uses mode-based 5N/6D–7N/8D duration policy |
| Shimla from Delhi | PASS | Live SEO still old `»` suffix | Add pax-wise table; verify Kalka Shatabdi/toy-train connection |
| Shimla–Manali category | PASS | Live SEO now says 2026-27; 39 products confirmed | Apply archive settings; keep ItemList only to avoid duplicate CollectionPage |

## Automated QA result
`python3 scripts/qa_html.py publish` → **5 PASS, 0 errors**.
Expected warning: category pagination noindex must be set in WordPress/Rank Math; it cannot be represented in the standalone HTML.

## Fixes made in `publish/`
- Removed internal Rank Math / pricing / publishing notes.
- Added explicit canonical links.
- Rebuilt each `FAQPage` from the visible `.faq-item` blocks so every schema question is present on-page.
- Updated category year/range to **2026-27** and retained the verified **39-product** count.
- Removed the live-product-grid placeholder from the category prototype.
- Left all prices and factual claims unchanged; they remain subject to the blockers above.

## Important live-schema note
Live pages already emit Rank Math `Product`, `Offer`, `BreadcrumbList`, `ItemPage` and (where eligible) `AggregateRating`. The handoff JSON fragments deliberately contain only `FAQPage` plus a standalone category `ItemList`. Adding Product/AggregateRating again would create duplicate entities.

## Still required before publication
1. Approve the WooCommerce price basis for Manali, Surat and Kolkata.
2. Verify train/flight/permit claims against current official sources.
3. Confirm redirects and the replacement for the orphan Solang skiing product.
4. Apply WordPress archive/grid/noindex settings.
5. Run Rich Results Test after staging and before live publication.
