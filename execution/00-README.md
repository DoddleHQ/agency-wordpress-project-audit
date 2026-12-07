# HPTTcom Execution Pack — how to use it

**Created:** 2026-12-06 · **Source of truth for analysis:** `../HPTTcom_FULL_PROJECT_AUDIT.md`
**Source of truth for work:** `02-ISSUE-REGISTER.csv` (this folder)

This pack turns the audit into executable tasks for people and agents. The audit report stays
frozen as the evidence record; work is tracked here.

## Start here by role

| You are | Read first | Then |
|---|---|---|
| SEO | `playbooks/seo.md` | Your rows in `02-ISSUE-REGISTER.csv` |
| Developer | `playbooks/developer.md` | Your rows; `../wordpress/tripgo-heading-fix.md` |
| Content writer | `playbooks/content.md` | Your rows; `../implementation/schema/` |
| GBP manager | `playbooks/gbp-manager.md` | `../content/GBP-OPTIMISATION-PLAN.md` → `../content/06-GBP-POST-PLAN.md` |
| Content / social | `playbooks/content.md`, `playbooks/social-manager.md` | `../content/00-README.md` |
| Business owner | `playbooks/business-owner.md` | `03-DECISION-LOG.md` — only you can clear BLOCKED tasks |
| QA / verifier | `playbooks/qa.md` | `04-VERIFICATION.md` |
| Agent | `../AGENTS.md` | Register row → issue card → named DoddleOS command |

## File map

| File | Purpose |
|---|---|
| `00-README.md` | This guide |
| `01-MASTER-PLAN.md` | Epics, priority, dependency graph, 30/60/90 plan |
| `02-ISSUE-REGISTER.csv` | **The work queue** — one row per task, machine-readable |
| `03-DECISION-LOG.md` | The 6 open business decisions; what each blocks |
| `04-VERIFICATION.md` | Baseline → target and exact verify method per task type |
| `05-CHANGELOG.md` | Append-only record of live changes; currently "none" |
| `measurement/BASELINE-2026-12.md` | Frozen baseline numbers, all with evidence class |
| `measurement/_TEMPLATE.md` | Copy for each weekly re-measurement |
| `playbooks/` | One task view per role |
| `issues/HPTT-NNN.md` | Full card for every task; cross-linked to evidence |
| `06-SKILLS-INVENTORY.md` | Installed DoddleOS skills, agents, commands and toolkits |

## Status legend

`BACKLOG` → `READY` → `IN PROGRESS` → `VERIFY` → `DONE`
`BLOCKED (reason)` — cannot start; reason must name a decision ID or a missing input.

Only QA may move a task to `DONE`, and only with evidence attached in `05-CHANGELOG.md`.
An agent may move a task to `VERIFY` but **never** to `DONE`.

## Evidence classes (inherited from the audit)

| Tag | Meaning | Rule |
|---|---|---|
| `[VERIFIED-DEC]` | First-party GSC / GBP export | Safe to act on |
| `[THIRD-PARTY]` | Ubersuggest estimate | Re-check in first-party data before changing live templates |
| `[DETERMINISTIC]` | `dseo` computed from evidence | Safe to act on |
| `[STALE-NOV]` | Nov 2026 audit only | Re-verify on live site first |
| `[DECISION]` | Needs business sign-off | Cannot start until decision log is signed |

## Cadence

- **Daily (15 min):** owner scans register for `READY` rows; picks up by priority.
- **Weekly:** QA copies `measurement/_TEMPLATE.md` to `measurement/YYYY-MM-DD.md`; re-measures
  only what changed; updates verification table.
- **Monthly:** re-export GSC with identical windows; re-run crawl; review decision log.
- **After any live change:** append to `05-CHANGELOG.md` before marking `VERIFY`.

## Rules for everyone

1. Work from the register, not from the report prose. Use the task ID in all communication.
2. Do not create new tasks silently — add a row to the register first, then a card.
3. Never act on a `[THIRD-PARTY]` finding without a first-party check (exception: mobile CWV,
   where PageSpeed is the only available source — label it clearly).
4. Do not edit `../HPTTcom_FULL_PROJECT_AUDIT.md`; it is the frozen evidence record.
5. If a task is `BLOCKED`, say which decision ID blocks it and stop. Do not guess a price,
   a train number, or a redirect target.
