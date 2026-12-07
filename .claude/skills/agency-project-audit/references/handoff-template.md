# Handoff template — exact file structure

```
<project>/
  <PROJECT>_FULL_PROJECT_AUDIT.md     frozen evidence record; never edited during execution
  AGENTS.md                           agent rules and allowed edits
  DODDLE_SKILLS_INSTALLED.md          skill/agent/command/toolkit inventory
  audit-data-<YYYY-MM>/               raw exports, analysis notes, tool envelopes
  execution/
    00-README.md                      role entry points, states, cadence, rules
    01-MASTER-PLAN.md                 epics, priority, dependency graph, 30/60/90
    02-ISSUE-REGISTER.csv             THE WORK QUEUE
    03-DECISION-LOG.md                D-01… with options, owner, deadline, blocks
    04-VERIFICATION.md                baseline → target, exact verify method
    05-CHANGELOG.md                   append-only live-change record
    06-SKILLS-INVENTORY.md            current installed framework
    measurement/
      BASELINE-<YYYY-MM>.md           frozen numbers; never edited
      _TEMPLATE.md                    weekly copy
      <YYYY-MM-DD>.md                 each re-measurement
    playbooks/{seo,developer,content,gbp-manager,social-manager,business-owner,qa}.md
    issues/<ID>-<slug>.md             one card per task
  content/
    00-README.md                      index by role
    00-CONTENT-STRATEGY.md            pillars, funnel, distribution, measurement
    01-WEBSITE-CONTENT-PLAN.md        products, services, categories, blog
    02-EDITORIAL-CALENDAR.csv         dated website/blog pieces
    03-BLOG-REFRESH-QUEUE.csv         prioritised existing pages
    04-SOCIAL-MEDIA-PLAN.md           platforms, limits, pillars, UTM, measurement
    05-SOCIAL-CALENDAR.csv            deterministic slots from dsocial
    GBP-OPTIMISATION-PLAN.md          read BEFORE the post plan
    06-GBP-POST-PLAN.md               30-day posts/photos
```

## Issue register columns

`ID, Epic, Priority, Title, Evidence, Source, Affected URLs, Proposed fix, Owner role, Effort,
Depends on, Acceptance criteria, Verify, Due, State`

## Issue card fields

ID, epic, priority, owner role, effort, state, depends on / blocks, evidence class, source artifact,
affected assets, fix, acceptance criteria, verification method, notes. Cards for every task;
no hidden work.

## Decision log fields

ID, decision, options, recommendation, blocks, owner, needed by, status. A decision is only
DECIDED when it has a date, exact choice, reason, consequences and evidence.

## Changelog fields

Date, task ID, actor, surface, URLs/scope, before → after, evidence path, verified by.
Corrections are new rows, not edits. An empty log must say so explicitly.
