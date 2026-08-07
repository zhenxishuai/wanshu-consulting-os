# Reference Map

## Purpose
This file is the navigation index for `mckinsey-consultant-11`.

Use it to answer one question fast:
**which layer owns this rule?**

## Layer ownership

### 00-index
Owns source tracing and navigation.
- `reference-map.md`
- `v5-source-index.md`

### 10-workflow
Owns sequence, dependency handling, and cross-session continuation.
- `../10-workflow/01-problem-structuring.md`
- `../10-workflow/02-dummy-pages.md`
- `../10-workflow/03-delivery-loop.md`
- `../10-workflow/page-dependencies.md`
- `../10-workflow/delivery-summary.md`

### 20-rendering
Owns visual rules, workbook rules, and PPT repair/QA mechanics.
- `../20-rendering/design-system.md`
- `../20-rendering/excel-data-spec.md`
- `../20-rendering/ppt-v4-specs.md`
- `../20-rendering/ppt-v4-config.yaml`
- `../20-rendering/ppt-v4-checklist.md`
- `../20-rendering/troubleshooting.md`

### 30-grammar
Owns title grammar, page archetypes, chart selection, and think-cell expression rules.
- `../30-grammar/v5-headline-grammar.md`
- `../30-grammar/v5-page-archetypes.md`
- `../30-grammar/v5-comparison-to-chart.md`
- `../30-grammar/v5-think-cell-patterns.md`
- `../30-grammar/v5-advanced-chart-patterns.md`
- `../30-grammar/v5-quality-checklist.md`
- `../30-grammar/layouts.md`

### 90-archive
Owns history, onboarding, and deep background that should not load by default.
- `../90-archive/orchestrator-v5-local-snapshot.md`
- `../90-archive/methodology.md`
- `../90-archive/workflow.md`
- `../90-archive/quick-guide.md`
- `../90-archive/examples.md`
- `../90-archive/V2_vs_V3_comparison.md`
- `../90-archive/design-specs.md`
- `../90-archive/ppt-v4-quickref.md`
- `../90-archive/ppt-v4-changelog.md`

## Default loading rules
- Problem framing work → load `../10-workflow/01-problem-structuring.md`
- Dummy page design → load `../10-workflow/02-dummy-pages.md` plus needed grammar files
- Page generation / repair → load `../10-workflow/03-delivery-loop.md` plus needed rendering and grammar files
- Provenance check → load `v5-source-index.md`
- Historical background or old tutorials → only load `../90-archive/*` when explicitly needed

## Canonical ownership rules
- visual rules live in `../20-rendering/design-system.md`
- dependency rules live in `../10-workflow/page-dependencies.md`
- headline, page, and chart language live in `../30-grammar/*`
- history stays in `../90-archive/*`
