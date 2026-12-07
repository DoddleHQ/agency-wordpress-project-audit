# Vertical packs — optional industry extensions

The `agency-project-audit` skill is **vertical-agnostic**. Search, Technical, GEO, Local, Off-page,
Conversion, Content, Social and Project status apply to any website. This folder holds optional
industry packs that are loaded **only after** the audit classifies the site from evidence.

## Rule

Core skills and core evidence rules are never rewritten by a vertical. A manifest may only add
checks, sections, task templates, page types, KPIs and optional skills. `general` is a valid
classification and means core-only.

## Structure

```
verticals/
  _TEMPLATE/manifest.yaml      copy this to add a vertical
  travel/manifest.yaml         example: tour operator / hospitality
  ecommerce/manifest.yaml      example: product catalog / online retail
  healthcare/manifest.yaml     example: clinics and practitioners (YMYL checks)
  legal/manifest.yaml          example: law firms and regulated services
  saas/manifest.yaml           example: subscription software and trials
  local-services/manifest.yaml example: trades and service-area businesses
```

## How it is used

1. Phase 0 of the audit classifies the vertical from URL taxonomy, schema `@type`, GBP category,
   GSC query language and conversion signals.
2. The skill loads `verticals/<name>/manifest.yaml`.
3. If no manifest exists, the audit runs core-only and records the gap — it does not improvise
   industry checks from memory.

See `.claude/skills/agency-project-audit/references/vertical-adaptation.md` for the full rules.

## Adding a vertical

Copy `_TEMPLATE/`, fill the manifest, add genuinely reusable skills if needed, and document the
scope in a short README inside the new folder. Do not edit the core skill.
