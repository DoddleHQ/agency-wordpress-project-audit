# HPTT Tour & Itinerary Heading / UX Audit
**Date:** 2026-11-25 · **Scope:** representative live `/tour/*` pages, `/itinerary/` archive and one itinerary article; compared with the cleaned `publish/` drafts.

## 1. What I found

### Product pages (`/tour/*`)
The shared Tripgo/WooCommerce product template causes a consistent hierarchy problem:

1. `H1` product title
2. `H6` quick-fact labels: Duration, Max People, Min Age, Pickup
3. `H2` Tour Overview
4. Mixed `H3` / `H4` / sometimes `H5` / `H6` for price and subsection labels
5. `H2` Inclusions → `H2` Itinerary
6. `H2` Reviews → `H3` review filters
7. `H3` “Other Tours You May Like” → **`H2` individual related-tour titles**
8. Footer jumps from the last content heading to `H4`

Specific examples:
- Manali: H1 → H6 facts; duplicate Overview (H2 “Tour Overview” + H2 “🚀Tour Overview…”); related tours inverted.
- Shaktipeeth: H1 → H6 facts; H3 → H6 price heading; related tours inverted.
- Spiti: H1 → H6 facts; H2 → H4 price heading; related tours inverted.
- Shimla: H1 → H6 facts; H2 → H5 “5 Places…”; each place is H6.

### Itinerary archive (`/itinerary/`)
- **No H1**; the only content heading is an H2 post title.
- No intro, collection context, filters or itinerary card hierarchy.

### Itinerary article
- H1 title is repeated verbatim as H2.
- “Highlights” and “FAQs” appear as H3 **after** the conclusion H2.
- Comments are an H3; footer jumps to H4.
- Day headings are H2, which is acceptable, but there is no parent “Day-by-day itinerary” H2.

## 2. Why this matters

- **Screen-reader navigation:** users browse by heading list. H6 facts sound like deeply nested subsections; skipped levels make the page structure misleading.
- **SEO clarity:** search engines use headings to infer sections. H6 for price/quick facts wastes semantic importance, while duplicate Overview/title headings create ambiguity.
- **UX scanning:** users cannot quickly jump to price, itinerary, inclusions or FAQs because the hierarchy and order do not match booking intent.
- **Accessibility:** heading-order issues, empty/bare links and missing image alt text appear alongside the hierarchy problem. The local QA gate now catches these.

## 3. Recommended product-page order

### Semantic heading outline
```text
H1  Manali Tour Package from Delhi (2N/3D)
    [Quick facts as cards / <dl>, NOT headings]
    [Price summary + primary WhatsApp/Call CTA]
    [Sticky “On this page” jump links]

H2  Tour Overview
H2  Price & Package Options
H2  Places Covered
H3  Manali Town & Old Manali
H3  Solang Valley
H3  Kullu Valley / Naggar
H2  How to Reach from Delhi
H2  Hotel Categories & Stay Standards
H2  Detailed Itinerary
H3  Night 0 — Delhi to Manali
H3  Day 1 — Arrival & Local Sightseeing
H3  Day 2 — Solang Valley
H3  Day 3 — Kullu/Naggar & Return
H2  Inclusions & Exclusions
H3  What’s Included
H3  What’s Excluded
H2  Best Time to Visit
H2  Booking, Child & Cancellation Policy
H2  Frequently Asked Questions
H3  Question 1
H3  Question 2
H2  Guest Reviews
    [Rating summary + filter chips, NOT headings]
H2  Other Tours You May Like
H3  Related Tour Title 1
H3  Related Tour Title 2

Footer section labels: H2 or styled non-heading labels — never H4 without an H3 parent.
```

### Why this order converts better
1. User sees **what it is + price + CTA** immediately.
2. Overview and places answer “is this for me?”
3. Price and transit remove purchase friction before the long itinerary.
4. Itinerary is the deepest structured section with day-level H3s.
5. Policies and FAQs handle objections.
6. Reviews and related tours support the decision / upsell.

## 4. Recommended itinerary structures

