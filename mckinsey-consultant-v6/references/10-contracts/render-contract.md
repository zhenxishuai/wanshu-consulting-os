# Render Contract

## Purpose
This contract defines what V6 hands to a renderer and what a renderer must hand back.

## Renderer receives
- `slide_id`
- `title` and `claim`
- `page_type` and `comparison_type`
- `data_requirements`
- `source_requirements`
- `footnotes`
- `template_sensitive`
- `manual_polish_needed`

## Pipeline note
- `renderer` in page-spec means the primary selected backend or semantic stage
- later routing may append derived stages such as `think_cell_semantics` pre-pass or `prodeck_adapter` post-render polish

## Renderer returns
- one or more `render_results`

## Return schema
```yaml
render_results:
  - slide_id:
    renderer_used:
    expected_output_slot: deck.pptx | data.xlsx | deck-spec.yaml | qa-report.md | handoff-notes.md | manual-polish-queue.md
    artifact_kind: rendered-slide | deck-fragment | workbook-fragment | metadata-only
    artifact_ref:
      path:
      format: pptx | xlsx | yaml | md | json | in-memory
    rendered_page_state:
      status: rendered | partial | deferred
    warnings:
      - code:
        message:
    fallback_used:
    fallback_code: none | template-fallback | chart-downgrade | manual-polish-required
    fallback_reason:
```

## Return-shape rule
- `renderer_used` must match one V6 adapter key
- each `render_results[]` item must carry exactly one `slide_id`
- each `render_results[]` item must carry exactly one `expected_output_slot`
- `expected_output_slot` must match one delivery-contract output name
- `artifact_kind` is required
- `artifact_ref.path` is required when an on-disk artifact exists
- `artifact_ref.format` is required and must be one of: `pptx`, `xlsx`, `yaml`, `md`, `json`, `in-memory`
- `warnings` must be a list of `{code, message}` objects
- `fallback_used` is boolean
- `fallback_code` must be one of: `none`, `template-fallback`, `chart-downgrade`, `manual-polish-required`
- `fallback_reason` is required when `fallback_used: true`
- if one page contributes to multiple output slots, the renderer returns multiple `render_results[]` items

## Artifact-name mapping
- full-deck packaging later resolves to: `deck.pptx`, `data.xlsx`, `deck-spec.yaml`, `qa-report.md`
- optional support outputs resolve to: `handoff-notes.md`, `manual-polish-queue.md`
- renderer outputs should map into those slots, not invent new final artifact names

## Ownership boundary
- V6 owns render policy and routing decisions
- each backend owns its execution details
- render output must always be traceable back to `slide_id`
