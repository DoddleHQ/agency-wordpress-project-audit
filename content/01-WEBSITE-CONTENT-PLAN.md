# Website content plan — products, services, categories, blog

**Version:** 2026-12-07 · **Evidence:** audit §§5, 6; `HPTT_TOUR_CORPUS_PLAN.md`; Ubersuggest crawl
**Rule:** fix templates and existing pages before creating new ones. See `execution/02-ISSUE-REGISTER.csv`.

## 1. Inventory by page type

| Type | Count | Source | State |
|---|---:|---|---|
| Tour products `/tour/*` | 147 | `[STALE-NOV]` product sitemap | 10 <1,200 words; 112/147 stale `lastmod`; 90 boilerplate titles |
| Tour categories `/tours/*` | 35 | `[STALE-NOV]` | `/tours/*` vs legacy `/trips/*` split; D-03 pending |
| Blog posts `/traveliq/*` and legacy `/travel/*` | 245 | `[STALE-NOV]` | Many dated 2022–23; 17 legacy URLs are 404; seasonal set is the traffic engine |
| Destinations `/destination/*` | 41 | `[STALE-NOV]` | Thin content and missing H1/metas concentrated here |
| Other archives `/locations/`, `/discuss/`, `/itinerary/`, `/faqs/`, `/activities/` | not counted | crawl | 1,924 missing H1 / 1,893 empty metas / 2,135 long titles across templates |
| **Services pages** | **NOT AVAILABLE** | — | No verified `/services/*` inventory exists. Confirm what HPTT actually sells (custom planning, airport transfers, permits, pilgrimage add-ons) before creating pages. |

## 2. Page-type plan

| Page type | Goal | CTA | Internal links | Current defect | Action | Task |
|---|---|---|---|---|---|---|
| Product `/tour/*` | BOFU conversion | Call / WhatsApp / enquiry | From category, related products, 3–5 supporting blog posts | 101 duplicate titles, 41 duplicate metas, 0/147 FAQ schema (Nov), price conflicts | Fix titles/metas per GSC query; add FAQPage fragments after sign-off; defend high-CTR pages | 001, 006, 010, 013 |
| Category `/tours/*` | BOFU comparison | "View package" | Hub → pillar products; breadcrumb | `/trips/*` split; archive settings unset | Apply archive settings; preserve `/trips/manali/` ranking | 012, 016 |
| Destination `/destination/*` | TOFU discovery | "See tours in [place]" → product | 2–4 relevant products; to `/traveliq/*` guide | Thin pages, no H1, empty meta, wrong duplicate descriptions | Expand top destinations; noindex/prune the rest; fix templates | 005, 006 |
| Blog `/traveliq/*` | TOFU → MOFU | Read guide → itinerary/product | 1 primary product link + 2 related posts | Seasonal posts stale; 17 legacy `/travel/*` URLs 404 | Refresh 2026 dates and prices; 301 dead URLs; add product links | 004, 009, 023 |
| How-to-reach guides | MOFU | WhatsApp for itinerary help | Route guide → relevant ex-city product | 7,675 imp at 0.18% CTR on `chandigarh to shimla distance` | Answer-first titles/metas + explicit journey facts + FAQ | 001 |
| Q&A `/discuss/*` | MOFU proof | Enquiry | To the matched product/guide | `-2` duplicate URLs cannibalising | Consolidate; canonical where needed | 010 |
| Services pages | BOFU trust | Call / WhatsApp | From contact + GBP | **NOT AVAILABLE** — inventory needed | Confirm offering, then create a `/services/` hub with one page per real service | 022 |

## 3. Linking rules

1. Every pillar product receives links from the category hub, homepage/header-footer, and 3–5
   supporting blog posts (`HPTT_TOUR_CORPUS_PLAN.md`).
2. Every blog post links to **one** primary product and **two** related posts — no orphan content.
3. Destination pages link to the products available there; never to a 404.
4. GBP "booking link" must point to a reservation flow, not `/contact/` (HPTT-003).
5. Use descriptive anchors; no "click here". Broken anchors currently: 32 (HPTT-009).

## 4. Publishing gates

- **Price gate:** D-01 must be signed before any page states a price.
- **Fact gate:** D-02 before any train number, timing or permit wording.
- **Redirect gate:** D-03 before any `/trips/*` or junk-SKU change.
- **Review gate:** Kolkata page has 0 reviews — no `AggregateRating` until ≥5 genuine reviews.
- **Quality gate:** `python3 scripts/qa_html.py publish` must pass before a prototype ships.

## 5. Sequence

1. **Weeks 1–2:** template fixes (H1/meta/title/thin), wrong descriptions, 404/anchor cleanup,
   CTR rewrites for the 10 queries, GBP booking link.
2. **Weeks 3–4:** seasonal blog refresh (see `03-BLOG-REFRESH-QUEUE.csv`), interlinking pass,
   duplicate title/cannibalisation consolidation, Shaktipeeth investigation.
3. **Weeks 5–13:** two new/updated pieces per week from `02-EDITORIAL-CALENDAR.csv`, each with a
   distribution plan in `content/04-SOCIAL-MEDIA-PLAN.md`, re-measured monthly.

## Unresolved questions

1. What services does HPTT actually sell, and are there existing service pages?
2. Who owns blog writing, editing and publishing, and what is the real weekly capacity?
3. Should thin destination pages be expanded or noindexed? Needs a page-level decision.
