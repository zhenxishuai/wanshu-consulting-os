# template_layout_adapter

## Purpose
This adapter preserves template and master-slide fidelity.

Use it when the page must respect a client or corporate template and route content into real placeholders.

## Input contract
This adapter primarily consumes:
- `slide_id`
- `title`
- `claim`
- `page_type`
- `template_sensitive`
- `source_requirements`
- `footnotes`
- router-resolved `must_pass_checks`

## Output contract
It returns to V6:
- `render_results[]`
- `renderer_used: template_layout_adapter`
- template-faithful render output for the chosen `expected_output_slot`
- warnings and fallback metadata when needed

## Do not use for
- default McKinsey rendering when no template fidelity is required
- dense table schema generation that belongs to `clean_slides_adapter`
- post-render manual polish work that belongs to `prodeck_adapter`
