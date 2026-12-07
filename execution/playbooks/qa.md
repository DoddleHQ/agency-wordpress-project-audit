# Playbook — QA / verifier

**You are the only role allowed to move a task to `DONE`.** An agent may move it to `VERIFY`;
you confirm with evidence and append to `../05-CHANGELOG.md`.

## Your documents
`../04-VERIFICATION.md` (methods and targets), `measurement/BASELINE-2026-12.md` (frozen numbers),
`measurement/_TEMPLATE.md` (new measurement file), `../05-CHANGELOG.md`.

## Checklist before marking DONE

1. Read the issue card: acceptance criteria and verify method.
2. Re-run the named tool/command with the same window, depth and device mix as baseline.
3. Compare against the baseline in `measurement/BASELINE-2026-12.md` — not against memory.
4. Confirm the like-for-like checklist in `04-VERIFICATION.md`.
5. Append a row to `05-CHANGELOG.md` with date, task ID, actor, scope, before → after, evidence path.
6. Only then update the register State to `DONE` and write the new measurement file.

## Special rules

- **GSC:** if dimensions changed, impressions and CTR are not comparable — compare clicks only and
  mark the rest `[NOT AVAILABLE]`.
- **Crawl:** same domain and crawl depth; record the health score and the specific issue counts.
- **PageSpeed:** report desktop and mobile separately; do not blend lab and field data.
- **GBP:** 90-day export vs 90-day export; the Nov "last month" figure is not comparable.
- **Schema:** Rich Results Test on each staged/live URL; check no duplicate Rank Math entities.
- **DoddleOS evidence classes:** a `[THIRD-PARTY]` finding must be confirmed by first-party data
  before a template change is accepted (mobile CWV is the documented exception).

## If verification fails
Move State back to `IN PROGRESS`, add a note to the issue card with the failed check, and inform
the owner role. Do not mark DONE "with caveats" — record a new measurement instead.
