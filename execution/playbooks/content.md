# Playbook — content owner

**Your source of truth:** `../02-ISSUE-REGISTER.csv` rows where Owner role = Content or Business owner + Content.
**Your evidence:** `../HPTT_MONEY_PAGES_REWRITES.md`, `../HPTT_EX_CITY_PACKAGE_TEMPLATE.md`,
`../HPTT_TOUR_CATEGORY_TEMPLATE.md`, `../implementation/schema/`, `../publish/`.

**Content/social workstream:** you also own HPTT-022 and HPTT-023. Read `../../content/00-README.md`,
`content/00-CONTENT-STRATEGY.md`, `content/01-WEBSITE-CONTENT-PLAN.md`, then work the dated rows in
`content/02-EDITORIAL-CALENDAR.csv` and `content/03-BLOG-REFRESH-QUEUE.csv`. Apply `/content-strategy`,
`/content/blog` and `/geo-content`. Never publish a price or train/permit fact before D-01/D-02.

## Tasks you own
HPTT-006 (wrong duplicate descriptions), 013 (publish five prototypes — blocked),
015 (fact verification — shared with business owner).

## Tools and commands
- DoddleOS: `/seo-onpage`, `/seo-content-brief`, `/geo-content`, `/travel-itinerary`.
- Offline QA: `python3 scripts/qa_html.py publish`
- Rebuild: `python3 scripts/prepare_publish.py <source> <output> <canonical-url>`

## Definition of done
- Every meta description matches its page subject (Rohtang and Sangla must not describe Dharamshala).
- FAQ schema questions exactly match visible FAQ copy.
- No internal publishing/pricing notes copied from root drafts into `publish/`.
- Prices and factual claims are either verified (with a source) or explicitly left blocked.
- Kolkata keeps 0 `AggregateRating` until ≥5 genuine reviews exist.

## Blocked tasks
HPTT-013 needs D-01 (price), D-02 (facts), D-03 (redirects) and D-04 (access) signed first.

## Escalate
Any claim you cannot verify — train numbers 12925/22451/12471/12903, 12311 Netaji Express,
Kalka toy train, Rohtang permit/Tuesday closure — goes to `../03-DECISION-LOG.md` D-02. Do not
"clean up" an unverified claim into a plausible-sounding one.
