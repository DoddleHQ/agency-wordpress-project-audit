# Installed DoddleOS skills and commands — 2026-12-07

Source repos: `DoddleHQ/DoddleOS` (SEO/GEO, Local, Travel) and
`DoddleHQ/doddle-social-media-skills` (Social). Installed into `.claude/skills/`,
`.claude/agents/`, `.opencode/commands/` and `scripts/`.

| Pack | Version | Skills | Agents | Commands | Toolkit |
|---|---|---:|---:|---:|---|
| `doddle-seo-geo-skills` | 0.3.0 | 32 | 5 | 16 (seo, geo) | `scripts/dseo`, v0.3.0 |
| `doddle-local-skills` | 1.0.0 | 5 | 6 | 5 (local, ported) | — |
| `doddle-travel-skills` | — | 6 | 6 | 6 (travel, ported) | — |
| `doddle-social-media-skills` | 0.1.0 | 30 | 5 | 3 (social, ported) | `scripts/dsocial`, v0.1.0 |
| `doddle-marketing-skills` (partial) | 1.5.1 | 1 (`content-strategy`) | 0 | 10 (content, ported) | — |
| **custom: `agency-project-audit`** | 1.0.0 | 1 | 0 | 1 (`/agency/full-audit`) | `scripts/agency_audit.py`, v1.0.0 |
| **Total** | — | **75** | **18** | **41** | three toolkits smoke-tested |

`DODDLE_SKILLS_INSTALLED.md` in the repo root was updated on 2026-12-07 with the same inventory
(75 skills, 41 commands, 18 agents, three toolkits). The two files are kept in sync.

The custom skill is this workspace's packaged version of the audit we just ran: full 360° evidence
record + execution pack + content/social workstream. It has `blueprint.yaml`, five reference files
(`data-intake`, `evidence-rules`, `workstream-map`, `handoff-template`, `verification`) and the
deterministic `agency_audit.py` intake gate.

## Skills most relevant to the content/social workstream

| Need | Skills |
|---|---|
| Website content strategy | `content-strategy` (pillars, funnel stages, editorial calendar, repurposing) |
| Blog / product copy | `seo-content-brief`, `seo-topical-map`, `geo-content`, `seo-onpage`, `seo-ecommerce` |
| Social strategy | `social-strategy`, `social-content-calendar`, `social-brand-voice` |
| Platforms | `social-instagram` (primary), `social-facebook`, `social-youtube-shorts`, `social-linkedin`, `social-tiktok`, `social-pinterest`, `social-x` |
| Website → social | `social-repurposing`, `social-seo` |
| Captions / creative | `social-captions`, `social-hooks`, `social-hashtags`, `social-creative-brief` |
| Community / UGC | `social-community-management`, `social-ugc`, `social-influencer` |
| Measurement | `social-analytics`, `social-reporting`, `social-audit`, `social-competitor` |
| Risk | `social-compliance` (claim safety + #ad + alt text), `social-crisis` |
| Agents | `social-strategist`, `content-producer`, `platform-specialist`, `community-manager`, `paid-social-strategist`, `planner`, `copywriter` |

## Commands

`.opencode/commands/` groups: `seo`, `geo`, `local`, `travel`, `social`, `content`.
Examples: `/social/schedule`, `/social/engage`, `/content/blog`, `/content/social`,
`/local/gbp`, `/seo/sxo`, `/geo/audit`.

## Toolkit commands

- `python3 scripts/dseo <command> --json` — SEO/GEO evidence (audit, gsc-import, cannibalize, score, report).
- `python3 scripts/dsocial <command>` — social evidence (`version`, `specs`, `validate-post`,
  `hashtags`, `calendar`, `audit`, `report`, `doctor`). Both stdlib-only, Python ≥3.9.

## Note on `common/` references

The Social pack's shared reference files were installed as `.claude/skills/social-common/` so they
do not overwrite the SEO/GEO pack's `common/` files. No social SKILL.md references `../common/`,
so this separation is safe.
