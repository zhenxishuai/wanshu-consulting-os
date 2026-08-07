# prodeck_adapter

## Purpose
This adapter represents the post-render manual polish taxonomy.

Use it when a page is already renderable but still needs heading, footnote, spacing, stamp, or other presentation-layer refinement inside the final PowerPoint workflow.

## Input contract
This adapter primarily consumes:
- `slide_id`
- `title`
- `page_role`
- `manual_polish_needed`
- router-resolved render output references from earlier adapters
- QA handoff notes when polish is explicitly required

## Output contract
It returns to V6:
- `render_results[]`
- `renderer_used: prodeck_adapter`
- polish-oriented output for the chosen `expected_output_slot`
- warnings and fallback metadata when needed

## Do not use for
- primary page rendering
- template/master placeholder mapping
- dense table schema generation
- semantic chart selection work that belongs to `think_cell_semantics`
