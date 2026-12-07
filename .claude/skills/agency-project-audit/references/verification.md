# Verification and cadence

## Like-for-like rules

| Layer | Must match | Never compare |
|---|---|---|
| GSC | window length, dimensions, property | capped vs uncapped exports; queries-only vs query+page |
| Crawl | domain, crawl depth, tool | different issue IDs or scopes |
| PageSpeed | device, tool, lab vs field | lab improvement against field baseline |
| GBP | window (e.g. 90 days) | "last month" manager figure vs 90-day export |
| Social | export type and date range | audit readiness vs engagement performance |

## Known lags and traps

- **CrUX field data** moves on a ~28-day rolling window. A lab LCP fix will not appear immediately.
  Record `VERIFY` and re-check after 28 days; do not mark DONE on lab numbers alone.
- **GBP public listing** hides owner-only fields. No completeness score from the public page.
- **GSC 25,000-row cap** makes CTR an upper bound; clicks are still complete if the click
  distribution is monotone non-increasing with all click-bearing rows present.
- **Lighthouse** audits accessibility, SEO and best practices; it does not emulate a device or run
  a performance benchmark. A readiness score is not a performance result.
- **Social calendar skeleton** has no claim about optimal posting times; timing must come from the
  account's own analytics.

## Cadence

- Daily 15 min: owners pick `READY` rows by priority.
- Weekly: QA copies `measurement/_TEMPLATE.md` to a dated file; re-measures only what changed.
- Monthly: re-export GSC identically; re-run crawl and PageSpeed; review decision log.
- After every live change: append to the changelog before moving `VERIFY`.
- 28 days after a speed fix: re-check field data before DONE.
- 30 days after a GBP fix: re-export Performance to confirm bookings/messages.
- 90 days after GEO work: re-measure AISV visibility and owned citations.

## QA checklist before DONE

1. Read the issue card acceptance criteria and verify method.
2. Re-run the named tool with the same inputs as baseline.
3. Compare against the frozen baseline, not memory.
4. Confirm the like-for-like checklist.
5. Append a changelog row with evidence path.
6. Only then update state to DONE. If verification fails, return to IN PROGRESS with the failed
   check recorded; never mark DONE "with caveats".
