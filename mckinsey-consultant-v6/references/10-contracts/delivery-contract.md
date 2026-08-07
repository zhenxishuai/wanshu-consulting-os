# Delivery Contract

Required outputs:
1. deck.pptx
2. data.xlsx
3. deck-spec.yaml
4. qa-report.md

Optional outputs:
- handoff-notes.md
- manual-polish-queue.md

## Delivery notes
Include file-level metadata linking to `slide_id` values and `qa-report.md` status.

## Delivery-level rule
- `delivery-pack-ready` is evaluated at the delivery-pack level, not as a default page-level QA check
- page-level outputs can contribute artifacts to the pack, but the pack verdict is decided after packaging
- delivery packaging reads package-level QA payloads, not just page-level QA payloads

## Naming rule
- filenames use kebab-case
- schema fields use snake_case
- do not invent alternate spellings for the same output or field
