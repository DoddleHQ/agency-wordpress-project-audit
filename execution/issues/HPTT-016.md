# HPTT-016 — Approve `/trips/*` → `/tours/*` redirects and junk SKU 410s

- **Epic:** E7 · **Priority:** DECISION · **Owner:** Business owner + SEO · **Effort:** S · **State:** READY
- **Blocks:** HPTT-009, HPTT-013
- **Evidence:** `[DECISION]`
- **Source:** `implementation/redirect-map.csv`, audit §10

**Constraint:** Ubersuggest tracked `manali tour package` at **position 23 on `/trips/manali/`**
for a 49,500-volume term. The redirect map must preserve that ranking — 301 to the correct
`/tours/` equivalent, not a 410 or a generic category.

**Decision needed:** approve the full map except `skiing-solang-valley`, which must not be 410'd
until a replacement destination is agreed.

**Acceptance:** D-03 signed; redirect map marked approved; HPTT-009 moved to READY.

**Verify:** after implementation, crawl shows no unintended 404s and the tracked ranking holds.
