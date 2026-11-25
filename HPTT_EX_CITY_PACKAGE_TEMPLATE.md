# HPTT Ex-City Tour Package — Master On-Page SEO & Content Architecture Template

**Purpose:** Reusable blueprint for all HPTT city-origin packages (`/tour/*-from-<city>/` and `/tour/*-ex-<city>/`) designed to outrank OTAs (MakeMyTrip) and programmatic travel portals (iManali, Getway India, Avian) by combining **accurate origin-city transit logistics** with **Shimla-based local operator E-E-A-T**.

---

## 1. Competitor Research Takeaways (Why This Architecture Wins)

From analyzing top-ranking pages for `shimla manali tour package from surat`:
- **OTAs (MakeMyTrip):** Strong on scannable night splits (`2N Shimla + 3N Manali`), per-person + total pricing, and comparison tables, but weak on real origin-city transit guidance and local ground expertise.
- **Programmatic niche sites (iManali, Getway India, Avian):** Rank in the top 10 despite thin or broken copy because they include:
  1. Clear above-the-fold tier pricing (Budget / Standard / Luxury)
  2. Explicit origin-to-destination route summary
  3. Sample hotels by tier
  4. Detailed operational FAQs (Rohtang permit quota/cost/Tuesday closure, Atal Tunnel vs. Rohtang elevation, winter layers)
  5. Strong internal links to sibling durations and cities
- **HPTT's unfair advantage:** HPTT is a **Shimla-headquartered local operator (4.8★ / 106 Google reviews)**. Adding verified origin-city train/flight options, honest duration splits (Origin-to-Origin vs. Hub-to-Hub), local food/pacing notes, and clean schema beats generic programmatic pages easily.

---

## 2. Rank Math SEO & Schema Checklist (Per Page)

| Element | Standard Formula / Rule |
|---|---|
| **Title Tag (≤60 chars)** | `{{Destination}} {{PrimaryModeDuration}} Package from {{City}} – ₹{{FromPrice}} \| HPTT` *(No `» HPTT By Planman's Group` suffix)* |
| **Meta Description (≤155 chars)** | `{{Destination}} from {{City}}: {{DirectDuration}} direct flight, {{HubDuration}} via {{Hub}} or {{RailDuration}} by train. Hotels, MAP meals & cab. ☎ 7807959741` |
| **H1 (1 per page)** | `{{Destination}} Tour Package from {{City}} ({{DurationRange}})` *(e.g., 5N/6D–7N/8D; no brand name)* |
| **WooCommerce Hero Price** | Must match the lowest real per-person starting price in the pricing table (never show a 2-pax total as a per-adult price). |
| **Schema** | `Product` / `TouristTrip` (with `Offer`, `priceCurrency: INR`, `priceValidUntil`) + `AggregateRating` (only if ≥5 verified reviews) + `FAQPage` JSON-LD + `BreadcrumbList`. |
| **Heading hierarchy** | One H1 first; quick facts are `<dl>`/cards; H2 sections; H3 days/places/FAQ questions; related product titles H3 under an H2. |

### 2.1 Canonical Heading Map

```text
H1  {{Destination}} Tour Package from {{City}} ({{DurationRange}})
    [Badges + price/CTA + quick facts as <dl> + sticky jump nav]

H2  Tour Overview
H2  Price & Hotel Categories
H2  Places Covered
H3  Place Card 1
H3  Place Card 2
H2  How to Reach from {{City}}
H2  Detailed Itinerary
H3  Night/Day 1
H3  Day 2
H2  Inclusions & Exclusions
H3  What’s Included
H3  What’s Excluded
H2  Best Time to Visit
H2  Booking, Child & Cancellation Policy
H2  Why Book with HPTT
H2  Frequently Asked Questions
H3  Question 1
H2  Guest Reviews
H2  Other Tours You May Like
H3  Related Tour 1
H3  Related Tour 2

Footer labels: H2 or styled non-heading labels — never H6/H4 without a parent.
```

**Order rule:** price appears before places/transit; itinerary is the deepest section; policies and FAQs follow; reviews and related tours close the page.

### 2.2 Duration Policy — City Pages Built on the 5N/6D Base

Every ex-city Shimla–Manali page starts from the same **5N/6D land package** (2N Shimla + 3N Manali). Add only the **total round-trip travel overhead** required by the mode:

| Mode | Base Land Package | Added Travel | City-to-City Total |
|---|---:|---:|---:|
| Direct flight to Chandigarh (IXC) | 5N/6D | +0N / +0D | **5N/6D** |
| Flight via Delhi (DEL) | 5N/6D | +1N / +1D | **6N/7D** |
| Overnight train / long-road circuit | 5N/6D | +2N / +2D | **7N/8D** |
| Exceptional long-distance route | 5N/6D | Only if genuinely required | State exact overhead |

