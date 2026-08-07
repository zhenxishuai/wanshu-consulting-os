# mck_ppt_adapter

## Purpose
This is the default McKinsey-style rendering backend.

Use it for standard consulting pages when no stronger template or table constraint takes priority.
It is also the most QA/autofix-friendly rendering path in V6.

## Input contract
This adapter primarily consumes:
- `slide_id`
- `title`
- `claim`
- `page_type`
- `comparison_type`
- `data_requirements`
- `source_requirements`
- `footnotes`
- `template_sensitive`
- `manual_polish_needed`
- router-resolved `must_pass_checks`

## Output contract
It returns to V6:
- `render_results[]`
- `renderer_used: mck_ppt_adapter`
- slide-linked render output for the chosen `expected_output_slot`
- warnings and fallback metadata when needed

## Do not use for
- pages that require strict template/master fidelity
- dense structured table pages that are better served by `clean_slides_adapter`
- semantic-only chart pre-pass work that belongs to `think_cell_semantics`
- post-render manual polish work that belongs to `prodeck_adapter`
