# Vertical adaptation — detect, load, extend

## Principle

The core audit never assumes an industry. A vertical is a **set of additions** loaded from
`verticals/<name>/manifest.yaml` after the site has been classified from evidence. Adding a new
vertical must not require editing the core skill, report skeleton or evidence rules.

## Step 1 — classify from evidence

| Signal | Where to look | Example interpretation |
|---|---|---|
| URL taxonomy | sitemap/crawl paths | `/product/*`, `/blog/*`, `/tour/*`, `/services/*`, `/doctors/*` |
| Structured data | `@type` values | `Product`/`Offer`, `LocalBusiness`, `Service`, `MedicalOrganization`, `Event`, `Article` |
| GBP primary category | public listing | "Tour operator", "Dentist", "Home contractor", "Restaurant" |
| GSC query language | first-party export | "package", "near me", "price", "book", "symptoms", "menu" |
| Conversion signal | site/GA4 | booking engine, cart/checkout, enquiry form, appointment booking |

Record: `vertical: <name>`, `confidence: high|medium|low`, `evidence: [paths/queries/schema types]`.
If signals conflict or data is missing, set `vertical: general` and run core-only. **Never classify
from the agency's prior client or from a skill that happens to be installed.**

## Step 2 — load the manifest

```bash
cat verticals/<name>/manifest.yaml
```

If the file does not exist: run core-only, write `[NOT AVAILABLE] vertical pack: <name>` in the
report's scope section, and offer to create a manifest. Do not improvise vertical-specific checks
from memory.

## Step 3 — extend, don't rewrite

The manifest may add:

| Key | Effect |
|---|---|
| `extra_skills` | activate optional skills during the relevant phases |
| `extra_checks` | append checks to the layer they belong to |
| `extra_sections` | add sections to the evidence record after the core sections |
| `extra_tasks` | add task templates to `execution/02-ISSUE-REGISTER.csv` |
| `extra_page_types` | add rows to the website content plan |
| `extra_measurement` | add vertical KPIs with their own windows and bases |

Core evidence classes, windows, prioritisation and the QA state machine are **unchanged**.

## Step 4 — prove the boundary

Before publishing the report, check:
- no vertical-only claim appears in a core section;
- every vertical addition cites its manifest and first-party evidence;
- a `general` audit of the same site would still be internally consistent;
- the vertical pack did not introduce a fabricated price, rating or benchmark.

## Adding a new vertical

1. Copy `verticals/_TEMPLATE/` to `verticals/<name>/`.
2. Fill the manifest: display name, detection signals, extra skills/checks/sections/tasks/page types.
3. Add optional skills to `.claude/skills/` only if they are genuinely reusable across clients.
4. Add a short `README.md` in the vertical folder with install notes and an example scope.
5. Do not modify `SKILL.md` or the core references.

## Available example packs

All packs are optional; the core audit works without any of them.

- `verticals/_TEMPLATE/` — blank manifest for any other industry.
- `verticals/travel/` — tour operator / hospitality.
- `verticals/ecommerce/` — product catalog / online retail.
- `verticals/healthcare/` — clinics and practitioners (adds YMYL/claim checks).
- `verticals/legal/` — law firms and regulated professional services.
- `verticals/saas/` — subscription software, pricing and trial funnel.
- `verticals/local-services/` — trades and service-area businesses.

A pack may only declare additions. If none matches, the audit runs core-only (`general`).
