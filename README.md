# DoddleOS — Agency Wordpress Project Audit

Standalone, agent-agnostic skill pack for running a **full 360° project audit** on any client site
and turning it into an executable work pack.

## What's in this repo

| Path | Contents |
|---|---|
| `.claude/skills/` | 75 DoddleOS skills — core SEO/GEO, Local, Social, Content, partial Marketing, the custom `agency-project-audit`, plus optional vertical skills |
| `.claude/agents/` | 18 agents (SEO, GEO, Local, Social, agency roles) |
| `.opencode/commands/` | 41 slash commands: core `seo`, `geo`, `local`, `social`, `content`, `agency`; optional vertical `travel` |
| `verticals/` | Optional industry packs — template, travel, ecommerce, healthcare, legal, SaaS, local services |
| `platforms/` | Optional stack packs — template, WordPress, Shopify, Magento, Wix, Squarespace, Webflow |
| `scripts/` | Three stdlib-only toolkits: `dseo`, `dsocial`, `agency_audit.py` |
| `DODDLE_SKILLS_INSTALLED.md` | Full installed inventory with versions and smoke tests |

**Nothing is assumed.** The audit classifies the website's vertical from URL taxonomy, schema, GBP
category, query language and conversion signals, and its platform from URL patterns, headers, HTML
and script markers. It then loads the matching manifests. If nothing matches, it runs core-only
(`general` / `unknown`).

You do **not** need a full skill per platform. A `platforms/<name>/manifest.yaml` covers checks,
sections, tasks and page types using core skills. A real skill is only justified when the platform
needs its own agent behaviour or tools (the upstream `wordpress-agent-skills` pack is an optional
example).

No client data, exports, drafts or audit reports are included in this repository.

## The product skill

`agency-project-audit` (`agency.project.full-audit`) covers the whole engagement:

1. Frame the property, windows, goal, missing sources, and classify the vertical from evidence.
2. Validate intake with `agency_audit.py check` (including GSC row-cap detection).
3. Measure Search, Technical/PageSpeed, Local/GBP, GEO, Off-page, Conversion, Content and Social.
4. Write a frozen evidence record with tagged evidence classes.
5. Produce an execution pack (issue register, decision log, playbooks, baseline, changelog).
6. Produce a content/social workstream (strategy, editorial calendar, social calendar, GBP plans).
7. Prioritise by impact ÷ effort and verify with like-for-like re-measurement.

Reference files: `data-intake.md`, `evidence-rules.md`, `vertical-adaptation.md`,
`platform-adaptation.md`, `workstream-map.md`, `handoff-template.md`, `verification.md`.
Blueprint: `blueprint.yaml`.

## Documentation

- [Installation](docs/INSTALL.md) — requirements, OpenCode / Claude Code install, toolkit smoke tests, troubleshooting
- [Configuration](docs/CONFIGURATION.md) — per-client workspace, data sources, windows, vertical selection, QA settings

## Install

OpenCode reads `.claude/skills/` directly. Run this from the folder that contains `your-project`:

```bash
git clone https://github.com/DoddleHQ/agency-wordpress-project-audit.git
mkdir -p your-project/.claude/skills your-project/.claude/agents your-project/.opencode/commands your-project/verticals your-project/platforms your-project/scripts
cp -R agency-wordpress-project-audit/.claude/skills/*   your-project/.claude/skills/
cp -R agency-wordpress-project-audit/.claude/agents/*   your-project/.claude/agents/
cp -R agency-wordpress-project-audit/.opencode/commands/* your-project/.opencode/commands/
cp -R agency-wordpress-project-audit/verticals/*         your-project/verticals/
cp -R agency-wordpress-project-audit/platforms/*         your-project/platforms/
cp -R agency-wordpress-project-audit/scripts/*           your-project/scripts/
```

`mkdir -p` is required: without those directories `cp` fails with *"Not a directory"*.
`cp -R` overwrites existing files — to keep local edits, use
`rsync -a --ignore-existing <source>/ <destination>/` for each line instead.

Then verify the two toolkits run:

```bash
python3 your-project/scripts/dseo doctor
python3 your-project/scripts/dsocial doctor
```

## WordPress sites

This repository does **not** bundle WordPress skills, despite its name. The DoddleOS WordPress
pack (`wordpress-agent-skills`, 20 skills + 3 agents) is **GPL-2.0-or-later**, so it is installed
separately instead of being vendored here, which keeps this repository MIT-licensed:

```bash
test -d "$HOME/.doddleos/.git" || git clone --depth 1 https://github.com/DoddleHQ/DoddleOS.git "$HOME/.doddleos"
mkdir -p your-project/.claude/skills your-project/.claude/agents
rsync -a --ignore-existing "$HOME/.doddleos/wordpress-agent-skills/.claude/skills/" your-project/.claude/skills/
rsync -a --ignore-existing "$HOME/.doddleos/wordpress-agent-skills/.claude/agents/" your-project/.claude/agents/
```

The WordPress pack's own `LICENSE` and `UPSTREAM.md` govern its use (GPL-2.0-or-later, ©
WordPress Contributors). Keep them with any copy.

## Use

```bash
/agency/full-audit <domain> <current-window> <comparison-window> <goal>
```

Core drill-downs: `/seo/*`, `/geo/*`, `/local/*`, `/social/*`, `/content/*`.
Vertical drill-downs (loaded only after classification): `/travel/*`; add others via a manifest.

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
