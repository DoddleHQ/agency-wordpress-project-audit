# Installation — DoddleOS Agency Wordpress Project Audit

## Requirements

| Requirement | Notes |
|---|---|
| Python ≥3.9 | All three toolkits are stdlib-only; no `pip install` needed |
| OpenCode or Claude Code | OpenCode reads `.claude/skills/` directly and `.opencode/commands/` groups |
| Client workspace | A separate folder for each client audit; one repo can hold several, but keep data folders isolated |
| Optional: Ubersuggest account | Only needed for third-party estimates (site audit, PageSpeed, backlinks, AISV); first-party exports work without it |

## 1. Get the pack

```bash
git clone https://github.com/DoddleHQ/agency-wordpress-project-audit.git
cd agency-wordpress-project-audit
```

## 2. Install into an OpenCode workspace

```bash
cp -R .claude/skills/.   <your-project>/.claude/skills/
cp -R .claude/agents/.   <your-project>/.claude/agents/
cp -R .opencode/commands/. <your-project>/.opencode/commands/
cp -R verticals/.        <your-project>/verticals/
cp -R platforms/.        <your-project>/platforms/
cp -R scripts/.          <your-project>/scripts/
chmod +x <your-project>/scripts/dseo <your-project>/scripts/dsocial <your-project>/scripts/agency_audit.py
```

OpenCode registers skills by name when it sees `.claude/skills/<name>/SKILL.md`. If the new names
do not appear, reload the session.

## 3. Install into a Claude Code workspace

Copy the same `.claude/skills/` and `.claude/agents/` folders. Claude Code commands can be ported
from `.opencode/commands/<group>/*.md` into `.claude/commands/<group>/*.md` (the body is the same;
frontmatter `description` is already present). Alternatively install the upstream DoddleOS packs:

```text
/plugin marketplace add DoddleHQ/DoddleOS
/plugin install doddle-seo-geo-skills
```

The custom `agency-project-audit` skill, the `verticals/` manifests and the `platforms/` manifests
are in this repo only. The upstream `wordpress-agent-skills` pack is optional — install it only for
WordPress work that needs its `wp-*` skills or agents.

## 4. Install toolkits

No dependencies. Verify:

```bash
python3 scripts/dseo version
python3 scripts/dsocial doctor
python3 scripts/agency_audit.py check .
```

Expected: `dseo` reports toolkit `doddle-seo-geo`, `dsocial` reports `doctor` checks OK, and
`agency_audit.py` returns an envelope with `ok: true`.

## 5. Install vertical and platform packs

All packs are optional. Copy `verticals/_TEMPLATE/` or `platforms/_TEMPLATE/` to add your own; the
core audit works with no packs at all.

- Verticals: `travel`, `ecommerce`, `healthcare`, `legal`, `saas`, `local-services`.
- Platforms: `wordpress`, `shopify`, `magento`, `wix`, `squarespace`, `webflow`.

A manifest is usually enough. Install a real platform skill only when the platform needs its own
agent behaviour or tools — for example the optional upstream `wordpress-agent-skills` pack.

## 6. Verify the installation

| Check | How |
|---|---|
| Skill registered | Ask the harness for `agency-project-audit`, or run `/agency/full-audit --help` |
| Commands visible | `/seo/*`, `/geo/*`, `/local/*`, `/social/*`, `/content/*`, `/agency/full-audit` |
| Toolkits run | the three smoke commands above |
| No client data | Search the tracked tree for the client's domain and brand names — it should return nothing |

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| New skills not listed | Hidden `.claude/` folder or session not reloaded; verify `.claude/skills/<name>/SKILL.md` exists |
| Slash command missing | Command group not copied, or the harness only registers `seo`/`geo` by default; copy the group manually |
| `python: command not found` | Use `python3` (Python ≥3.9) |
| `agency_audit.py check` reports missing files | Expected on a fresh install — it checks for the audit work pack, which is created during a run, not at install time |
| Ubersuggest tools unavailable | Login required or MCP not configured; use first-party CSV exports instead |

Next: `docs/CONFIGURATION.md` for per-client setup.
