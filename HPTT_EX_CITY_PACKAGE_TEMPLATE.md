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
| **Title Tag (≤60 chars)** | `{{Destination}} {{Duration}} Package from {{City}} – ₹{{FromPrice}} \| HPTT` *(No `» HPTT By Planman's Group` suffix)* |
| **Meta Description (≤155 chars)** | `{{Duration_Origin}} {{City}} to {{Destination}} tour ({{Duration_Hub}} ex-{{Hub}}). Train/flight option, hotels, MAP meals & cab. From ₹{{FromPrice}} PP. ☎ 7807959741` |
| **H1 (1 per page)** | `{{Destination}} Tour Package from {{City}} ({{Duration_Origin}})` *(No brand name in H1)* |
| **WooCommerce Hero Price** | Must match the lowest real per-person starting price in the pricing table (never show a 2-pax total as a per-adult price). |
| **Schema** | `Product` / `TouristTrip` (with `Offer`, `priceCurrency: INR`, `priceValidUntil`) + `AggregateRating` (only if ≥5 verified reviews) + `FAQPage` JSON-LD + `BreadcrumbList`. |

---

## 3. Master 14-Block Page Architecture (v2.0)

Use these exact sections in order on every ex-city package page:

1. **Hero Strip & Dual-Duration Badges**
   - Badges: `{{Duration_Origin}} ({{City}} to {{City}})` · `{{Duration_Hub}} ({{Hub}} to {{Hub}})` · `Train / Flight / Volvo Option` · `Private Cab`
   - 1-line value prop naming the night split (e.g., *2N Shimla + 3N Manali + 2N Train Transit*) + starting price with clear pax/season qualifier.
2. **Quick Facts Box (Zero Contradictions)**
   - Duration (both Origin-to-Origin & Hub-to-Hub), Pickup/Drop Hub, Group Size (must match max pax in pricing table), Min Age, Meal Plan (MAP), Transport (Sedan / SUV / Tempo Traveller), Ticket Policy (*Train/Flight/Volvo tickets can be included; fares are tentative and depend on booking dates*).
3. **Origin-Specific Overview (150–220 words)**
   - Written specifically for travelers from `{{City}}` — never copy-pasted from another city. Mention `{{City}}` naturally in the first 100 words, cover who the trip suits (families, couples, groups, seniors), and highlight HPTT's Shimla-based ground desk.
4. **Places Covered & How They're Covered (Card Grid + Internal Place Links) — *NEW in v2.0***
   - Dedicated visual block listing **every major destination/attraction** covered in the package (plus clearly badged optional add-ons).
   - Each card contains:
     - **Place Name + Coverage Badge** (e.g., `Day 2 & 3 · 2 Nights Stay`, `Day 2 · Full-Day Cab Excursion`, `Optional Add-on`)
     - **2–3 concise lines** explaining *what makes it worth visiting* AND *how it is covered on this tour* (private cab, ropeway/walk option, approx. time spent).
     - **Descriptive "Read more" link** to HPTT's verified `/destination/<slug>/` or `/traveliq/<slug>/` guide (e.g., `Read more about Shimla →`, `Explore Kufri travel guide →` — **never** bare `"Read more"`, which triggers Lighthouse SEO errors).
   - *SEO Impact:* Builds topical authority, passes internal link equity into HPTT's 41 destination pages, and surfaces missing place pages to create (e.g., `/destination/solang-valley/`).
5. **How to Reach {{Destination}} from {{City}} (Transit Table)**
   - **By Train:** Actual train numbers, names, boarding station (`{{Station_Code}}`), destination railhead (`CDG` / `UMB` / `NDLS`), frequency, and approx. journey time.
   - **By Flight / Volvo:** Origin airport (`{{Airport_Code}}`) to `IXC` / `DEL` / `KUU` or Delhi Volvo boarding points, and how flying/Volvo affects total leave days.
   - **Clear ticket disclaimer:** State explicitly that HPTT can include train/flight/Volvo tickets in the package quote, and ticket prices are tentative based on travel dates and booking-time availability.
6. **Transparent Pricing Tables (On-Season & Off-Season)**
   - Pax-wise matrix (`2 / 4 / 6 / 12 / 15 PAX` × `Budget / Deluxe / Premium` × `MAP`).
   - Do **not** hide pricing behind a `View More` toggle.
   - Footnote clarifying what the base land package covers + how tentative train/flight/Volvo tickets are added at actuals/quote time.
7. **Hotel Categories & Stay Standards**
   - Representative stay tiers (Budget / Deluxe / Premium) with location, amenities, and meal standards. *(Builds instant buyer confidence vs. OTAs.)*
