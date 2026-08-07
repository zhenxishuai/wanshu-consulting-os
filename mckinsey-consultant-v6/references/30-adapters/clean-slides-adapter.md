# clean_slides_adapter

## Purpose
This adapter handles dense, structured table pages.

Use it when the page is schema-heavy and the row/column structure matters more than freeform slide composition.

## Input contract
This adapter primarily consumes:
- `slide_id`
- `title`
- `claim`
- `page_type`
- `table_density`
- `data_requirements`
- `source_requirements`
- router-resolved `expected_output`

## Output contract
It returns to V6:
- `render_results[]`
- `renderer_used: clean_slides_adapter`
- structured table-oriented output for the chosen `expected_output_slot`
- warnings and fallback metadata when needed

## Do not use for
- primary visual/chart rendering where chart semantics drive the page
- strict template/master fidelity work that belongs to `template_layout_adapter`
- post-render manual polish work that belongs to `prodeck_adapter`
