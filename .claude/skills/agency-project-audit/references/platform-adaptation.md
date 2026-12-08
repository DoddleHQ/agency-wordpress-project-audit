# Platform adaptation — detect, load, extend

## Principle

The core audit works on any stack. Platform knowledge is an **additive manifest**, not a rewrite of
the core skill. A platform pack can be as small as a list of checks and settings to inspect; a full
skill is only justified when the platform needs its own agent behaviour or tools.

## Step 1 — classify from evidence

| Signal | Where to look | Examples of what to record |
|---|---|---|
| URL patterns | sitemap / crawl | `/products/*`, `/collections/*`, `/pages/*`, `/wp-content/*`, `/c/*` |
| Response headers | `curl -I` | platform server headers, cache headers |
| HTML / script markers | page source | CMS meta generator tags, script URLs, stylesheet paths |
| Template signatures | crawl | theme/CMS class names, asset paths, form/booking markup |
| Schema | JSON-LD | `Product`, `ItemList`, `Organization`, `WebSite` |

Record `platform: <name>`, `confidence: high|medium|low`, and the observed evidence. If signals
are absent or disagree, set `platform: unknown` and run core-only. **Never classify from a skill
that happens to be installed.**

## Step 2 — load the manifest

Read `platforms/<name>/manifest.yaml`. If it does not exist, run core-only, write
`[NOT AVAILABLE] platform pack: <name>` in the scope section, and offer to add one. Do not
improvise platform settings from memory.

A manifest may declare `extra_skills`, `extra_checks`, `extra_sections`, `extra_tasks`,
`extra_page_types`, `extra_measurement` and an optional `upstream_pack`. It may not change core
evidence classes, windows, prioritisation or QA states.

## Step 3 — manifest or real skill?

| Situation | Use |
|---|---|
| A few platform-specific checks, page types or settings to inspect | **Manifest** |
| Generic ecommerce behaviour (PDP, PLP, checkout) | Manifest + already-installed generic skills |
| Platform needs its own agent/tools (API-driven theme builder, deploy workflow, IDE integration) | **Real skill** — install it as optional, never make it core |
| No evidence about the platform | Core only (`unknown`) |

The upstream `wordpress-agent-skills` pack is an example of a **real optional platform pack**:
`wp-*` skills and WordPress agents exist upstream and can be installed when a WordPress audit
needs them. It is not required by the core audit.

## Step 4 — prove the boundary

- No platform-only claim appears in a core section without manifest evidence.
- Every added check cites the manifest and an observed marker or first-party export.
- An `unknown` audit of the same site would still be internally consistent.
- Adding a platform never requires editing `SKILL.md` or core references.

## Bundled example manifests

`platforms/_TEMPLATE/`, `wordpress`, `shopify`, `magento`, `wix`, `squarespace`, `webflow`.
All optional. Only `wordpress` has an upstream real-skill pack; the others use core skills plus
platform-specific checks.
