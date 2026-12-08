#!/usr/bin/env python3
"""Build cleaned T2 tour-page prototypes in publish/.

Data comes only from the live pages, WP REST content and the WooCommerce Store
API fetched on 2026-12-09. No price, train number, rating or review count is
invented. Run:  python3 scripts/build_t2_pages.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

OUT = Path("publish")
SITE = "https://www.hptourtravel.com"
PHONES = (
    '<a href="tel:+917807959741">+91 7807959741</a> &nbsp;|&nbsp; '
    '<a href="tel:+919882018002">+91 9882018002</a> &nbsp;|&nbsp; '
    '<a href="mailto:contact@hptourtravel.com">contact@hptourtravel.com</a>'
)

CSS = """
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;line-height:1.7;color:#262626;max-width:900px;margin:0 auto;padding:24px;background:#fff}
.skip-link{position:absolute;left:-9999px;top:auto;background:#111;color:#fff;padding:10px 14px;z-index:9999}
.skip-link:focus{left:12px;top:12px}
h1{font-size:30px;line-height:1.25;margin:8px 0 10px;color:#111}
h2{font-size:22px;margin-top:34px;border-bottom:2px solid #eee;padding-bottom:6px;color:#111}
h3{font-size:18px;margin:18px 0 6px;color:#222}
.badges span{display:inline-block;background:#c0392b;color:#fff;font-size:12.5px;font-weight:600;padding:4px 12px;border-radius:20px;margin:0 6px 6px 0}
.badges span.alt{background:#1f3a5f}
.facts{background:#f7f7f9;border:1px solid #e5e5ea;border-radius:10px;padding:16px 18px;margin:18px 0;font-size:15px}
.facts dl{display:grid;grid-template-columns:minmax(130px,.55fr) 2fr;gap:8px 16px;margin:0}
.facts dt{font-weight:700;color:#111}
.facts dd{margin:0}
.toc{position:sticky;top:0;z-index:20;display:flex;gap:8px;overflow-x:auto;background:#fff;border:1px solid #e5e5ea;border-radius:10px;padding:10px 12px;margin:18px 0;box-shadow:0 4px 14px rgba(0,0,0,.06);scrollbar-width:thin}
.toc a{flex:0 0 auto;font-size:13.5px;font-weight:600;color:#1f3a5f;text-decoration:none;padding:6px 10px;border-radius:20px;background:#f4f6f9;white-space:nowrap}
.toc a:hover,.toc a:focus{background:#1f3a5f;color:#fff}
table{width:100%;border-collapse:collapse;margin:14px 0;font-size:15px}
th,td{border:1px solid #ddd;padding:9px 11px;text-align:left}
th{background:#f2f2f5;color:#111}
td a{color:#1f3a5f;font-weight:600;text-decoration:none}
td a:hover{text-decoration:underline}
.note{background:#fef6e7;border:1px solid #e8c87a;padding:12px 15px;border-radius:8px;font-size:14.5px;margin:14px 0}
.trust{background:#f1f6fb;border:1px solid #cfe0f2;border-radius:10px;padding:14px 18px;margin:18px 0;font-size:15px}
.cta{background:#111;color:#fff;padding:16px 20px;border-radius:10px;margin:22px 0}
.cta strong{font-size:18px}
.cta a{color:#ffd166;text-decoration:none;font-weight:600}
.faq-item{border-bottom:1px solid #eee;padding:10px 0}
.faq-question{font-size:17px;margin:0 0 4px;color:#111}
.places-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:16px 0}
.place-card{background:#fafafa;border:1px solid #e5e5ea;border-radius:10px;padding:14px 16px}
.place-card h3{margin:0 0 4px;font-size:17px;color:#111}
.place-meta{display:inline-block;font-size:12px;font-weight:600;color:#8e1f1f;background:#fdecec;padding:2px 8px;border-radius:12px;margin-bottom:8px}
.place-card p{margin:0 0 10px;font-size:14.5px;line-height:1.55}
.place-card a{font-size:14px;font-weight:600;color:#1f3a5f;text-decoration:none}
.place-card a:hover{text-decoration:underline}
.related-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:16px 0}
.related-card{border:1px solid #e5e5ea;border-radius:10px;padding:14px 16px;background:#fafafa}
.related-card h3{margin:0 0 6px;font-size:17px}
.related-card p{margin:0 0 10px;font-size:14.5px}
.related-card a{font-size:14px;font-weight:600;color:#1f3a5f;text-decoration:none}
.small{font-size:13.5px;color:#666}
section[id]{scroll-margin-top:78px}
@media(max-width:600px){.facts dl{grid-template-columns:1fr}.facts dd{margin-bottom:8px}.toc{top:0;border-radius:0;margin-left:-24px;margin-right:-24px;padding-left:24px;padding-right:24px}}
"""


def price_table(rows: list[tuple[str, str, str, str]], note: str = "") -> str:
    body = "".join(
        f"<tr><td>{pax}</td><td>{budget}</td><td>{deluxe}</td><td>{premium}</td><td>MAP (B+D)</td></tr>"
        for pax, budget, deluxe, premium in rows
    )
    note_html = f'\n<p class="small">{note}</p>' if note else ""
    return (
        "<table>\n<tr><th>No. of Pax</th><th>Budget</th><th>Deluxe</th><th>Premium</th><th>Meal Plan</th></tr>\n"
        + body
        + "\n</table>"
        + note_html
    )


def render(page: dict) -> str:
    slug = page["slug"]
    canonical = f"{SITE}/tour/{slug}/"
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in page["faqs"]
        ],
    }
    crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Himachal Tour Packages", "item": f"{SITE}/tours/"},
            {"@type": "ListItem", "position": 3, "name": page["h1"], "item": canonical},
        ],
    }
    badges = "".join(f'<span>{b}</span>' for b in page["badges"])
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in page["facts"])
    toc = "".join(f'<a href="#{sid}">{label}</a>' for sid, label in page["jump"])
    sections = "".join(
        f'<section id="{sid}" aria-labelledby="{sid}-title">\n<h2 id="{sid}-title">{h2}</h2>\n{body}\n</section>\n\n'
        for sid, h2, body in page["sections"]
    )
    faqs = "".join(
        f'<div class="faq-item">\n  <h3 class="faq-question">{q}</h3>\n  <p>{a}</p>\n</div>\n'
        for q, a in page["faqs"]
    )
    reviews = page.get("reviews")
    if reviews:
        review_html = (
            f'<div class="trust"><strong>{reviews["rating"]}★ from {reviews["count"]} package reviews</strong><br>'
            f'HPTT\'s Google Business Profile is rated 4.8★ across 106+ reviews. '
            f'<a href="{canonical}#reviews">Read the live package reviews →</a></div>'
        )
    else:
        review_html = (
            '<div class="trust"><strong>No verified package reviews yet.</strong><br>'
            'HPTT is rated 4.8★ across 106+ Google reviews; package reviews will appear here after genuine guest stays.</div>'
        )
    related = "".join(
        f'<div class="related-card"><h3>{h3}</h3><p>{blurb}</p><a href="{url}">{anchor} →</a></div>'
        for h3, url, blurb, anchor in page["related"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="canonical" href="{canonical}">
<title>{page['title']}</title>
<meta name="description" content="{html.escape(page['meta'], quote=True)}">
<style>{CSS}</style>

<script type="application/ld+json">
{json.dumps(faq_schema, ensure_ascii=False, indent=2)}
</script>

<script type="application/ld+json">
{json.dumps(crumb, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to tour details</a>
<main id="main-content">

<div class="badges">
{badges}
</div>

<h1>{page['h1']}</h1>
{page.get('lede', '')}

<div class="facts">
  <dl>
{facts}
  </dl>
</div>

<nav class="toc" aria-label="On this page">
{toc}
</nav>

{sections}<section id="faqs" aria-labelledby="faqs-title">
<h2 id="faqs-title">Frequently Asked Questions</h2>
{faqs}</section>

<section id="reviews" aria-labelledby="reviews-title">
<h2 id="reviews-title">Guest Reviews</h2>
{review_html}
</section>

<section id="related" aria-labelledby="related-title">
<h2 id="related-title">Other Himachal Tours You May Like</h2>
<div class="related-grid">
{related}
</div>
</section>

<div class="cta">
  <strong>{page['cta_title']}</strong><br>
  Call / WhatsApp: {PHONES}
</div>

<div class="footer-labels">
  <div>
    <strong>Himachal Tours</strong>
    <a href="{SITE}/tours/shimla-manali-packages/">Shimla Manali Tour Packages</a>
    <a href="{SITE}/tours/manali-packages/">Manali Tour Packages</a>
    <a href="{SITE}/tours/shimla-packages/">Shimla Tour Packages</a>
  </div>
  <div>
    <strong>Plan Your Trip</strong>
    <a href="{SITE}/tours/">All Himachal Tour Packages</a>
    <a href="{SITE}/destination/shimla/">Shimla Destination Guide</a>
    <a href="{SITE}/destination/manali/">Manali Destination Guide</a>
  </div>
</div>

</main>
</body>
</html>
"""


PAGES = [
    {
        "slug": "manali-trip-package-from-delhi",
        "title": "Manali 3N/4D Trip from Delhi – AC Bus & Cab | HPTT",
        "meta": "3N/4D Manali trip from Delhi by AC bus: Solang Valley, Kullu, Manikaran, Hadimba Temple. MAP hotels & local cab. From ₹5,880 PP. Call 7807959741.",
        "h1": "Manali Trip Package from Delhi (3N/4D)",
        "badges": ["3 Nights / 4 Days", "AC Bus Delhi–Manali–Delhi", "Private Local Cab", "MAP Meals"],
        "lede": "<p>An easy first Manali break from Delhi: overnight AC bus both ways, three hotel nights with breakfast and dinner, and a private cab for local sightseeing. <strong>4.4★ from 62 package reviews.</strong></p>",
        "facts": [
            ("Duration", "3 Nights / 4 Days"),
            ("Starts / Ends", "New Delhi (AC bus boarding point)"),
            ("Places Covered", "Manali, Solang Valley, Kullu, Manikaran"),
            ("Transport", "AC bus Delhi–Manali–Delhi + private local sightseeing cab"),
            ("Meal Plan", "MAP — breakfast &amp; dinner at hotel"),
            ("Group Size", "2 to 15 travelers"),
            ("Reviews", "4.4★ · 62 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("price", "Price"), ("places", "Places"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>A trip to Manali is a journey to paradise nestled in the Indian Himalayas. The town is a year-round destination: lush greenery in summer and a magical white winter during the colder months, with snow-capped peaks, pine forests and the Beas River along the way.</p><p>This 3N/4D package is built for travellers who want a short, low-fuss hill break from Delhi: AC bus travel to and from Manali is included, and a private cab handles Solang Valley, Kullu and Manikaran sightseeing once you arrive.</p>"),
            ("price", "Price & Package Options", "<p>Pax-wise per-person rates, on-season (MAP meal plan):</p>" + price_table([
                ("2 PAX", "₹16,710", "₹17,590", "₹18,050"),
                ("4 PAX", "₹12,440", "₹14,100", "₹13,350"),
                ("6 PAX", "₹9,500", "₹10,750", "₹11,850"),
                ("12 PAX", "₹5,960", "₹6,350", "₹7,150"),
                ("15 PAX", "₹5,880", "₹6,100", "₹6,400"),
            ], "Off-season rates run lower, from ₹5,000 PP (15 PAX, Budget) to ₹13,150 PP (2 PAX, Budget). Final cost depends on group size, season and hotel category.")),
            ("places", "Places Covered", "<ul><li><strong><a href=\"https://www.hptourtravel.com/destination/manali/\">Manali</a>:</strong> Hadimba Temple, Old Manali cafés, Mall Road and Van Vihar.</li><li><strong>Solang Valley:</strong> adventure activities and mountain views (activities paid directly).</li><li><strong><a href=\"https://www.hptourtravel.com/destination/kullu/\">Kullu Valley</a>:</strong> Beas River drive, shawl and handicraft shops.</li><li><strong>Manikaran:</strong> hot springs and the Gurudwara langar stop.</li></ul><p>Rohtang Pass and Solang activities are optional and subject to permits and weather.</p>"),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>3 nights hotel accommodation with breakfast &amp; dinner (MAP)</li><li>AC bus Delhi–Manali–Delhi</li><li>Private cab for local sightseeing</li><li>All applicable taxes</li></ul><h3>What's Excluded</h3><ul><li>Meals other than those mentioned</li><li>Personal expenses such as tips, telephone calls and laundry</li><li>Activities and entrance fees during sightseeing</li></ul>"),
        ],
        "faqs": [
            ("What is included in the Manali 3N/4D trip from Delhi?", "AC bus travel Delhi–Manali–Delhi, 3 nights hotel stay with breakfast and dinner (MAP), a private cab for local sightseeing, and all applicable taxes."),
            ("How much does the Manali trip cost?", "On-season rates range from ₹5,880 PP (15 PAX, Budget) to ₹16,710 PP (2 PAX, Budget). Off-season rates start at ₹5,000 PP. The final price depends on group size, season and hotel category."),
            ("Which places are covered in the package?", "Manali, Solang Valley, Kullu and Manikaran. Rohtang Pass and Solang adventure activities can be added but are subject to permits, weather and direct payment."),
            ("How do we travel from Delhi to Manali?", "Round-trip AC bus from Delhi is included in the package, with a private cab for local sightseeing in Manali. A fully private car from Delhi can be arranged on request."),
            ("Is this trip suitable for families and honeymooners?", "Yes. Manali suits family groups and couples alike; the package uses a private local cab rather than a shared sightseeing bus, so pacing can be adjusted."),
            ("What is not included in the price?", "Meals other than the included breakfast and dinner, personal expenses such as tips or laundry, and adventure activities or monument entry fees."),
        ],
        "reviews": {"rating": "4.4", "count": 62},
        "related": [
            ("Manali Tour Packages", "https://www.hptourtravel.com/tours/manali-packages/", "Compare every Manali package by duration, origin and hotel tier.", "Browse Manali tour packages"),
            ("Shimla Manali Tour Packages", "https://www.hptourtravel.com/tours/shimla-manali-packages/", "The full Himachal twin-hill circuit if you have five or more days.", "Browse Shimla Manali packages"),
            ("Shimla Tour Packages", "https://www.hptourtravel.com/tours/shimla-packages/", "Prefer the Queen of Hills? All Shimla departures in one place.", "Browse Shimla tour packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Book Your 3N/4D Manali Trip from Delhi",
    },
    {
        "slug": "manali-tour-package-from-chennai",
        "title": "Manali from Chennai by Flight or Train – 5N/6D | HPTT",
        "meta": "5N/6D Manali tour from Chennai by flight, train or bus. Chandigarh pickup, Solang Valley, Rohtang option, MAP hotels & cab. From ₹22,190 PP.",
        "h1": "Manali Tour Package from Chennai via Flight / Train (5N/6D)",
        "badges": ["5 Nights / 6 Days", "Flight / Train / Bus Option", "Chandigarh Pickup", "Private Cab & MAP"],
        "lede": "<p>Chennai to the Himalayas without the planning headache: we coordinate your flight or train to Chandigarh/Delhi, then take you by road to Manali for five nights of mountains, temples and Solang Valley. <strong>4.26★ from 53 package reviews.</strong></p>",
        "facts": [
            ("Duration", "5 Nights / 6 Days"),
            ("Starts", "Chennai (flight/train) · Chandigarh pickup for the ground tour"),
            ("Places Covered", "Manali, Solang Valley, Rohtang Pass (optional)"),
            ("Transport", "Flight/train to Chandigarh or Delhi + private cab for Manali sightseeing"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Group Size", "2 to 12 travelers"),
            ("Best Time", "March to June (per package)"),
            ("Reviews", "4.26★ · 53 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("transit", "How to reach"), ("price", "Price"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>This Manali package from Chennai can be taken by flight, train or bus, with pickup in Chennai, Delhi or Chandigarh. The ground tour is a classic 5N/6D Manali circuit: Hadimba Temple under deodar trees, Solang Valley's adventure zone and the Beas River road.</p><p>The package includes hotel stays, breakfast and dinner, private cab for Manali local sightseeing, and all applicable taxes. Flight or train tickets from Chennai can be bundled on request; fares are tentative and depend on your travel dates.</p>"),
            ("transit", "How to Reach Manali from Chennai", "<table><tr><th>Option</th><th>Route</th><th>Notes</th></tr><tr><td><strong>Flight</strong></td><td>Chennai (MAA) → Chandigarh (IXC) or Delhi (DEL) → road to Manali</td><td>Fastest; Chandigarh saves 4–5 hours of driving vs Delhi</td></tr><tr><td><strong>Train</strong></td><td>Chennai → Delhi or Chandigarh by rail → road to Manali</td><td>Budget option; check current trains on IRCTC</td></tr><tr><td><strong>Bus</strong></td><td>Chennai → Delhi/Chandigarh → Manali</td><td>Longest; fits only longer leave windows</td></tr></table><p class=\"small\">HPTT can include flight or train tickets in your quote on request. Ticket prices are tentative and depend on travel dates, class and availability.</p>"),
            ("price", "Price & Package Options", "<p>Per-person rates, on-season, MAP meal plan:</p>" + price_table([
                ("2 PAX", "₹30,930", "₹42,540", "₹48,850"),
                ("4 PAX", "₹26,520", "₹34,460", "₹40,040"),
                ("6 PAX", "₹24,150", "₹31,000", "₹35,510"),
                ("12 PAX", "₹22,190", "₹28,560", "₹33,060"),
            ], "Rates are per person on sharing basis and exclude Chennai–Chandigarh/Delhi air or rail tickets unless bundled. Final cost depends on dates, group size and hotel category.")),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>Hotel accommodation with breakfast &amp; dinner</li><li>Manali local sightseeing cab</li><li>Sightseeing and excursion as per itinerary</li><li>All applicable taxes</li></ul><h3>What's Excluded</h3><ul><li>Meals other than those mentioned</li><li>Personal expenses such as tips, telephone calls and laundry</li><li>Activities and entrance fees during sightseeing</li></ul>"),
        ],
        "faqs": [
            ("How do I get from Chennai to Manali?", "Most travellers fly Chennai to Chandigarh or Delhi, then drive to Manali; trains and buses are budget alternatives. HPTT can bundle flight or train tickets on request, with fares tentative and date-dependent."),
            ("How much does the Chennai to Manali package cost?", "On-season rates run from ₹22,190 PP (12 PAX, Budget) to ₹30,930 PP (2 PAX, Budget) for the ground package, excluding Chennai–Chandigarh/Delhi tickets unless bundled."),
            ("What is the duration of the tour?", "5 Nights / 6 Days on the ground, covering Manali, Solang Valley and an optional Rohtang Pass excursion."),
            ("Which places are covered?", "Manali, Solang Valley and Rohtang Pass (subject to permit and weather). Hadimba Temple and local markets are part of the Manali sightseeing."),
            ("What is the best time to visit Manali from Chennai?", "March to June per the package; December to February is the snowfall window if you prefer snow and cold."),
            ("Is the Rohtang Pass visit guaranteed?", "No. Rohtang is subject to online permit availability, weather and road conditions, and is closed on Tuesdays. Atal Tunnel and Sissu are the year-round alternative."),
        ],
        "reviews": {"rating": "4.26", "count": 53},
        "related": [
            ("Manali Packages from Chennai", "https://www.hptourtravel.com/tours/manali-ex-chennai/", "All Chennai-departure Manali options in one category.", "Browse Manali ex-Chennai"),
            ("Manali Tour Packages", "https://www.hptourtravel.com/tours/manali-packages/", "Compare durations and hotel tiers across Manali trips.", "Browse Manali packages"),
            ("Himachal Honeymoon Packages", "https://www.hptourtravel.com/tours/himachal-honeymoon-packages/", "Couple-friendly stays and romantic add-ons.", "Browse honeymoon packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Plan Your Chennai to Manali Trip",
    },
    {
        "slug": "manali-tour-package-from-ahmedabad-by-flight",
        "title": "Manali from Ahmedabad by Flight – 5N/6D | HPTT",
        "meta": "5N/6D Manali tour from Ahmedabad by flight. Chandigarh arrival, Solang Valley, Kasol, Manikaran & Naggar. MAP hotels & cab. From ₹17,950 PP.",
        "h1": "Manali Tour Package from Ahmedabad by Flight (5N/6D)",
        "badges": ["5 Nights / 6 Days", "Ahmedabad Flight Option", "Private Transfers", "MAP Meals"],
        "lede": "<p>Trade Ahmedabad's heat for pine-scented Manali in a short break built around flights: private airport transfers, five hotel nights, and a cab for Solang, Kullu, Manikaran and Naggar. <strong>4.26★ from 81 package reviews.</strong></p>",
        "facts": [
            ("Duration", "5 Nights / 6 Days"),
            ("Starts", "Ahmedabad (flight to Chandigarh) · private airport transfers"),
            ("Places Covered", "Manali, Solang Valley, Kasol, Kullu, Manikaran, Naggar"),
            ("Transport", "Flight + private cab for transfers and sightseeing"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Group Size", "2 to 15 travelers"),
            ("Reviews", "4.26★ · 81 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("price", "Price"), ("places", "Places"), ("day-plan", "Day plan"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>This flight-led Manali escape from Ahmedabad pairs quick transfers with a relaxed mountain pace. Manali has temples, monasteries, hilltop viewpoints, local art and adventure sports, and it works equally well for families, friends and honeymooners.</p><p>Stays are planned with Jain and vegetarian meal requests in mind, and the private cab keeps sightseeing flexible rather than fixed-bus style.</p>"),
            ("price", "Price & Package Options", "<p>Per-person rates, on-season, MAP meal plan:</p>" + price_table([
                ("2 PAX", "₹33,030", "₹44,550", "₹50,900"),
                ("4 PAX", "₹25,980", "₹31,630", "₹36,800"),
                ("6 PAX", "₹25,200", "₹26,100", "₹29,550"),
                ("12 PAX", "₹19,050", "₹22,190", "₹25,640"),
                ("15 PAX", "₹17,950", "₹21,400", "₹24,380"),
            ], "Flight tickets from Ahmedabad are quoted separately and depend on dates, airline and availability. Final package cost varies with group size and hotel category.")),
            ("places", "Places Covered", "<ul><li><strong><a href=\"https://www.hptourtravel.com/destination/manali/\">Manali</a>:</strong> Mall Road, Old Manali cafés, Hadimba Temple.</li><li><strong>Solang Valley:</strong> paragliding, zorbing and snow activities in season.</li><li><strong>Naggar Castle:</strong> Himachali art and architecture.</li><li><strong><a href=\"https://www.hptourtravel.com/destination/kullu/\">Kullu</a> &amp; Manikaran:</strong> hot springs and langar lunch.</li><li><strong>Kasol:</strong> riverside cafés and Parvati Valley views.</li></ul>"),
            ("day-plan", "Your 6-Day Manali Story", "<h3>Day 1 — Ahmedabad to Manali</h3><p>Morning flight, private transfer, and an evening at Mall Road.</p><h3>Days 2–3 — Adventure &amp; Culture</h3><p>Solang Valley, Naggar Castle art stop, and Old Manali cafés.</p><h3>Days 4–5 — Beyond the Tourist Trail</h3><p>Manikaran hot springs and langar, a Kasol bakery stop, and a riverside evening.</p><h3>Day 6 — Fly Home</h3><p>Morning souvenir stop at Himachal Emporium, noon checkout, and your flight home.</p>"),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>Hotel accommodation with breakfast &amp; dinner</li><li>Private airport transfers and sightseeing cab</li><li>Sightseeing and excursion as per itinerary</li><li>All applicable taxes</li></ul><h3>What's Excluded</h3><ul><li>Ahmedabad–Chandigarh airfare unless bundled in the quote</li><li>Meals other than those mentioned</li><li>Personal expenses and adventure activity fees</li></ul>"),
        ],
        "faqs": [
            ("How do I travel from Ahmedabad to Manali?", "Flights from Ahmedabad to Chandigarh (or Delhi) followed by a private hill transfer are the fastest option. HPTT bundles flights and the ground package in one quote on request."),
            ("How much does the Ahmedabad–Manali package cost?", "Ground package rates range from ₹17,950 PP (15 PAX, Budget) to ₹33,030 PP (2 PAX, Budget) on-season. Airfare is separate unless bundled and depends on airline, dates and availability."),
            ("What is the duration and route?", "5 Nights / 6 Days: arrival and Mall Road, Solang and Naggar days, Manikaran and Kasol, then the flight home."),
            ("Which places are covered?", "Manali, Solang Valley, Kasol, Kullu, Manikaran and Naggar Castle."),
            ("Is vegetarian or Jain food available?", "Yes, pure-vegetarian and Jain meals can be requested at the hotels; confirm at booking."),
            ("Is this suitable for families with children and seniors?", "Yes. The private cab and a short 5N/6D pace make it workable for families; discuss high-altitude stops like Solang with your doctor if seniors have health concerns."),
        ],
        "reviews": {"rating": "4.26", "count": 81},
        "related": [
            ("Shimla Manali from Ahmedabad", "https://www.hptourtravel.com/tours/shimla-manali-ex-ahmedabad/", "The classic twin-hill circuit from Gujarat.", "Browse Shimla Manali ex-Ahmedabad"),
            ("Himachal Family Tour from Ahmedabad", "https://www.hptourtravel.com/tour/himachal-family-tour-package-ex-ahmedabad/", "A longer 8N/9D family circuit across Shimla, Manali, Dharamshala and Dalhousie.", "View the 8N/9D family tour"),
            ("Manali Tour Packages", "https://www.hptourtravel.com/tours/manali-packages/", "Compare durations and hotel tiers across Manali trips.", "Browse Manali packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Book Your Ahmedabad to Manali Flight Package",
    },
    {
        "slug": "himachal-family-tour-package-ex-ahmedabad",
        "title": "Himachal Family Tour from Ahmedabad – 8N/9D | HPTT",
        "meta": "8N/9D family tour from Ahmedabad: Shimla, Kufri, Manali, Solang, Dharamshala, Dalhousie & Khajjiar. MAP hotels, Tempo cab. From ₹39,100 PP.",
        "h1": "Himachal Family Tour Package from Ahmedabad (8N/9D)",
        "badges": ["8 Nights / 9 Days", "Ahmedabad Flight Option", "Family Friendly", "MAP Meals"],
        "lede": "<p>A multi-generational Himachal circuit from Gujarat: Shimla, Kufri, Manali, Solang, Dharamshala, Dalhousie and Khajjiar in one 8N/9D loop with private Tempo/cab transport. <strong>4.54★ from 34 package reviews.</strong></p>",
        "facts": [
            ("Duration", "8 Nights / 9 Days"),
            ("Starts", "Ahmedabad (flight to Chandigarh) · Chandigarh ground pickup"),
            ("Places Covered", "Shimla Local, Kufri, Manali, Solang Valley, Dharamshala, Dalhousie, Khajjiar"),
            ("Transport", "Flight + Tempo Traveller / cab for transfers and sightseeing"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Group Size", "2 to 15 travelers"),
            ("Reviews", "4.54★ · 34 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("price", "Price"), ("places", "Places"), ("story", "The 9-day story"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>Swap Ahmedabad's vibrant chaos for Himachal magic. This 9-day family tour is designed for multi-generational bonding, with flight and transfer handling plus child-friendly pacing so you can focus on the trip itself.</p><p>Watch your kids touch their first snow in Solang Valley, share stories over steaming momos in a heritage Shimla café, and let grandparents enjoy the colonial architecture at an unhurried pace. The circuit covers the classic Himachal highlights in one loop.</p>"),
            ("price", "Price & Package Options", "<p>Per-person rates, MAP meal plan:</p>" + price_table([
                ("2 PAX", "₹59,300", "₹61,300", "₹67,940"),
                ("4 PAX", "₹48,720", "₹50,720", "₹56,040"),
                ("6 PAX", "₹43,860", "₹45,200", "₹49,280"),
                ("12 PAX", "₹39,460", "₹40,790", "₹43,990"),
                ("15 PAX", "₹39,100", "₹40,440", "₹43,640"),
            ], "Rates are per person on sharing basis. Ahmedabad–Chandigarh flights are quoted separately unless bundled. Final cost depends on dates, group size and hotel category.")),
            ("places", "Places Covered", "<ul><li><strong><a href=\"https://www.hptourtravel.com/destination/shimla/\">Shimla</a> &amp; Kufri:</strong> colonial architecture, Mall Road, Himalayan viewpoints.</li><li><strong><a href=\"https://www.hptourtravel.com/destination/manali/\">Manali</a> &amp; Solang Valley:</strong> temples, old-town cafés and snow activities.</li><li><strong>Dharamshala &amp; McLeod Ganj:</strong> Tibetan culture and mountain monasteries.</li><li><strong>Dalhousie &amp; Khajjiar:</strong> pine-shaded colonial streets and the meadow known as Mini Switzerland.</li></ul>"),
            ("story", "Your 9-Day Himachal Story", "<h3>Shimla (Days 1–3)</h3><p>Viceregal Lodge, Mall Road and The Ridge, with the Himalayan viewpoints around Kufri. The toy train connection to Kalka is a heritage highlight if it fits your schedule.</p><h3>Manali (Days 4–6)</h3><p>Solang Valley snow and adventure zones, Hadimba Temple and Old Manali cafés at a family-friendly pace.</p><h3>Dharamshala, Dalhousie &amp; Khajjiar</h3><p>The Tibetan quarter of McLeod Ganj, followed by the colonial hill charm of Dalhousie and the Khajjiar meadow.</p><h3>Return</h3><p>Drop at Chandigarh for your flight back to Ahmedabad.</p>"),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>Hotel accommodation with breakfast &amp; dinner</li><li>Cab / Tempo Traveller transportation</li><li>Sightseeing and excursion as per itinerary</li></ul><h3>What's Excluded</h3><ul><li>Meals other than those mentioned</li><li>Personal expenses such as tips, telephone calls and laundry</li><li>Activities and entrance fees during sightseeing</li><li>Contingencies and accidental insurance</li></ul>"),
        ],
        "faqs": [
            ("What is the duration of the Himachal family tour from Ahmedabad?", "8 Nights / 9 Days, covering Shimla, Kufri, Manali, Solang Valley, Dharamshala, Dalhousie and Khajjiar."),
            ("How much does the family tour cost?", "Rates range from ₹39,100 PP (15 PAX, Budget) to ₹59,300 PP (2 PAX, Budget). Flights from Ahmedabad are separate unless bundled, and final cost depends on dates and hotel category."),
            ("Is the flight from Ahmedabad included?", "Ahmedabad–Chandigarh flights can be included in your quote on request; the ground package rates shown exclude airfare unless bundled."),
            ("Which places are covered?", "Shimla Local, Kufri, Manali, Solang Valley, Dharamshala, Dalhousie and Khajjiar."),
            ("Is this tour suitable for children and elderly family members?", "Yes. It is designed for multi-generational families; the private vehicle lets you adjust pacing, and hotel categories can be upgraded for comfort."),
            ("Are vegetarian and Jain meals available?", "Pure-vegetarian and Jain options can be requested when booking; Gujarati meal preferences can also be noted for the hotels."),
        ],
        "reviews": {"rating": "4.54", "count": 34},
        "related": [
            ("Shimla Manali from Ahmedabad", "https://www.hptourtravel.com/tours/shimla-manali-ex-ahmedabad/", "The classic twin-hill circuit from Gujarat.", "Browse Shimla Manali ex-Ahmedabad"),
            ("Manali from Ahmedabad by Flight", "https://www.hptourtravel.com/tour/manali-tour-package-from-ahmedabad-by-flight/", "A shorter 5N/6D Manali-only escape by flight.", "View the 5N/6D Manali flight package"),
            ("Dharamshala Packages", "https://www.hptourtravel.com/tours/dharamshala-packages/", "More Tibetan-culture and Kangra Valley circuits.", "Browse Dharamshala packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Plan Your Family Himachal Tour from Ahmedabad",
    },
    {
        "slug": "shimla-manali-train-tour-package-ex-mumbai",
        "title": "Shimla Manali from Mumbai by Train – 8N/9D | HPTT",
        "meta": "8N/9D Shimla Manali tour from Mumbai by train. Shimla, Kufri, Kullu, Manali & Solang. MAP hotels, cab & taxes. From ₹19,130 PP. Call 7807959741.",
        "h1": "Shimla Manali Tour Package from Mumbai by Train (8N/9D)",
        "badges": ["8 Nights / 9 Days", "Ex-Mumbai by Train", "Private Cab on Ground", "MAP Meals"],
        "lede": "<p>The long-haul classic from Mumbai: an overnight train to Chandigarh, then a private-cab circuit through Shimla, Kufri, Kullu, Manali and Solang Valley. <strong>4.37★ from 21 package reviews.</strong></p>",
        "facts": [
            ("Duration", "8 Nights / 9 Days"),
            ("Starts", "Mumbai (Ex-Mumbai, by train)"),
            ("Places Covered", "Shimla, Kufri, Manali, Kullu, Solang Valley"),
            ("Transport", "Train Mumbai–Chandigarh + cab (Chandigarh–Shimla, Manali–Chandigarh)"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Group Size", "2 to 15 travelers"),
            ("Reviews", "4.37★ · 21 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("transit", "How to reach"), ("price", "Price"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>From the bustle of Mumbai to the quiet of the Himalayan foothills: this package is a full 8N/9D Himachal introduction with Shimla's colonial charm, Kufri's viewpoints, the Beas Valley drive to Manali, and a dedicated Solang Valley day.</p><p>You travel overnight by train to Chandigarh and are then driven by private cab for the mountain legs. Hotels, breakfast and dinner, and all applicable taxes are included."),
            ("transit", "How to Reach from Mumbai", "<p>Overnight train from Mumbai to Chandigarh (exact trains, days and timings to be checked on IRCTC for your dates). From Chandigarh, a private cab covers the drive to Shimla (about 3.5–4 hrs) and the return leg from Manali to Chandigarh (about 8–9 hrs). Flight to Chandigarh is a faster alternative on request.</p><p class=\"small\">Train or flight tickets can be included in your package quote on request; fares are tentative and depend on travel dates, class and availability.</p>"),
            ("price", "Price & Package Options", "<p>Per-person rates, on-season, MAP meal plan:</p>" + price_table([
                ("2 PAX", "₹39,320", "₹43,970", "₹47,970"),
                ("4 PAX", "₹28,750", "₹30,750", "₹36,100"),
                ("6 PAX", "₹23,890", "₹25,220", "₹29,300"),
                ("12 PAX", "₹20,360", "₹22,580", "₹26,660"),
                ("15 PAX", "₹19,130", "₹21,170", "₹25,100"),
            ], "Rates are per person on sharing basis for the Ex-Mumbai package. Train tickets are finalized at actuals on your booking date and are not part of the land rates unless bundled.")),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>Hotel accommodation with breakfast &amp; dinner</li><li>Cab for Chandigarh–Shimla and Manali–Chandigarh</li><li>Sightseeing and excursion as per itinerary</li><li>All applicable taxes</li></ul><h3>What's Excluded</h3><ul><li>Meals other than those mentioned</li><li>Personal expenses such as tips, telephone calls and laundry</li><li>Activities and entrance fees during sightseeing</li></ul>"),
        ],
        "faqs": [
            ("What is the duration of the Mumbai package?", "8 Nights / 9 Days as listed for this Ex-Mumbai package, including overnight train travel and the Shimla–Manali ground circuit."),
            ("How much does it cost?", "On-season rates run from ₹19,130 PP (15 PAX, Budget) to ₹39,320 PP (2 PAX, Budget). Train fares are quoted at actuals unless bundled."),
            ("Which places are covered?", "Shimla, Kufri, Manali, Kullu and Solang Valley."),
            ("Are Mumbai–Chandigarh train tickets included?", "Train tickets can be included in your quote on request. Fares are tentative and depend on travel dates, class and availability, so confirm the exact inclusion in your written quote."),
            ("What is included in the package?", "Hotel accommodation with breakfast and dinner, cab for Chandigarh–Shimla and Manali–Chandigarh, sightseeing per itinerary, and applicable taxes."),
            ("Can we fly from Mumbai instead?", "Yes, a flight to Chandigarh can replace the train leg on request; it shortens travel time but changes the price."),
        ],
        "reviews": {"rating": "4.37", "count": 21},
        "related": [
            ("Shimla Manali from Mumbai", "https://www.hptourtravel.com/tours/shimla-manali-ex-mumbai/", "All Mumbai-departure Shimla Manali options.", "Browse Shimla Manali ex-Mumbai"),
            ("Manali Packages from Mumbai", "https://www.hptourtravel.com/tours/manali-tour-packages-ex-mumbai/", "Manali-only trips and flights from Mumbai.", "Browse Manali ex-Mumbai"),
            ("Shimla Manali Tour Packages", "https://www.hptourtravel.com/tours/shimla-manali-packages/", "Compare every Shimla Manali duration and tier.", "Browse all Shimla Manali packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Get Your Ex-Mumbai Shimla Manali Quote",
    },
    {
        "slug": "12-jyotirlinga-tour-package",
        "title": "12 Jyotirlinga Tour Package – 18N/19D from Chandigarh | HPTT",
        "meta": "12 Jyotirlinga darshan from Chandigarh in 18N/19D. Hotels, MAP meals, cab & sightseeing. From ₹1,05,000 PP. Call 7807959741.",
        "h1": "12 Jyotirlinga Tour Package (18N/19D)",
        "badges": ["18 Nights / 19 Days", "Starts Chandigarh", "All 12 Jyotirlingas", "MAP Meals"],
        "lede": "<p>The complete Shiva pilgrimage in one 18N/19D circuit from Chandigarh, crossing India to all twelve Jyotirlingas. <strong>4.6★ from 14 package reviews.</strong></p>",
        "facts": [
            ("Duration", "18 Nights / 19 Days"),
            ("Starts", "Chandigarh"),
            ("Coverage", "All 12 Jyotirlingas across 8 states"),
            ("Included", "Hotel accommodation with breakfast &amp; dinner · cab transportation · sightseeing as per itinerary · all applicable taxes"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Reviews", "4.6★ · 14 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("jyotirlingas", "The 12 shrines"), ("price", "Price"), ("inclusions", "Inclusions"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>Embark on a sacred journey like no other with the spiritually enriching 12 Jyotirlinga Tour, a pilgrimage that takes devotees to the holiest shrines of Lord Shiva scattered across the length and breadth of India. Each Jyotirlinga carries its own legends, making the yatra a profound experience of faith, devotion and cultural exploration.</p><p>The tour starts and ends in Chandigarh and runs for 18 nights / 19 days, with hotels, breakfast and dinner, cab transportation, sightseeing per itinerary and applicable taxes included.</p>"),
            ("jyotirlingas", "The 12 Jyotirlingas Covered", "<ol><li><strong>Somnath</strong> — Gujarat, on the Arabian Sea coast</li><li><strong>Mallikarjuna</strong> — Srisailam, Andhra Pradesh</li><li><strong>Mahakaleshwar</strong> — Ujjain, Madhya Pradesh</li><li><strong>Omkareshwar</strong> — Narmada island, Madhya Pradesh</li><li><strong>Kedarnath</strong> — Uttarakhand Himalayas</li><li><strong>Bhimashankar</strong> — Maharashtra</li><li><strong>Kashi Vishwanath</strong> — Varanasi, Uttar Pradesh</li><li><strong>Trimbakeshwar</strong> — Nashik, Maharashtra</li><li><strong>Vaidyanath</strong> — Deoghar, Jharkhand</li><li><strong>Nageshwar</strong> — near Dwarka, Gujarat</li><li><strong>Ramanathaswamy</strong> — Rameswaram, Tamil Nadu</li><li><strong>Grishneshwar</strong> — Ellora, Maharashtra</li></ol><p class=\"small\">Order and routing may vary with the travel dates; the final route is confirmed in your written itinerary.</p>"),
            ("price", "Price & Package Options", "<p>The live catalogue price for this 19-day yatra is <strong>₹1,05,000 per person</strong> (regular ₹1,06,000). Pax-wise rates for 2 to 15 travellers are quoted on request based on your travel dates, vehicle and hotel category.</p><p class=\"small\">Prices are per person on sharing basis and exclude meals other than MAP, personal expenses, and activities or entrance fees.</p>"),
            ("inclusions", "Inclusions &amp; Exclusions", "<h3>What's Included</h3><ul><li>Hotel accommodation with breakfast &amp; dinner</li><li>Cab transportation</li><li>Sightseeing and excursion as per itinerary</li><li>All applicable taxes</li></ul><h3>What's Excluded</h3><ul><li>Meals other than those mentioned in the package</li><li>Personal expenses such as tips, telephone calls and laundry</li><li>Activities and entrance fees during sightseeing</li></ul>"),
        ],
        "faqs": [
            ("How long is the 12 Jyotirlinga tour?", "18 Nights / 19 Days, starting and ending in Chandigarh."),
            ("Where does the tour start?", "Chandigarh. Pickup and drop are coordinated there, with flights or trains to Chandigarh arranged on request."),
            ("How much does the 12 Jyotirlinga package cost?", "The live catalogue price is ₹1,05,000 per person (regular ₹1,06,000). Pax-wise rates depend on dates, vehicle and hotel category and are quoted on request."),
            ("Can I do the 12 Jyotirlinga tour by bus?", "The package lists cab transportation. If you specifically want a bus or tempo traveller, ask the Himachal Desk for available vehicle options and pricing."),
            ("Which Jyotirlingas are covered?", "All twelve: Somnath, Mallikarjuna, Mahakaleshwar, Omkareshwar, Kedarnath, Bhimashankar, Kashi Vishwanath, Trimbakeshwar, Vaidyanath, Nageshwar, Rameshwaram and Grishneshwar."),
            ("What is included in the price?", "Hotel accommodation with breakfast and dinner, cab transportation, sightseeing as per itinerary, and all applicable taxes. Entrance fees and personal expenses are extra."),
        ],
        "reviews": {"rating": "4.6", "count": 14},
        "related": [
            ("Himachal Religious Tour Packages", "https://www.hptourtravel.com/himachal/himachal-religious-tour-packages/", "Shaktipeeth, Manimahesh and other pilgrimage circuits.", "Browse religious tours"),
            ("5 Shaktipeeth Tour Package", "https://www.hptourtravel.com/tour/5-shaktipeeth-tour-package/", "A shorter Devi-darshan circuit if 19 days is too long.", "View the 5 Shaktipeeth tour"),
            ("Shimla Manali Tour Packages", "https://www.hptourtravel.com/tours/shimla-manali-packages/", "Combine the yatra with a hill-station break.", "Browse Shimla Manali packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Plan Your 12 Jyotirlinga Yatra",
    },
    {
        "slug": "dharamshala-dalhousie-tour-package",
        "title": "Dharamshala Dalhousie 4N/5D from Delhi – ₹8,630 | HPTT",
        "meta": "4N/5D Dharamshala, McLeod Ganj, Dalhousie & Khajjiar from Delhi. Hotels, MAP meals & cab. From ₹8,630 PP. Call 7807959741.",
        "h1": "Dharamshala & Dalhousie Tour Package from Delhi (4N/5D)",
        "badges": ["4 Nights / 5 Days", "Ex-Delhi", "Dharamshala · Mcleodganj · Khajjiar", "MAP Meals"],
        "lede": "<p>Tibetan spirituality in McLeod Ganj paired with the pine-shaded colonial charm of Dalhousie and Khajjiar. <strong>4.35★ from 110 package reviews.</strong></p>",
        "facts": [
            ("Duration", "4N/5D in the hills · 5N/6D Delhi-to-Delhi including overnight transit"),
            ("Starts", "Delhi NCR (overnight Volvo or train)"),
            ("Drop", "Pathankot Railway Station or Gaggal Airport (Dharamshala)"),
            ("Places Covered", "Dharamshala, McLeod Ganj, Dalhousie, Khajjiar"),
            ("Min Age", "2 years"),
            ("Meal Plan", "MAP — breakfast &amp; dinner"),
            ("Reviews", "4.35★ · 110 package reviews"),
        ],
        "jump": [("overview", "Overview"), ("transit", "How to reach"), ("price", "Price"), ("hotels", "Hotels"), ("best-time", "Best time"), ("faqs", "FAQs"), ("reviews", "Reviews")],
        "sections": [
            ("overview", "Tour Overview", "<p>Crafted for travelers starting from Delhi NCR, this 4N/5D Dharamshala &amp; Dalhousie package pairs the Tibetan spirituality of McLeod Ganj with the pine-shaded colonial charm of Dalhousie and Khajjiar, “Mini Switzerland of India”. Leaving Delhi in the evening by overnight AC Volvo or train lets you wake up in the Kangra Valley and use your days in the hills.</p><p>Designed for families, couples and groups (minimum age 2), the route flows from Dharamshala &amp; McLeod Ganj (2 nights) across a scenic ~118 km mountain drive to Dalhousie &amp; Khajjiar (2 nights), finishing with a drop at Pathankot Railway Station or Gaggal Airport. Every trip includes vetted hillside stays, experienced local mountain drivers and 24×7 ground support."),
            ("transit", "How to Reach Dharamshala &amp; Dalhousie from Delhi", "<h3>Option A: Overnight AC Volvo (most popular)</h3><p>Delhi (ISBT Kashmiri Gate / Majnu Ka Tila) → Ambala → Una → Kangra → Dharamshala. About 480–495 km, 10–12 hrs overnight, departing 7:00–10:30 PM and arriving 6:30–8:30 AM.</p><h3>Option B: Train to Pathankot + private cab</h3><p>Daily trains run from New Delhi / Old Delhi to Pathankot (PTKC / PTK), about 4–6 hrs from Chandigarh by road onwards. Check current train numbers and timings on IRCTC; a cab from Pathankot takes 2.5–3 hrs to Dharamshala or Dalhousie.</p><h3>Option C: Flight to Kangra / Dharamshala (DHM)</h3><p>Flights from Delhi to Gaggal Airport take roughly 1h 20m–1h 30m, followed by a 30–40 min cab to Dharamshala.</p><p class=\"small\">HPTT can bundle Volvo, train or flight tickets in your quote; fares are tentative and depend on travel dates and availability.</p>"),
            ("price", "Price & Package Options", "<p>Per-person rates, MAP plan:</p>" + price_table([
                ("2 PAX", "₹21,280", "₹23,750", "₹27,220"),
                ("4 PAX", "₹16,140", "₹17,150", "₹19,870"),
                ("6 PAX", "₹13,760", "₹14,420", "₹18,830"),
                ("12 PAX", "₹8,860", "₹8,940", "₹10,540"),
                ("15 PAX", "₹8,630", "₹9,290", "₹10,890"),
            ], "Rates cover the 4N/5D land package, MAP meals and private intercity/local sightseeing per adult on twin/triple sharing. Peak-season surcharges and optional Volvo/train/flight tickets are quoted before confirmation.")),
            ("hotels", "Accommodation Categories", "<table><tr><th>Category</th><th>Nights</th><th>Stay Experience</th></tr><tr><td><strong>Budget (2★)</strong></td><td>2N Dharamshala + 2N Dalhousie</td><td>Clean standard rooms, hot water, warm bedding, home-style MAP dining near the market.</td></tr><tr><td><strong>Deluxe (3★)</strong></td><td>2N + 2N</td><td>Valley-view or hillside properties near McLeod Ganj / Mall Road / Gandhi Chowk with multi-cuisine dining and heating options.</td></tr><tr><td><strong>Premium (4★ / boutique)</strong></td><td>2N + 2N</td><td>Upscale resorts or heritage-style retreats with Dhauladhar views and curated dining.</td></tr></table><p class=\"small\">Specific properties are shared at booking based on live availability.</p>"),
            ("best-time", "Best Time to Visit from Delhi", "<table><tr><th>Season</th><th>Months</th><th>Temp.</th><th>Why travel from Delhi</th></tr><tr><td><strong>Winter / Snow</strong></td><td>Dec – Feb</td><td>0°C – 14°C</td><td>Snow around Dainkund, Kalatop, Khajjiar and upper McLeod Ganj; pack heavy woollens.</td></tr><tr><td><strong>Spring / Summer</strong></td><td>Mar – Jun</td><td>14°C – 27°C</td><td>Pleasant escape from NCR heat; ideal for families and Khajjiar walks.</td></tr><tr><td><strong>Monsoon</strong></td><td>Jul – Aug</td><td>15°C – 23°C</td><td>Lush valleys and waterfalls, with occasional road delays.</td></tr><tr><td><strong>Autumn / Festive</strong></td><td>Sep – Nov</td><td>10°C – 21°C</td><td>Clear views, fewer crowds, crisp Dussehra/Diwali weather.</td></tr></table>"),
        ],
        "faqs": [
            ("How long is the Dharamshala Dalhousie tour from Delhi?", "4 Nights / 5 Days in the hills, or 5 Nights / 6 Days Delhi-to-Delhi when you include the overnight Volvo/train transit."),
            ("How much does the package cost?", "Current rates range from ₹8,630 PP (15 PAX, Budget) to ₹27,220 PP (2 PAX, Premium) on MAP plan. Peak-season surcharges may apply."),
            ("How do we reach Dharamshala from Delhi?", "Overnight AC Volvo is the most popular option, with daily trains to Pathankot plus a private cab, or a short flight to Gaggal Airport (DHM)."),
            ("Which places are covered?", "Dharamshala, McLeod Ganj, Dalhousie and Khajjiar, with 2 nights in each stay area."),
            ("Is the tour suitable for families with young kids?", "Yes. The package is designed for families, couples and groups, with a minimum age of 2 years and private vehicles for sightseeing."),
            ("What is not included?", "Volvo, train or flight tickets unless bundled, peak-season surcharges, personal expenses, and activities or entry fees."),
        ],
        "reviews": {"rating": "4.35", "count": 110},
        "related": [
            ("Dharamshala Packages", "https://www.hptourtravel.com/tours/dharamshala-packages/", "More Kangra Valley and Tibetan-culture circuits.", "Browse Dharamshala packages"),
            ("Dalhousie Packages", "https://www.hptourtravel.com/tours/dalhousie-packages/", "Colonial hill stays and Khajjiar meadow trips.", "Browse Dalhousie packages"),
            ("Shimla Manali Tour Packages", "https://www.hptourtravel.com/tours/shimla-manali-packages/", "Add the Shimla–Manali circuit to the same trip.", "Browse Shimla Manali packages"),
            ("All Himachal Tours", "https://www.hptourtravel.com/tours/", "The complete HPTT catalogue from every departure city.", "Browse all Himachal tours"),
        ],
        "cta_title": "Book Your Dharamshala & Dalhousie Tour",
    },
]


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for page in PAGES:
        target = OUT / f"{page['slug']}.html"
        target.write_text(render(page), encoding="utf-8")
        print("wrote", target)
