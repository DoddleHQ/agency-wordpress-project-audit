# Platform packs — optional stack extensions

Like `verticals/`, this folder extends the core audit without modifying it. A platform manifest
adds detection signals, extra checks, sections, tasks, page types and KPIs for a specific CMS or
storefront. The core audit works with **no** platform pack (`platform: unknown`).

## Structure

```
platforms/
  _TEMPLATE/manifest.yaml    copy this to add a platform
  wordpress/manifest.yaml    optional; upstream has a real wp-* skill pack
  shopify/manifest.yaml
  magento/manifest.yaml
  wix/manifest.yaml
  squarespace/manifest.yaml
  webflow/manifest.yaml
```

## Rule

A manifest may declare additions only. Core evidence classes, report skeleton, prioritisation and
QA states are immutable. A platform is classified from observed markers (URLs, headers, HTML,
scripts, schema), never from which skills are installed.

See `.claude/skills/agency-project-audit/references/platform-adaptation.md` for detection rules and
the "manifest vs real skill" decision rule.
