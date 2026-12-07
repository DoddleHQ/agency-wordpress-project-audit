# HPTT-014 — Decide the WooCommerce price basis (Manali, Surat, Kolkata)

- **Epic:** E7 · **Priority:** DECISION · **Owner:** Business owner · **Effort:** S · **State:** READY
- **Blocks:** HPTT-003, HPTT-013
- **Evidence:** `[DECISION]`
- **Source:** `implementation/seo-field-deltas.csv`, audit §10

**Conflict:** Manali live Woo ₹7,500 (sale) vs table from ₹6,750 (12 pax); Surat Woo ₹52,000 vs
table ₹15,070 (possibly a 2-pax total); Kolkata Woo ₹30,990 (sale) vs table ₹25,620 (15 pax).

**Decision needed:** which price is canonical, and what happens to the other surface. Recommend
the price the customer actually pays, then align WooCommerce and the itinerary table.

**Acceptance:** D-01 recorded in `../03-DECISION-LOG.md` with date, reason, consequences and a
WooCommerce export as evidence; affected register rows moved to READY.

**Verify:** changelog with before/after prices once implemented.
