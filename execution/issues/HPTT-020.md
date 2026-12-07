# HPTT-020 — Re-export GSC with device/country dimensions and identical windows

- **Epic:** E1 · **Priority:** P1 · **Owner:** SEO / QA · **Effort:** S · **State:** READY
- **Depends on:** none · **Blocks:** HPTT-001 verification
- **Evidence:** `[VERIFIED-DEC]`
- **Source:** `../../audit-data-2026-12/gsc-30d-analysis.md` caveat · audit §2.3

**Problem:** all GSC exports hit the 25,000-row cap. Clicks are complete, but impressions are
truncated and CTR is only an upper bound (0.45%); impressions/CTR/position cannot be compared
across windows.

**Fix:** export current 30 days and prior 30 days with fewer dimensions (or use the GSC API/MCP)
so no cap is hit; include device and country. Keep the exact same window length and dimensions for
both exports. Use `dseo gsc-import --compare`.

**Acceptance:** uncapped exports present in `../../audit-data-2026-12/`; clicks, impressions and
CTR all comparable; new baseline row created.

**Verify:** row count <25,000 or explicit note that the cap was not hit; `dseo` completeness 9/9.