### Archive: `/itinerary/`
```text
H1  Himachal Tour Itineraries
    [Short intro + filters: destination / duration / travel style]
H2  Dharamshala, McLeod Ganj & Dalhousie Itinerary
H2  Shimla & Manali Family Itinerary
H2  Spiti Valley Road-Trip Itinerary
```
- Add a 60–90 word intro.
- Use a card grid with destination, duration, best season and a descriptive “Read the 5-day itinerary →” link.
- Do not use post titles as the page’s only heading level.

### Single itinerary article
```text
H1  Dharamshala, McLeod Ganj & Dalhousie Itinerary
    [Quick summary: 5D/4N, route, best season]

H2  Trip Highlights
H2  Itinerary at a Glance
H2  Day-by-Day Itinerary
H3  Day 1 — Chandigarh to Dharamshala
H3  Day 2 — Dharamshala & McLeod Ganj
H3  Day 3 — Dharamshala to Dalhousie
H3  Day 4 — Dalhousie & Khajjiar
H3  Day 5 — Return to Chandigarh
H2  Hidden & Offbeat Places
H2  Best Time to Visit
H2  Frequently Asked Questions
H3  Question 1
H2  Conclusion (optional)
```
- Remove the duplicate H2 title.
- Move Highlights before the itinerary.
- Remove “Comments” as a heading unless a real comments section is present.
- Keep footer labels out of the article heading hierarchy.

## 5. UX improvements beyond heading tags

1. **Quick facts as a card grid / `<dl>`** — Duration, pickup, group size, meal plan and price should be scannable, not headings.
2. **Sticky jump navigation** — Overview · Price · Itinerary · Inclusions · FAQs · Reviews. Collapse into a select/drawer on mobile.
3. **Move price above long-form copy** — show starting price, pax basis and season qualifier near the hero.
4. **Itinerary timeline or accordion** — keep every day in the DOM for SEO; use `<details>` only if content remains accessible and indexed.
5. **Responsive pricing tables** — avoid horizontal overflow; add a “2 pax / 4 pax / 6 pax” toggle on mobile.
6. **Review summary first** — rating + review count + source, then filters as buttons/tabs, not headings.
7. **Related-tour cards** — product title H3 under H2 “Other Tours You May Like,” with image, duration, price and descriptive CTA.
8. **Breadcrumbs** — visible and schema-marked; helps users understand category context.
9. **Descriptive links + alt text** — replace “Read more”/empty anchors and raw filenames.
10. **Section landmarks** — wrap major sections in `<section aria-labelledby="…">` where practical.

## 6. Implementation route

### Shared theme fix (highest leverage)
- Product template: change quick-fact labels from `<h6>` to `<dt>`/`<span>`.
- Change price heading from H4/H6 to H2.
- Change “Other Tours You May Like” from H3 to H2 and related product titles from H2 to H3.
- Footer widget titles: H2 or styled non-heading labels.
- Archive template: ensure one H1; post titles H2.
- Blog single: remove duplicate title heading if the theme already renders H1.

### Content fix
- Apply the cleaned `publish/*.html` heading order to the four product drafts and category prototype.
- Rewrite the itinerary article outline as above.
- Add jump links and section IDs to product pages.

### QA gate
`python3 scripts/qa_html.py publish` now checks:
- one H1 and H1 first
- no skipped heading levels
- H6 usage
- duplicate headings
- inverted related-tour hierarchy
- repeated Overview headings

## 7. Priority

**P0:** shared template heading fixes (quick facts, price, related tours, footer, archive H1).
**P1:** reorder product sections into the conversion-first outline; add jump links.
**P2:** itinerary article/archive redesign, accordions, mobile pricing controls, richer card components.

## 8. Implementation status (2026-11-25)

- **Updated reusable templates:** `HPTT_EX_CITY_PACKAGE_TEMPLATE.md`, `HPTT_TOUR_CATEGORY_TEMPLATE.md`
- **Updated page:** `shimla-tour-package-from-delhi.html` + `publish/shimla-tour-package-from-delhi.html`
- **Tripgo patch map:** `wordpress/tripgo-heading-fix.md`
- **QA gate:** heading-order checks added to `scripts/qa_html.py`
- **Shimla result:** one H1; no skipped levels; quick facts as `<dl>`; price before places; days/places/FAQs/related tours as H3; sticky jump nav; schema synchronized
- **Live WordPress template:** not changed — Tripgo child-theme files are not present in this repo

No live changes have been made.
