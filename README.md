# DoddleOS — Agency Project Audit

Standalone, agent-agnostic skill pack for running a **full 360° project audit** on any client site
and turning it into an executable work pack.

## What's in this repo

| Path | Contents |
|---|---|
| `.claude/skills/` | 75 DoddleOS skills — SEO/GEO, Local, Travel, Social, partial Marketing, and the custom `agency-project-audit` |
| `.claude/agents/` | 18 agents (SEO, GEO, Local, Social, agency roles) |
| `.opencode/commands/` | 41 slash commands in six groups: `seo`, `geo`, `local`, `travel`, `social`, `content`, `agency` |
| `scripts/` | Three stdlib-only toolkits: `dseo`, `dsocial`, `agency_audit.py` |
| `DODDLE_SKILLS_INSTALLED.md` | Full installed inventory with versions and smoke tests |

No client data, exports, drafts or audit reports are included in this repository.

## The product skill

`agency-project-audit` (`agency.project.full-audit`) covers the whole engagement:

1. Frame the property, windows, goal and missing sources.
2. Validate intake with `agency_audit.py check` (including GSC row-cap detection).
3. Measure Search, Technical/PageSpeed, Local/GBP, GEO, Off-page, Conversion, Content and Social.
4. Write a frozen evidence record with tagged evidence classes.
5. Produce an execution pack (issue register, decision log, playbooks, baseline, changelog).
6. Produce a content/social workstream (strategy, editorial calendar, social calendar, GBP plans).
7. Prioritise by impact ÷ effort and verify with like-for-like re-measurement.

Reference files: `data-intake.md`, `evidence-rules.md`, `workstream-map.md`, `handoff-template.md`,
`verification.md`. Blueprint: `blueprint.yaml`.

## Install

OpenCode reads `.claude/skills/` directly:

```bash
git clone https://github.com/DoddleHQ/doddle-agency-project-audit.git
cp -R doddle-agency-project-audit/.claude/skills/*  your-project/.claude/skills/
cp -R doddle-agency-project-audit/.claude/agents/*  your-project/.claude/agents/
cp -R doddle-agency-project-audit/.opencode/commands/* your-project/.opencode/commands/
cp -R doddle-agency-project-audit/scripts/* your-project/scripts/
```

## Use

```bash
/agency/full-audit <domain> <current-window> <comparison-window> <goal>
```

Drill-downs: `/seo/*`, `/geo/*`, `/local/*`, `/travel/*`, `/social/*`, `/content/*`.

## Toolkits

Python ≥3.9, standard library only.

```bash
python3 scripts/agency_audit.py check <workspace>     # intake gate + GSC cap detection
python3 scripts/dseo version                          # SEO/GEO evidence
python3 scripts/dsocial doctor                        # social evidence
```

`dseo` commands include `audit`, `score`, `gsc-import`, `cannibalize`, `report`.
`dsocial` commands include `calendar`, `specs`, `validate-post`, `hashtags`, `audit`, `report`.

## Rules

- Evidence classes stay separate: `live`, `deterministic`, `third-party`, `stale`, `not available`, `decision`.
- No fabricated prices, ratings, rankings, traffic, budgets or platform limits.
- Same window and dimensions for every comparison.
- Agents may move work to `VERIFY`; only QA moves to `DONE`, with a changelog row.
- No live site change without human approval.

## Sources

- [DoddleHQ/DoddleOS](https://github.com/DoddleHQ/DoddleOS)
- [DoddleHQ/doddle-social-media-skills](https://github.com/DoddleHQ/doddle-social-media-skills)

License: MIT (upstream DoddleOS packs); custom skill in this repo is MIT.
