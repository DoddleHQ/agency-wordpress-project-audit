# HPTT-025 — Implement GA4 key events and UTM measurement for content/social

- **Epic:** E8 · **Priority:** P1 · **Owner:** Developer + SEO · **Effort:** M · **State:** BLOCKED (D-04)
- **Depends on:** HPTT-017 / D-04 · **Blocks:** HPTT-024 verification
- **Evidence:** `[DECISION]`
- **Source:** `../../content/04-SOCIAL-MEDIA-PLAN.md` §6–7 · audit §10

**Problem:** no conversions can be attributed to content or social. GA4 property 290751065 is
linked in Ubersuggest but no report tool is configured in this session.

**Fix:** implement `whatsapp_click`, `call_click`, `cf7_form_submit`, `wc_enquiry_submit` as GA4 key
events; apply `utm_source / utm_medium=social / utm_campaign={pillar} / utm_content={SC-ID}`
to every social link. Note Instagram feed captions are not clickable — link-in-bio or Story sticker.

**Acceptance:** events fire and are visible in GA4; UTM-tagged sessions appear by source/campaign;
a 30-day baseline row is created in `../measurement/`.

**Verify:** GA4 export attached to `../audit-data-2026-12/`; decision D-04 recorded.

**Do not start** until D-04 grants access.
