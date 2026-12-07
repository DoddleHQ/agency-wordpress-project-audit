# HPTT-001 — Rewrite titles and metas for the high-impression low-CTR queries

- **Epic:** E1 · **Priority:** P0 · **Owner:** SEO · **Effort:** M · **State:** READY
- **Depends on:** HPTT-020 for clean verification · **Blocked by:** none
- **Evidence:** `[VERIFIED-DEC]` + `[DETERMINISTIC]`
- **Source:** `../../audit-data-2026-12/gsc-30d-analysis.md` §4.2 · audit §4.2

**Affected queries:** `chandigarh to shimla distance` (7,675 imp, 0.18% CTR, pos 1.6),
`jwalamukhi temple` (5,028, 0.18%, pos 3.5), `delhi to kasol` (4,608, 0.11%, pos 1.0),
`delhi to manali distance` (4,288, 0%, pos 9.7), `chandigarh to shimla` (3,139, 0.13%),
`delhi to dharamshala train` (2,306, 0.09%), `chandigarh to shimla train` (2,142, 0.23%),
`gobind sagar lake` (1,955, 0%), `chamunda devi temple` (1,907, 0.10%),
`airport in himachal pradesh` (1,888, 0%).

**Fix:** answer-first titles and metas with a clear value proposition and CTA. Keep URLs stable.
Apply `/seo/sxo` then `/seo/onpage`. Do not change the ranking pages' URLs.

**Acceptance:** all 10 staged; SXO check passes for position ≤5; no click regression below 468/30d.

**Verify:** `../04-VERIFICATION.md` → GSC export with identical 30-day windows. Record in
`../05-CHANGELOG.md`.
