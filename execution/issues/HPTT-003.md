# HPTT-003 — Replace GBP booking link with a real reservation flow; enable messaging

- **Epic:** E4 · **Priority:** P0 · **Owner:** GBP manager · **Effort:** M · **State:** BLOCKED (D-04)
- **Depends on:** HPTT-017 / D-04 access · **Blocked by:** D-04
- **Evidence:** `[VERIFIED-DEC]`
- **Source:** `../../content/GBP-OPTIMISATION-PLAN.md` (O-1, O-2),
  `../../audit-data-2026-12/gbp-initial-analysis.md`, `gbp-public-crawl.md` · audit §8

**Baseline:** 795 views / 154 interactions / 118 directions / 13 calls / 23 website clicks;
**0 bookings, 0 messages**. Public listing shows a "booking link" pointing to
`https://www.hptourtravel.com/contact/` — a contact form, not a reservation flow.

**Fix:** set Reserve with Google or a direct OVABRW/WooCommerce booking URL; enable messaging with
auto-reply under 5 minutes. Use `/local/gbp`, `/local-booking`. Verify in the manager view whether
messaging is disabled or simply unused.

**Acceptance:** booking link resolves to a reservation page and a test booking completes;
bookings >0 and messages >0 in the next 30-day GBP export.

**Verify:** GBP Performance export + public Maps listing. Changelog surface = GBP.

**Do not start** until D-04 is signed in `../03-DECISION-LOG.md`.
