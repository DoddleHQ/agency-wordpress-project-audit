# HPTT-018 — Configure additional GEO providers and tracked entities

- **Epic:** E3 · **Priority:** P2 · **Owner:** SEO · **Effort:** S · **State:** READY
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[THIRD-PARTY]`
- **Source:** `../../audit-data-2026-12/ubersuggest-supplement.md` §6–7

**Baseline:** AISV data exists for OpenAI only; 5 of 10 prompts had no answers. Project has 0
competitors configured (15 slots free) and 6 tracked keywords.

**Fix:** add Gemini and Google AI Overviews providers, add the 5 peer competitors
(`travelcoffee.in`, `tourmyindia.com`, `yatra.com`, `makemytrip.com`, `tripadvisor.com`), expand
tracked prompts for the Shaktipeeth and route clusters. Use `/geo-monitor`, `/geo-platform`.

**Acceptance:** multi-provider data available; competitors configured; prompts cover the two
proven demand pockets.

**Verify:** `brand_visibility_overview` with provider filter; record new baseline.