**Rules:** the added 2N/2D is the **whole outbound + return trip**, not per direction. Show the base and total together in badges/quick facts. Do not default every city to 7N/8D when a direct flight genuinely fits 5N/6D.

---

## 3. Master Page Architecture (v2.1)

Use these exact sections in order on every ex-city package page:

1. **Hero Strip & Mode-Specific Duration Badges**
   - Badges: `5N/6D Base Land Package` · `{{DirectDuration}} Direct Flight` · `{{HubDuration}} via {{Hub}}` · `{{RailDuration}} by Train` · `Private Cab`
   - 1-line value prop naming the base night split (2N Shimla + 3N Manali) plus the mode-specific travel overhead.
2. **Quick Facts Box (Zero Contradictions)**
   - Base duration (5N/6D), mode-specific city-to-city durations, total travel overhead, pickup/drop hub, group size, min age, meal plan, transport and ticket policy.
   - State explicitly that extra travel nights are **total outbound + return**, not per direction.
3. **Origin-Specific Overview (150–220 words)**
   - Written specifically for travelers from `{{City}}` — never copy-pasted from another city. Mention `{{City}}` naturally in the first 100 words, cover who the trip suits (families, couples, groups, seniors), and highlight HPTT's Shimla-based ground desk.
4. **H2 Price & Hotel Categories**
   - Transparent pax-wise matrix (`2 / 4 / 6 / 12 / 15 PAX` × `Budget / Deluxe / Premium` × `MAP`).
   - Do **not** hide pricing behind a `View More` toggle.
   - Representative stay tiers (Budget / Deluxe / Premium) with location, amenities, and meal standards.
   - Footnote clarifying what the base land package covers + how tentative train/flight/Volvo tickets are added at actuals/quote time.
5. **H2 Places Covered & How They're Covered — H3 Cards**
   - Dedicated visual block listing **every major destination/attraction** covered in the package (plus clearly badged optional add-ons).
   - Each card contains:
     - **H3 Place Name + Coverage Badge** (e.g., `Day 2 & 3 · 2 Nights Stay`, `Day 2 · Full-Day Cab Excursion`, `Optional Add-on`)
     - **2–3 concise lines** explaining *what makes it worth visiting* AND *how it is covered on this tour* (private cab, ropeway/walk option, approx. time spent).
     - **Descriptive place-guide link** (e.g., `Read more about Shimla →`, `Explore Kufri travel guide →` — **never** bare `"Read more"`).
   - *SEO Impact:* Builds topical authority, passes internal link equity into HPTT's destination pages, and surfaces missing place pages to create.
6. **H2 How to Reach {{Destination}} from {{City}}**
   - **By Train:** Actual train numbers, names, boarding station (`{{Station_Code}}`), destination railhead (`CDG` / `UMB` / `NDLS`), frequency, and approx. journey time.
   - **By Flight / Volvo:** Origin airport (`{{Airport_Code}}`) to `IXC` / `DEL` / `KUU` or Delhi Volvo boarding points, and how flying/Volvo affects total leave days.
   - **Clear ticket disclaimer:** State explicitly that HPTT can include train/flight/Volvo tickets in the package quote, and ticket prices are tentative based on travel dates and booking-time availability.
7. **H2 Detailed Itinerary — H3 Day/Night Blocks**
   - Clean, non-duplicated days covering transit from `{{City}}` + every ground day in Himachal + return to `{{City}}`.
   - Include realistic driving times/distances (e.g., Chandigarh–Shimla 115 km / 3.5–4 hrs; Shimla–Manali 250 km / 7–8 hrs; Manali–Chandigarh 310 km / 8–9 hrs).
   - Keep tone inclusive (families, couples, groups) — mention honeymoon add-ons as *optional customizations*, not default copy.
8. **H2 Inclusions & Exclusions — H3 Lists**
   - Explicitly separate **Land Package Inclusions** vs. **Optional Train/Flight/Volvo Ticket Inclusion (tentative per booking date)**.
   - Clearly state meal plan (Breakfast + Dinner, pure veg / Jain meal support on request), vehicle rules (AC switched off on steep hills), and excluded entry/activity/Rohtang permit fees.
9. **H2 Best Time to Visit from {{City}}**
   - 4-row table: Winter/Snow (Dec–Feb), Spring/Summer Escape (Mar–Jun), Monsoon Advisory (Jul–Aug), Autumn/Festive (Sep–Nov).
