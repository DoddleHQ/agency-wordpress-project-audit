# GBP optimisation plan — prerequisite to the post plan

**Version:** 2026-12-07 · **Framework:** `local-gbp`, `local-reviews`, `seo-local`, `geo-brand-entity`
**Evidence:** `../audit-data-2026-12/gbp-initial-analysis.md`, `gbp-public-crawl.md`, audit §8
**Read this before** `06-GBP-POST-PLAN.md` — posting into an incomplete profile wastes the content.

## 1. Verified current state (2026-12-06)

| Element | State | Evidence |
|---|---|---|
| Name | HPTT by Planman's Group (+ Hindi name) | `[VERIFIED-DEC]` public listing |
| Primary category | Tour operator (only one visible) | `[VERIFIED-DEC]` |
| Address | Top Floor, Keonthal Commercial Complex, opp. Co-operative Bank, Khalini, Shimla 171002 | `[VERIFIED-DEC]` |
| Plus code / phone | 35RC+3M Shimla · 078079 59741 | `[VERIFIED-DEC]` |
| Website | https://www.hptourtravel.com/ | `[VERIFIED-DEC]` |
| Booking link | Exists → `https://www.hptourtravel.com/contact/` (not a reservation flow) | `[VERIFIED-DEC]` |
| Hours | Sun 11 AM–9 PM; Mon/Tue/Thu/Fri/Sat 9 AM–9 PM; Wed 11 AM–9 PM | `[VERIFIED-DEC]` |
| Rating / reviews | 4.8★ / 107 (5★93, 4★10, 3★0, 2★0, 1★4) | `[VERIFIED-DEC]` |
| Photos | 165 | `[VERIFIED-DEC]` |
| Posts | One owner post, Oct 22 2026 (NPD road update) | `[VERIFIED-DEC]` |
| Attributes | LGBTQ+ friendly; no wheelchair-accessible seating or toilet | `[VERIFIED-DEC]` |
| Owner engagement | "Response from the owner" visible on reviews | `[VERIFIED-DEC]` |
| Interactions (90d) | 795 views / 154 interactions: directions 118, calls 13, website 23, **messages 0, bookings 0** | `[VERIFIED-DEC]` export |

**Completeness score: NOT MEASURABLE.** Google showed "You're seeing a limited view" and a
sign-in prompt; owner-only fields are hidden. Do not invent a score out of 100.

## 2. Optimisation workstream

| # | Element | Gap / target | Action | Task | Gate | Verify |
|---|---|---|---|---|---|---|
| O-1 | Booking link | Points to `/contact/`; bookings = 0 | Replace with Reserve with Google or a direct OVABRW/WooCommerce booking URL; test one booking | HPTT-003 | D-04 | New 30-day export: bookings >0 |
| O-2 | Messaging | 0 messages; status unknown | Enable messaging + auto-reply <5 min; confirm in manager view | HPTT-003 | D-04 | Test DM gets auto-reply; messages >0 |
| O-3 | Secondary categories | Only "Tour operator" visible | Add real categories matching verified services; no keyword stuffing | HPTT-022 | service inventory | Public listing shows accurate categories |
| O-4 | Services / products | NOT AVAILABLE | Add each real service with description and price where honest | HPTT-022, 013 | **D-01** | GBP services list populated with approved prices |
| O-5 | Description | NOT AVAILABLE | Draft ≤750 chars, keywords in first 250, no stuffing; include Shimla base and pilgrimage | HPTT-022 | none | Manager view description matches approved copy |
| O-6 | Attributes | Partly known | Verify accuracy of wheelchair/LGBTQ+ flags; add only true attributes | HPTT-022 | none | Public listing reflects confirmed attributes |
| O-7 | Holiday hours | Regular hours verified; holiday hours NOT AVAILABLE | Set holiday/special hours for peak season | HPTT-022 | none | Listing shows holiday hours |
| O-8 | Reviews | 4 one-star; 107 total; ~+1 review in 19 days | Approved responses to all 1★ reviews; post-trip WhatsApp review ask; never gate by sentiment | HPTT-019 | D-04 | All 4 answered; review count trending up |
| O-9 | Photos | 165 present, recency unknown | One geotagged photo per week with alt text; cover + logo + exterior/interior | 06-GBP-POST-PLAN | none | Photo count rising weekly |
| O-10 | Posts | 1 in ~6 weeks | 1–2 per week per `06-GBP-POST-PLAN.md` | 06-GBP-POST-PLAN | D-01/D-02 | Post cadence sustained 4 weeks |
| O-11 | Q&A | NOT AVAILABLE | Seed 5–10 real questions (permits, timings, inclusions); answer within 24h | HPTT-022 | D-02 | Q&A visible with owner answers |
| O-12 | Local pack ranks | NOT AVAILABLE | Define 5 money keywords (`tour operator Shimla`, `Shimla tour package`, etc.) and check manually weekly — **never fabricate a rank** | HPTT-022 | none | Weekly rank log in `../execution/measurement/` |
| O-13 | Search terms | NOT AVAILABLE | Export from GBP manager if access granted; use to refine O-5/O-10 | HPTT-017 | D-04 | Search-terms report attached |
| O-14 | NAP / entity consistency | Address verified on GBP + site | Add `sameAs` links between site `Organization`/`LocalBusiness` schema and authoritative profiles | HPTT-007 | none | Schema validates; entity signals documented |

## 3. Order of execution

1. **Unblock** D-04 (access) — without it O-1, O-2, O-8 and O-13 cannot start.
2. **Fix conversion first** — O-1 and O-2. 76.6% of interactions are directions; zero bookings.
3. **Complete the profile** — O-3 to O-7 and O-11, once the service inventory exists.
4. **Then post** — `06-GBP-POST-PLAN.md` only after O-1/O-3/O-5 are in place.
5. **Prove it** — O-8, O-9, O-10, O-12 measured over 30 days against the frozen baseline.

## 4. Measurement

| Metric | Baseline (90d) | Target | Window |
|---|---:|---|---|
| Profile views | 795 | up | next 90d |
| Interactions | 154 | up | next 90d |
| Directions share | 76.6% | down (mix shift) | next 90d |
| Calls / website clicks | 13 / 23 | up | next 90d |
| Bookings / messages | 0 / 0 | >0 / >0 | next 30d |
| Rating / reviews | 4.8 / 107 | ≥4.8 / up | monthly |
| One-star reviews unanswered | 4 | 0 | 30d |

Use a fresh 90-day Performance export with identical dimensions; the Nov "last month" figures are
not comparable.

## 5. Gates and rules

- No price in a service or post before **D-01**; no permit/train/timing claim before **D-02**.
- No secondary category or attribute that cannot be evidenced.
- `social-compliance` applies to GBP posts and photos (claim safety, accessibility).
- Record every live GBP change in `../execution/05-CHANGELOG.md` (surface = GBP).
- Only QA can mark the related tasks DONE, with evidence.

## Unresolved questions

1. Can GBP manager access be granted, or a screenshot pack supplied (D-04)?
2. What services/categories should be added — i.e. the HPTT-022 service inventory?
3. Are the accessibility attributes accurate as displayed?
4. What are the five money keywords for local-pack tracking?
