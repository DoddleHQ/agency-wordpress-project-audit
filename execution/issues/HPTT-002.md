# HPTT-002 — Fix mobile LCP/TTI (unused CSS/JS, redirect chains)

- **Epic:** E2 · **Priority:** P0 · **Owner:** Developer · **Effort:** L · **State:** VERIFY (lab pass; field data pending 28d)
- **Depends on:** none · **Blocked by:** none
- **Evidence:** `[THIRD-PARTY]` (PageSpeed is the only available CWV source — label as such)
- **Source:** `../../audit-data-2026-12/ubersuggest-supplement.md` §2 · audit §6.2

**Baseline:** mobile lab LCP 13.6 s, TTI 13.9 s, Speed Index 5.0 s, FCP 2.7 s; field LCP/FCP SLOW.
Desktop LCP 2.6 s, TTI 2.7 s. Opportunities: unused JS 126 KB (650 ms), unused CSS 145 KB
(650 ms), unminified CSS 18 KB (150 ms), redirects 601 ms mobile / 161 ms desktop.
70.6% of GBP views are mobile.

**Fix:** remove/defer unused CSS+JS, minify CSS, eliminate redirect chains (coordinate with
HPTT-004/009). Use `/seo/technical`.

**Acceptance:** mobile lab LCP <2.5 s and TTI <5 s; field LCP no longer SLOW; desktop unchanged.

**Verify:** `tools.ubersuggest.pagespeed_audit` re-run, both devices. Record before/after in
`../05-CHANGELOG.md`.

### Verification 2026-12-07 (agent, not QA)
Lab targets **met**: mobile LCP 13.6 s → **2.0 s**, TTI 13.9 s → **2.0 s**, FCP 2.7 s → 1.7 s,
Speed Index 5.0 s → 2.1 s, TBT 7 → 0 ms; desktop LCP 2.6 s → 562 ms. `[THIRD-PARTY]`
Field CrUX still reports mobile LCP/FCP SLOW and cannot change until the ~28-day window rolls
over — **acceptance is only partly met**. Remaining top lab item: redirects 630 ms mobile
(feeds HPTT-004/009). Evidence: `../../audit-data-2026-12/speed-verification-2026-12-07.md`.
Moved to VERIFY; QA must re-check after 28 days before DONE.