10. **H2 Booking, Payment, Child Policy & Packing Essentials**
   - Compact 3-part pre-booking block:
     - **Booking & Cancellation Snapshot:** advance token, balance schedule, date-change/cancellation note.
     - **Child & Extra-Bed Policy:** under 5 / 5–10 / 10+ brackets + Govt. ID requirement.
     - **Packing & Elevation Quick Advisory:** winter layers, summer woolens, sturdy shoes, altitude note.
11. **H2 Why Book with HPTT**
   - Shimla HQ, 4.8★ / 106+ Google reviews, package review count, local drivers, 24×7 desk, customizable stays/meals.
12. **H2 Frequently Asked Questions — H3 Questions**
   - Include exact duration, ticket inclusion, best trains/flights/Volvo points, snow season, Rohtang vs Atal Tunnel, veg/Jain/senior suitability, customization/cancellation.
   - Every schema question must appear verbatim in the visible FAQ.
13. **H2 Guest Reviews**
   - Rating summary + true review count + descriptive link to the live review anchor.
   - Do not fabricate quotes; let WooCommerce render the review list.
14. **H2 Other Tours You May Like — H3 Product Cards**
   - Related product titles are H3 under this H2, never H2 under an H3.
   - Show image, duration, price and descriptive CTA.
15. **Conversion CTA & Internal Linking**
   - Sticky/bottom Himachal Desk CTA (`+91 7807959741`, `+91 9882018002`, `contact@hptourtravel.com`).
   - Link to parent hub, sibling duration/city variants and 1–2 relevant TraveliQ guides with descriptive anchors.

---

## 4. Variable Sheet for Scaling to Other Cities

Fill these before drafting any new ex-city package:

```yaml
ORIGIN_CITY: ""           # e.g., Surat, Ahmedabad, Mumbai, Pune, Chennai, Kolkata, Delhi
ORIGIN_STATE: ""          # e.g., Gujarat
STATION_NAME_CODE: ""     # e.g., Surat (ST)
AIRPORT_NAME_CODE: ""     # e.g., Surat International Airport (STV)
PRIMARY_HUB: ""           # e.g., Chandigarh (CDG / IXC) or Delhi (NDLS / DEL)
BASE_DURATION: "5N/6D"    # 2N Shimla + 3N Manali
DIRECT_DURATION: ""      # e.g., 5N/6D via direct IXC flight
HUB_DURATION: ""         # e.g., 6N/7D via Delhi
RAIL_DURATION: ""        # e.g., 7N/8D by overnight train
TRAVEL_OVERHEAD: ""      # Total outbound + return, e.g., +2N/+2D
DURATION_RANGE: ""       # e.g., 5N/6D–7N/8D
NIGHT_SPLIT: ""           # Base 2N Shimla + 3N Manali; add transit nights separately
PLACES_COVERED_CARDS:     # List of {name, day_badge, how_covered_2_3_lines, verified_hptt_url, descriptive_anchor}
  - name: ""
    day_badge: ""
    summary: ""
    url: ""
KEY_TRAINS: []            # Verified train numbers, names, frequency, duration
KEY_FLIGHTS_VOLVO: []     # Verified airport route + airlines OR Delhi Volvo boarding points
REGIONAL_PREFERENCES: ""  # e.g., Pure veg / Jain meals, Diwali/summer school holidays
STARTING_PRICE_OFF: ""    # Lowest off-season PP rate
STARTING_PRICE_ON: ""     # Lowest on-season PP rate
SIBLING_URLS: []          # Other HPTT URLs for the same city (for cross-linking/canonical checks)
```

---

## 5. Pre-Publish QA Gate (Never Skip)

- [ ] Zero mentions of any other origin city (run Ctrl+F for Ahmedabad, Delhi, Mumbai, Pune, Chennai, Kolkata).
- [ ] Hero price matches the pricing table's real starting rate (no couple total shown as per-adult).
- [ ] `Max People` in facts bar matches the highest pax tier in the pricing table.
- [ ] Every place in **Places Covered** has a 2–3 line coverage note + a verified live HPTT URL with **descriptive anchor text** (no bare `"Read more"` links).
- [ ] Duration math is explicit: 5N/6D base + total round-trip travel overhead = each advertised city-to-city duration; no accidental per-direction doubling.
- [ ] Every itinerary day is unique (no duplicated sightseeing days) and matches the stated nights/days.
- [ ] Ticket inclusion policy clearly states fares are tentative and depend on booking dates.
- [ ] Booking/child/cancellation & packing block is present and matches HPTT's current terms.
- [ ] Title ≤ 60 chars, Meta ≤ 155 chars, single H1, `FAQPage` JSON-LD validated in Google Rich Results Test.
- [ ] Sibling city URLs reviewed for cannibalization (differentiated by duration/route or 301-redirected).
