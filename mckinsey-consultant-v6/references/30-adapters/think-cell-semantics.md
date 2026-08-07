# think_cell_semantics

## Purpose
This adapter defines chart-type semantics before final rendering.

Use it when chart logic is the hard part: chart choice, required fields, downgrade logic, and chart-specific fallback guidance.
It is not a direct code import from `think-cell-library`.

## Input contract
This adapter primarily consumes:
- `slide_id`
- `title`
- `claim`
- `comparison_type`
- `chart_candidate`
- `chart_complexity`
- `data_requirements`
- `source_requirements`

## Output contract
It returns to V6:
- `render_results[]` or semantic routing guidance for the chosen `expected_output_slot`
- `renderer_used: think_cell_semantics`
- chart field requirements
- downgrade guidance and fallback metadata when needed

## Do not use for
- direct rendering as the default final backend
- template/master fidelity work that belongs to `template_layout_adapter`
- dense table generation that belongs to `clean_slides_adapter`
- post-render manual polish work that belongs to `prodeck_adapter`
