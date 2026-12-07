# Master plan — epics, dependencies, 30/60/90

**Owner of this document:** project lead · **Update:** when priorities or dependencies change.
Task IDs refer to `02-ISSUE-REGISTER.csv`.

## Epics

| Epic | Name | Tasks | Outcome |
|---|---|---|---|
| E1 | Search CTR & rankings | 001, 010, 011, 020 | Stop losing clicks at positions 1–5; consolidate cannibalisation |
| E2 | Technical health | 002, 004, 005, 009, 012 | Fix templates, speed, dead URLs; health score 78 → 90+ |
| E3 | GEO / AI visibility | 007, 018 | From 0% to measurable citations and mentions |
| E4 | Local / GBP | 003, 019, 017 | From directions-only to bookings and messages |
| E5 | Content accuracy | 006, 013, 015 | No wrong descriptions, no unverified claims in published pages |
| E6 | Off-page | 008 | Stop PBN footprint; begin editorial link acquisition |
| E7 | Decisions & access | 014, 016, 021 | Unblock the blocked tasks |
| E8 | Content & social | 022, 023, 024, 025 | Website content plan, 26 editorial pieces, 104 social slots, measurable funnel |

## Priority order

**P0 now** — HPTT-001, 002, 003, 004, 005, 006 (all evidence-backed, high impact, low/medium effort).
**P1 this quarter** — HPTT-007, 008, 009, 010, 011, 019, 020, 022, 023, 024, 025.
**P2 later** — HPTT-012, 013, 018, 021.
**Decisions** — HPTT-014, 015, 016, 017 (clear these to unlock P1/P2).

## Dependency graph

```
HPTT-014 (price decision) ─┐
HPTT-015 (facts decision) ─┼─> HPTT-013 (publish 5 prototypes)
HPTT-016 (redirect sign-off)┤
HPTT-017 (WP/Rank Math access)┘

HPTT-016 ──> HPTT-009 (301 legacy 404s / fix 32 anchors)
HPTT-020 (clean GSC) ──> HPTT-001 (CTR rewrites verification)
HPTT-011 (Shaktipeeth investigation) ──> HPTT-007 (GEO rewrites on those pages)
HPTT-005 (templates) ──> HPTT-012 (WordPress heading patch map)
HPTT-022 (content plan) ──> HPTT-023 (editorial) ──> HPTT-024 (social repurposing)
HPTT-017 / D-04 ──> HPTT-025 (GA4 events) ──> HPTT-024 verification
```

## 30 / 60 / 90 day plan

### Days 1–30 — unblock and fix the emergencies
- Clear decisions HPTT-014/015/016/017 (business owner).
- Execute all P0: 001, 002, 003, 004, 005, 006.
- QA: verify template fixes via re-crawl; verify mobile PageSpeed; confirm GBP booking link change.
- Re-export GSC with device/country dimensions (HPTT-020) to get an uncapped baseline.
- Approve the content plan and service inventory (HPTT-022); name a social owner.

### Days 31–60 — structural work
- HPTT-007 (entity + citability + llms.txt), 008 (backlink cleanup), 009 (404s/anchors),
  010 (duplicate titles/cannibalisation), 011 (Shaktipeeth diagnosis), 019 (GBP reviews),
  020 (measurement).
- Re-run crawl; target health score 90, 0 hard 404s, 0 broken anchors.

### Days 61–90 — publish and prove
- HPTT-012 (archive/heading settings), 013 (publish approved prototypes), 018 (GEO providers),
  021 (sitemap coverage), 023 (26 editorial pieces), 024 (104 social slots), 025 (GA4 events).
- Full re-measurement against `measurement/BASELINE-2026-12.md`; compare like-for-like windows.

## Definition of "done" for the plan

Every P0/P1 task in `DONE` with a changelog entry; crawl score ≥90; mobile LCP <2.5 s;
GBP bookings/messages >0; AISV visibility >0 with ≥1 owned citation; zero 404s and zero broken
internal anchors; five prototypes published or explicitly rejected with a reason.
