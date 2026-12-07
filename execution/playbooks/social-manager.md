# Playbook — social manager

**Your tasks:** HPTT-024 (104-slot calendar) and HPTT-025 (GA4/UTM measurement, shared with Developer).
**Your documents:** `../../content/00-README.md`, `content/04-SOCIAL-MEDIA-PLAN.md`,
`content/05-SOCIAL-CALENDAR.csv`, `content/06-GBP-POST-PLAN.md`.

## Before you start
1. Confirm a named owner per platform and real weekly capacity. If capacity is lower than the
   skeleton's 8 posts/week, regenerate `dsocial calendar` with lower cadence — don't let channels die.
2. Supply an insights export (or grant access) so `social-analytics` / `dsocial audit` can baseline.
3. Check D-01 (price) and D-02 (facts) — no price, train number or permit claim before sign-off.

## Tools
- `python3 scripts/dsocial calendar|specs|validate-post|hashtags|audit|report`
- Skills: `/social-strategy`, `/social-content-calendar`, `/social-repurposing`,
  `/social-captions`, `/social-hooks`, `/social-hashtags`, `/social-analytics`,
  `/social-compliance`, `/community-manager`.
- Agents: `social-strategist`, `content-producer`, `platform-specialist`, `community-manager`.

## Definition of done
- Every SC-ID in `content/05-SOCIAL-CALENDAR.csv` is filled and published or explicitly deferred.
- Every caption passes `dsocial validate-post` for its platform; hashtags within the registry cap.
- UTM convention applied (`utm_source`, `utm_medium=social`, `utm_campaign={pillar}`,
  `utm_content={SC-ID}`). Instagram feed captions use link-in-bio or Story sticker, not a caption link.
- A 13-week post export is supplied for `dsocial audit` / `report`.
- No unsupported claim, no unlicensed UGC, no price/fact before its gate.

## Blocked tasks
HPTT-024 is `BLOCKED (capacity + insights)`; HPTT-025 is `BLOCKED (D-04)`. Do not work around
either with invented audience numbers or unauthorised accounts.

## Escalate
Crisis/backlash → `social-crisis` severity levels and owner. Review responses → `local-reviews`
and HPTT-019. Any claim you cannot evidence → `../03-DECISION-LOG.md`.
