# Social media plan — 13 weeks from 2026-12-07

**Version:** 2026-12-07 · **Frameworks:** `social-strategy`, `social-content-calendar`, `social-repurposing`, `social-analytics`, `social-compliance`
**Evidence:** `../audit-data-2026-12/dsocial-calendar-13w.json`, `dsocial-specs-*.json`
**Evidence class:** `deterministic` for the skeleton and platform specs; `advisory` for audience; `[NOT AVAILABLE]` where no export exists.

## 1. Goal, audience, capacity

- **Goal:** qualified enquiries and bookings. Social supports this via reach → site → call/WhatsApp.
- **Audience:** `[advisory]` India-based leisure travellers planning Himachal trips; families/groups;
  budget-sensitive. Source: first-party GSC query language. **No CRM segment available** —
  `doddle.tool.v1.hubspot.contacts` is not configured; do not invent one.
- **Known signal:** Instagram @hptourtravel ≈ 2.1K followers `[STALE-NOV]` — verify before using
  as a baseline. No social insights export supplied → engagement baseline **NOT AVAILABLE**.
- **Capacity:** **NOT AVAILABLE**. The skeleton below assumes ~8 posts/week. If the team cannot
  sustain that, regenerate with lower cadence rather than letting channels go dormant.

## 2. Platform mix and limits

Platform facts below come from `dsocial specs` (registry `social-specs-2026-10`), not memory.
A `null` value means *not measured*, not zero.

| Platform | Why | Caption limit | Hashtag cap / recommended | Image | Video max | Links in caption | Alt text |
|---|---|---:|---|---|---|---|---|
| **Instagram** (primary) | Known audience 2.1K; visual destinations | 2,200 | 30 / 3–5 | 1080×1350 | 180 s | **No** — use link-in-bio or Story sticker | Yes |
| Facebook | Broad/local audience, groups, link clicks | 63,206 | null / 0–2 | 1200×630 | 14,400 s | Yes | Yes |
| YouTube Shorts | Search surface + authority | 5,000 | 15 / 3 | 1080×1920 | 180 s | Yes (description) | No |
| LinkedIn | Trade credibility, agent/partner audience | 3,000 | null / 3–5 | 1200×627 | 900 s | Yes | Yes |

Aspect ratios from the registry: Instagram 4:5, 1:1, 1.91:1, 9:16; Facebook 1.91:1, 4:5, 1:1,
9:16; YouTube Shorts 9:16 only; LinkedIn 1.91:1, 1:1, 4:5, 9:16.

## 3. Four content pillars

| Pillar | Purpose | HPTT formats | Website source |
|---|---|---|---|
| **Educate** | Answer a real question | Route carousel, permit/timing explainer, "how to reach" Short | `/traveliq/*` how-to-reach guides |
| **Entertain** | Earn attention and shares | Destination Reel, behind-the-scenes road update, "what nobody tells you" | Destination pages + Oct 22 GBP post |
| **Inspire** | Create aspiration | Darshan moments, traveller results, mountain visuals | Shaktipeeth pages + UGC |
| **Convert** | Drive one action | Price-transparency post, review proof, "book 6 weeks ahead" offer | `/tour/*`, GBP reviews |

## 4. Cadence and skeleton

Generated command:

```bash
python3 scripts/dsocial calendar --start 2026-12-07 --weeks 13 \
  --platform instagram:4 --platform facebook:2 --platform youtube:1 --platform linkedin:1 \
  --pillars Educate,Entertain,Inspire,Convert --json
```

Result: **104 slots over 13 weeks** — Instagram 52, Facebook 26, LinkedIn 13, YouTube 13;
pillars: Educate 28, Entertain 26, Inspire 25, Convert 25. These are deterministic round-robin
slots, **not** optimal posting times. Timing claims require the account's own analytics.
Full filled calendar: `05-SOCIAL-CALENDAR.csv`.

## 5. Repurposing rules

One website asset → at least 5 social pieces (`social-repurposing`):

| Source | Instagram | Facebook | YouTube Short | LinkedIn |
|---|---|---|---|---|
| Shaktipeeth blog | 5-slide darshan carousel + Reel | Link post with review proof | 30 s "5 devi in 2 nights" | Document: itinerary structure |
| Route guide | Train/road comparison carousel | Link post + group discussion prompt | "Delhi → Dharamshala in 60 s" | Text post on route complexity |
| Destination page | Photo carousel + Story poll | Link + events/groups | 15 s visual hook | Short note on seasonality |
| Review/UGC | Repost with permission + alt text | Recommendation post | Testimonial clip | Case-study paragraph |

Validate every adapted caption with `python3 scripts/dsocial validate-post --platform <slug>`
and check tags with `python3 scripts/dsocial hashtags` before scheduling.

## 6. UTM and links

`utm_source={instagram|facebook|youtube|linkedin}` · `utm_medium=social` ·
`utm_campaign={pillar-slug}` · `utm_content={ED-ID or SC-ID}`.

Instagram feed captions are **not clickable** — use link-in-bio or a Story link sticker. Facebook,
YouTube and LinkedIn links work; keep the visible text short and put the link where the platform
expects it.

## 7. Measurement

| Metric | Window | Base | Tool / state |
|---|---|---|---|
| Engagement rate, saves/shares, follower growth | 30 days | — | `social-analytics`; export needed → `[NOT AVAILABLE]` |
| Caption compliance, alt text, cadence | 13 weeks | audit readiness | `dsocial audit` on a post export |
| Site sessions from social (UTM) | 30 days | — | GA4 property 290751065, no report tool → `[NOT AVAILABLE]` |
| Conversions from social | 30 days | — | GA4 key events blocked by D-04 |
| Bot/status of the plan itself | 13 weeks | 104 slots | `dsocial calendar` envelope |

A readiness audit is **not** a performance result. Do not report an audit score as engagement.

## 8. Compliance and gates

- `social-compliance`: #ad and paid-partnership labels, alt text, captions, colour contrast,
  advertising-claim rules. Every post states a claim that can be evidenced.
- **No price** until D-01 signed; **no train/permit fact** until D-02 signed.
- No stock photo presented as a customer result. UGC requires rights clearance (`social-ugc`).
- `social-crisis` owner and severity levels must be named before the first campaign.

## Unresolved questions

1. Real weekly capacity and who owns posting (need a named owner per platform).
2. Access to Instagram/Facebook/YouTube/LinkedIn insights exports for a baseline.
3. Whether to phase in at 6 posts/week instead of 8 (regenerate the skeleton if so).
4. Brand voice guide — `social-brand-voice` has not been run; never invent tone rules.
