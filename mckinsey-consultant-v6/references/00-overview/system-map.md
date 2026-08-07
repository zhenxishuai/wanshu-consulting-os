# System Map

```text
Business Problem
→ Hypothesis Tree
→ Dummy Pages
→ Page Spec
→ Render Router
→ Renderer Adapter
→ QA Gate
→ Delivery Pack
```

## Stage meanings
- `Hypothesis Tree` = the structured issue-tree and testable-claim layer that turns the business problem into analyzable directions.
- `Dummy Pages` = page-level draft specs derived from hypotheses and storyline.
- `Page Spec` = the explicit cross-backend contract V6 uses as its middle language.
- `Render Router` = the rules that choose which backend chain should handle a page.
- `Renderer Adapter` = the backend-specific execution interface, not the business workflow itself.
- `QA Gate` = V6-owned policy gate that evaluates backend output and handoff state.
- `Delivery Pack` = the final deck, workbook, spec, and QA artifacts prepared for handoff.

## Kernel
- owns spec, routing, QA policy, and delivery rules

## Render adapters
- mck_ppt_adapter
- clean_slides_adapter
- template_layout_adapter
- prodeck_adapter

## Semantic reference input
- think_cell_semantics
