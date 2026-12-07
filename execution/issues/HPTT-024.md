# HPTT-024 — Execute the social plan and 104-slot calendar

- **Epic:** E8 · **Priority:** P1 · **Owner:** Social manager · **Effort:** L · **State:** BLOCKED (capacity + insights)
- **Depends on:** HPTT-022 · **Blocked by:** unconfirmed weekly capacity and no insights export
- **Evidence:** `deterministic` skeleton, `advisory` audience
- **Source:** `../../content/04-SOCIAL-MEDIA-PLAN.md`, `content/05-SOCIAL-CALENDAR.csv`,
  `../audit-data-2026-12/dsocial-calendar-13w.json`

**Baseline:** 104 slots over 13 weeks (Instagram 52, Facebook 26, LinkedIn 13, YouTube 13);
pillars Educate 28 / Entertain 26 / Inspire 25 / Convert 25. Platform limits read from
`dsocial specs`. Audience segmentation NOT AVAILABLE; Instagram 2.1K is `[STALE-NOV]`.

**Fix:** name a platform owner; confirm capacity (or regenerate the skeleton at a lower cadence);
fill each SC-ID with approved copy; validate captions with `python3 scripts/dsocial validate-post`
and hashtags with `dsocial hashtags`; apply UTM convention. Use `/social/schedule`,
`/social/engage`, `/social-repurposing`.

**Acceptance:** cadence sustained for 13 weeks; all captions pass platform validation; an insights
export is supplied for `dsocial audit`/`report`.

**Verify:** `dsocial audit` on a 13-week post export; GA4 UTM sessions (once HPTT-025 ships).

**Do not start** until capacity and a named owner are confirmed — an abandoned channel is worse
than no channel.
