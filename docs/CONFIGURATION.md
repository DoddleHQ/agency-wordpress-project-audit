# Configuration — per-client audit setup

The toolkits do **not** read a config file. Configuration means (a) supplying the right data,
(b) recording the scope in the report, and (c) choosing a vertical manifest. Keep credentials out
of the repo — `.env*` and `*.pem`/`*.key` are ignored.

## 1. Workspace layout

```text
<client-workspace>/
  audit-data-<YYYY-MM>/     raw exports and tool envelopes (gitignored)
  <PROJECT>_FULL_PROJECT_AUDIT.md   frozen evidence record
  execution/                work pack (register, decisions, baseline, changelog)
  content/                  content and social workstream
  verticals/                optional industry manifests (copied at install)
```

Run `python3 scripts/agency_audit.py check <client-workspace>` after each phase; it reports which
of these exist and flags capped GSC exports.

## 2. Scope values to record before any number

| Key | Example | Rule |
|---|---|---|
| `domain` | `example.com` | Root domain, not a single page |
| `current_window` | `2026-11-01 → 2026-12-03` | State exact dates |
| `comparison_window` | `2026-10-01 → 2026-10-31` | Same length and dimensions |
| `goal` | `qualified enquiries` | Commercial outcome, not clicks |
| `owners` | SEO, developer, content, GBP manager, business owner, QA | Roles, not person names |
| `vertical` | `travel` / `general` | From evidence, never from a prior client |
| `platform` | `wordpress` / `unknown` | From URL, header, HTML, script markers — never from installed skills |

If a window or base is unknown, write `not available` and do not compute a delta.

## 3. Data sources

### First-party (preferred)
- **GSC**: Performance export with Query + Page + Date, for both windows. Export fewer dimensions
  if the 25,000-row cap is hit. A capped export means clicks are complete, impressions truncated,
  CTR an upper bound.
- **GBP**: Performance export (e.g. 90 days) plus the public Maps listing. Public listing supplies
  rating, review count, category, hours, photos, posts, attributes and booking link. Owner-only
  fields remain `not available` without manager access.
- **GA4**: sessions, events and revenue by landing page. If no report tool is configured, supply a
  CSV export; otherwise write `not available`.
- **CMS / crawl**: page inventory, templates, status codes, titles, metas, H1s, schema.

### Optional third-party MCP
If your harness exposes Ubersuggest tools (`tools.ubersuggest.*`), they can supply site audit,
PageSpeed, backlinks/anchors, domain overview, competitors and AI-search visibility. Tag every
figure `third-party`; never blend it into a first-party number. If the tools or login are
unavailable, rely on exports and label the gap.

No API key is needed for `dseo`, `dsocial` or `agency_audit.py`.

## 4. Vertical configuration

1. During Phase 0, classify from URL taxonomy, schema `@type`, GBP category, GSC query language and
   conversion signals. Record confidence and evidence.
2. Load `verticals/<name>/manifest.yaml`. If it does not exist, run core-only (`general`) and record
   the gap; do not improvise industry checks.
3. Apply only the manifest's additions: `extra_skills`, `extra_checks`, `extra_sections`,
   `extra_tasks`, `extra_page_types`, `extra_measurement`.
4. A vertical may never rewrite the evidence classes, report skeleton, prioritisation or QA states.

To add a vertical, copy `verticals/_TEMPLATE/`, fill the manifest, document it in its folder, and
add genuinely reusable skills if needed. Do not edit the core skill.

### Platform configuration

1. During Phase 0, classify the stack from URL patterns, response headers, HTML/script markers and
   template signatures. Record `platform` + confidence + evidence; use `unknown` if none agree.
2. Load `platforms/<name>/manifest.yaml` only after classification. If it does not exist, run
   core-only and record the gap.
3. Apply only additive keys; a platform may not rewrite evidence classes, the report skeleton,
   prioritisation or QA states.
4. Prefer a manifest using core skills. Install a real platform skill only when the platform needs
   its own agent behaviour or tools (e.g. optional upstream `wordpress-agent-skills`).
5. To add a platform, copy `platforms/_TEMPLATE/` and fill the manifest. No core edits.

## 5. Evidence and QA settings

- Classes: `live`/`[VERIFIED]`, `deterministic`, `third-party`, `stale`, `not available`, `decision`.
- No fabricated prices, ratings, rankings, traffic, budgets, platform limits or competitor facts.
- Like-for-like: same GSC window/dimensions, same crawl depth, separate PageSpeed devices.
- State machine: `BACKLOG → READY → IN PROGRESS → VERIFY → DONE`; agents stop at `VERIFY`, QA alone
  moves to `DONE` with a changelog row.
- Raw exports stay gitignored; client data must never appear in a public product repo.

## 6. Verification commands

```bash
python3 scripts/agency_audit.py check <workspace>
python3 scripts/dseo gsc-import <export> --window "..." --compare <prior.csv>
python3 scripts/dsocial calendar --start YYYY-MM-DD --weeks 13 \
  --platform instagram:4 --pillars Educate,Entertain,Inspire,Convert --json
python3 scripts/dseo version && python3 scripts/dsocial doctor
```

## 7. Cadence

- Daily: owners pick `READY` rows.
- Weekly: QA writes a dated file from `execution/measurement/_TEMPLATE.md`.
- Monthly: re-export GSC identically; re-run crawl and PageSpeed; review decisions.
- 28 days after a speed fix: re-check field data before `DONE`.
- 30 days after a GBP fix: re-export Performance to confirm bookings/messages.

## 8. Common configuration errors

| Error | Fix |
|---|---|
| Comparing a capped export with an uncapped one | Re-export with identical dimensions or compare clicks only |
| Treating a public GBP page as a completeness score | Owner/API fields only |
| Assuming travel because the travel skills are installed | Classify from site evidence; otherwise `general` |
| Assuming WordPress/Shopify from installed skills | Classify from URL, header, HTML and script markers; otherwise `unknown` |
| Reporting a lab speed win as a field-data win | CrUX needs ~28 days; keep task at `VERIFY` |
| Putting client exports in the public product repo | Keep them in a gitignored client workspace |
