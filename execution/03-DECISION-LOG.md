# Decision log

**Rule:** no task marked `[DECISION]` or `BLOCKED` in `02-ISSUE-REGISTER.csv` may start until its
decision is recorded here with an owner and a date. Never infer a price, a train number, or a
redirect target from the audit.

| ID | Decision | Options | Recommendation | Blocks | Owner | Needed by | Status |
|---|---|---|---|---|---|---|---|
| D-01 | WooCommerce price basis for Manali / Surat / Kolkata | (a) Woo sale price canonical; (b) itinerary table canonical; (c) publish a price range | Use the price the customer actually pays; update the other surface to match — verify with Woo export first | HPTT-013, HPTT-003 | Business owner | 2026-12-12 | OPEN |
| D-02 | Verify Surat / Kolkata transit facts and Rohtang permit wording | (a) verify against current timetables/admin rules; (b) remove time-sensitive claims | Verify and add "subject to change" language; do not publish unverified train numbers | HPTT-013 | Business owner + Content | 2026-12-12 | OPEN |
| D-03 | Approve `/trips/*` → `/tours/*` redirects and junk SKU 410s | (a) full map; (b) partial; (c) defer | Approve full map except `skiing-solang-valley` 410; preserve `/trips/manali/` (pos 23, 49,500 vol) via 301 to its `/tours/` equivalent | HPTT-009, HPTT-013, HPTT-016 | Business owner + SEO | 2026-12-12 | OPEN |
| D-04 | Grant GA4 / WooCommerce / Rank Math access | (a) read access; (b) CSV exports; (c) no access | Read access preferred; CSV export acceptable; if none, conversion section stays `[NOT AVAILABLE]` | HPTT-003, HPTT-013, HPTT-019, HPTT-017 | Business owner | 2026-12-12 | OPEN |
| D-05 | Publish the five `publish/` prototypes or hold | (a) publish all after D-01/02/03/04; (b) publish only Delhi + category; (c) hold all | Publish Delhi + category first (no price blocker); hold the other three until decisions clear | HPTT-013 | Business owner + SEO | 2026-12-19 | OPEN |
| D-06 | Remove the redundant `doddle-travel-skills-reference/` folder | (a) delete; (b) keep as archive | Keep until the next repo cleanup; skills are installed in `.claude/skills/` | — | Project lead | 2027-01-05 | OPEN |

## How to record a decision

Append a line under the decision, replacing `OPEN` with `DECIDED (date)` and adding:

- **Decision:** exact choice, including any exceptions.
- **Reason:** one sentence.
- **Consequences:** which tasks unblock and what must be updated.
- **Evidence:** file or screenshot supporting the decision.

Example:

```markdown
### D-01 — DECIDED 2026-12-12
- Decision: itinerary table price is canonical; WooCommerce sale prices updated to match.
- Reason: customer pays the table price; Woo showed stale sale prices.
- Consequences: HPTT-013 unblocked for Manali/Surat/Kolkata; update seo-field-deltas.csv.
- Evidence: WooCommerce export `audit-data-2026-12/woo-2026-12.csv`.
```