8. **Day-by-Day Itinerary (`{{Duration_Origin}}`)**
   - Clean, non-duplicated days covering transit from `{{City}}` + every ground day in Himachal + return to `{{City}}`.
   - Include realistic driving times/distances (e.g., Chandigarh–Shimla 115 km / 3.5–4 hrs; Shimla–Manali 250 km / 7–8 hrs; Manali–Chandigarh 310 km / 8–9 hrs).
   - Keep tone inclusive (families, couples, groups) — mention honeymoon add-ons (candlelight dinner, cake, room decor) as *optional customizations*, not default copy.
9. **Inclusions & Exclusions (Two Clean Lists)**
   - Explicitly separate **Land Package Inclusions** vs. **Optional Train/Flight/Volvo Ticket Inclusion (tentative per booking date)**.
   - Clearly state meal plan (Breakfast + Dinner, pure veg / Jain meal support on request), vehicle rules (AC switched off on steep hills), and excluded entry/activity/Rohtang permit fees.
10. **Best Time to Visit from {{City}} (Seasonality Table)**
    - 4-row table: Winter/Snow (Dec–Feb), Spring/Summer Escape (Mar–Jun), Monsoon Advisory (Jul–Aug), Autumn/Festive (Sep–Nov — e.g., Diwali/Navratri window for Gujarat/West India travelers).
11. **Booking, Payment, Child Policy & Packing Essentials — *NEW in v2.0***
    - Compact 3-part pre-booking block that answers buyer friction before they even call:
      - **Booking & Cancellation Snapshot:** Advance token to confirm hotels/cab, balance payment schedule, and flexible date-change/cancellation note.
      - **Child & Extra-Bed Policy:** Standard age brackets (under 5 yrs complimentary sharing parents' bed; 5–10 yrs child rate; 10+ adult rate) + valid Govt. ID requirement (Aadhaar/Passport/DL).
      - **Packing & Elevation Quick Advisory:** 3-layer winter essentials (Dec–Feb), light woolens for summer evenings, sturdy shoes, and altitude note for Solang/Atal Tunnel/Rohtang.
12. **Why Book with HPTT (Local Operator Trust Block)**
    - Shimla HQ address (Khalini, Shimla), 4.8★ / 106+ Google reviews, package review count, local Himachal drivers, 24×7 Himachal Desk support, customizable stays & meals.
13. **High-Intent FAQs (5–7 Questions + `FAQPage` JSON-LD)**
    - Always include:
      1. Exact duration breakdown (Origin-to-Origin vs. Hub-to-Hub)
      2. Are train/flight/Volvo tickets included in the price? (Tentative fare explanation)
      3. Best trains, flights, or Volvo boarding points from `{{City}}`
      4. Best time for snow & weather from `{{City}}`
      5. Rohtang Pass permit rules (online quota, Tuesday closure) vs. Atal Tunnel / Sissu alternative
      6. Pure veg / Jain food & family/senior suitability
      7. Customization & cancellation / booking process
14. **Internal Linking & Conversion CTA**
    - Sticky/bottom Himachal Desk CTA (`+91 7807959741`, `+91 9882018002`, `contact@hptourtravel.com`).
    - Deliberate cross-links (descriptive anchors) to:
      - Parent hub (`/tours/shimla-manali-packages/` or `/tours/manali-packages/`)
      - Shorter/longer sibling variant from the same city (to prevent cannibalization)
      - 1–2 relevant seasonal or route TraveliQ guides.

---

## 4. Variable Sheet for Scaling to Other Cities

Fill these before drafting any new ex-city package:

```yaml
ORIGIN_CITY: ""           # e.g., Surat, Ahmedabad, Mumbai, Pune, Chennai, Kolkata, Delhi
ORIGIN_STATE: ""          # e.g., Gujarat
STATION_NAME_CODE: ""     # e.g., Surat (ST)
AIRPORT_NAME_CODE: ""     # e.g., Surat International Airport (STV)
PRIMARY_HUB: ""           # e.g., Chandigarh (CDG / IXC) or Delhi (NDLS / DEL)
DURATION_ORIGIN: ""       # e.g., 7 Nights / 8 Days (Origin to Origin by Train)
DURATION_HUB: ""          # e.g., 5 Nights / 6 Days (Chandigarh to Chandigarh / by Flight)
NIGHT_SPLIT: ""           # e.g., 2N Shimla + 3N Manali (+ 2N Train Transit)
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
- [ ] Every itinerary day is unique (no duplicated sightseeing days) and matches the stated nights/days.
- [ ] Ticket inclusion policy clearly states fares are tentative and depend on booking dates.
- [ ] Booking/child/cancellation & packing block is present and matches HPTT's current terms.
- [ ] Title ≤ 60 chars, Meta ≤ 155 chars, single H1, `FAQPage` JSON-LD validated in Google Rich Results Test.
- [ ] Sibling city URLs reviewed for cannibalization (differentiated by duration/route or 301-redirected).
