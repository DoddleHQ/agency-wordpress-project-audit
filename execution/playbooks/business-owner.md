# Playbook — business owner

**Your source of truth:** `../03-DECISION-LOG.md`. You own every task with State `BLOCKED`.
No one else can clear those tasks; guessing is explicitly forbidden by `../00-README.md`.

## Decisions you must make

| ID | Decision | Needed by | Blocks |
|---|---|---|---|
| D-01 | Canonical WooCommerce price for Manali, Surat, Kolkata | 2026-12-12 | HPTT-013, HPTT-003 |
| D-02 | Verify Surat/Kolkata train facts and Rohtang permit wording | 2026-12-12 | HPTT-013 |
| D-03 | Approve `/trips/*` → `/tours/*` redirects and junk SKU 410s | 2026-12-12 | HPTT-009, HPTT-013, HPTT-016 |
| D-04 | Provide GA4, WooCommerce, Rank Math and GBP access | 2026-12-12 | HPTT-003, 013, 017, 019 |
| D-05 | Publish all five prototypes, a subset, or hold | 2026-12-19 | HPTT-013 |

## What you need to provide
- A WooCommerce product export with current price, sale price and review counts.
- Written confirmation (or correction) of the three price bases.
- Current train timetables / Kullu administration rules for the factual claims, or permission to
  remove the time-sensitive wording.
- Approved redirect map, explicitly excluding `skiing-solang-valley` from 410 until a replacement
  destination is agreed.
- Read access (or CSV exports) for GA4 property 290751065, Rank Math settings and GBP.

## How to record a decision
Follow the template in `../03-DECISION-LOG.md`: exact choice, reason, consequences, evidence, date.
Then update the affected rows in `../02-ISSUE-REGISTER.csv` from `BLOCKED` to `READY`.

## Why this matters
The audit found 31.6% of referring domains using PBN anchors, 0% AI visibility, mobile LCP 13.6 s
and a booking link that goes to a contact form. Those are expensive problems; publishing pages with
the wrong price or an unverified train number would make them worse.
