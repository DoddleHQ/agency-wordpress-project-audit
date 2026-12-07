# Live change log — append only

**As of 2026-12-06: NO LIVE CHANGES HAVE BEEN MADE BY THIS WORKSPACE.**
The audit, framework installation and execution pack are all local. `HPTTcom_FULL_PROJECT_AUDIT.md`
states "Live-site changes made by this repository: none" and that remains true.

Only append a row when something actually changes on the live site (or in GBP / Search Console
settings). Do not record staging or local prototype edits here.

| Date | Task ID | Actor | Surface | URLs / scope | Before → after | Evidence | Verified by |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | HPTT-002 | user (reported; exact editor not supplied) | WordPress / site-wide speed | homepage + site templates (exact files not supplied) | Mobile lab LCP 13.6 s → 2.0 s; TTI 13.9 s → 2.0 s; desktop LCP 2.6 s → 562 ms | `audit-data-2026-12/speed-verification-2026-12-07.md` | agent verification — QA pending 28d field data |

> Note: the exact files/settings changed were not supplied. Add a follow-up row once the developer
> confirms what was edited (CSS/JS deferral, image formats, cache/plugin settings).

## Row template

```markdown
| 2026-12-19 | HPTT-004 | developer | WordPress redirect | /traveliq/himachal-in-november/ | 404 -> 301 to /traveliq/... | crawl JSON + screenshot | QA name |
```

Rules:
- One row per live change, even if a task touches many URLs (list them in the scope cell).
- `Actor` is the person or agent that made the change.
- `Evidence` is a file path in this repo or a tool output location — never just "done".
- `Verified by` must be a different party from `Actor` where possible.
- Corrections are new rows, never edits to old rows.
