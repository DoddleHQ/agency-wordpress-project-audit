# Verification — baseline → target and how to check

**Rule:** QA moves a task to `DONE` only with evidence recorded in `05-CHANGELOG.md`.
An agent may move it to `VERIFY` but never to `DONE`.

## Baselines

Frozen in `measurement/BASELINE-2026-12.md`. Do not overwrite; add a new dated file each time.

## Verification methods by task type

| Task type | Tool / command | Baseline | Target |
|---|---|---|---|
| CTR / titles / metas (001, 006, 010) | GSC Performance export, identical 30-day windows, Query + Page dimensions | Site CTR **0.45% upper bound**; `chandigarh to shimla distance` 0.18% at pos 1.6 | CTR up on the 10 targeted queries; no regression in clicks below 468/30d |
| Mobile speed (002) | `tools.ubersuggest.pagespeed_audit` (or PageSpeed Insights field data) | Mobile lab LCP **13.6 s**, TTI 13.9 s; field LCP/FCP SLOW | LCP <2.5 s, TTI <5 s, field LCP not SLOW |
| Crawl health (004, 005, 009, 012) | `tools.ubersuggest.site_audit`, then `site_audit_status`, `site_audit_results` | Score **78**; 8,093 issues; H1 1,924; empty meta 1,893; long title 2,135; thin 1,910; 404 40; broken anchors 32 | Score ≥90; each issue count near 0; 0 hard 404s; 0 broken anchors |
| Cannibalisation (010) | `python3 scripts/dseo cannibalize <canonical-rows.json>` | 532 queries (11.1%); duplicate titles 101 | Both counts down; no contested top-5 query split across URLs |
| GEO (007, 018) | `tools.ubersuggest.brand_visibility_overview`, `brand_citations` | Visibility **0%**, 0 mentions, 0 owned citations, 5 answers | Visibility >0%; ≥1 owned citation; multi-provider data present |
| Backlinks (008) | `tools.ubersuggest.anchor_texts`, `backlinks_overview` | DA 18; 436/1,384 domains (31.6%) PBN anchors; 0 gov/edu | PBN anchor share down; ≥1 genuine editorial link acquired |
| GBP (003, 019) | GBP Performance export + public Maps listing | 795 views, 154 interactions, 118 directions, 13 calls, 23 website clicks, **0 bookings / 0 messages**, 4.8★/107 with 4 one-star reviews | Bookings >0; messages >0; all one-star reviews answered |
| Local QA | `python3 scripts/qa_html.py publish` | 5 PASS, 0 errors, 1 expected WP-only warning | Still 5 PASS after any publish edit |
| Schema | Google Rich Results Test on staged/live URL | FAQ/ItemList fragments ready; not yet deployed | Valid; no duplicate `Product`/`Offer`/`AggregateRating` |
| Redirects (004, 009) | Crawl + manual 301 check | `/traveliq/himachal-in-november/` 404 with 16 clicks | 301 to live target; no anchor points at old URL |
| Decisions (014–017, 021) | `03-DECISION-LOG.md` entry with evidence | All OPEN | All DECIDED with date, reason and consequences |

## Like-for-like comparison rules

1. Same window length and same dimensions on every GSC re-export. The 25k cap makes
   impression/CTR comparisons invalid if dimensions change.
2. Same crawl depth and domain for Ubersuggest re-runs.
3. Same device mix for PageSpeed (desktop and mobile reported separately).
4. Never compare the GBP 90-day Performance export to the Nov "last month" figure — different
   windows. Use a fresh 90-day export.
5. If a metric cannot be re-measured with the same method, mark it `[NOT AVAILABLE]` rather than
   estimating an improvement.

## Changelog requirement

Every verification must append a row to `05-CHANGELOG.md` with: date, task ID, actor, what changed
(exact URLs), before → after evidence, and the verify command output location. A DONE state
without a changelog row is invalid.
