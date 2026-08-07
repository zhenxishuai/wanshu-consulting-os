| Source | V6 role key | Role in V6 | Keep external or absorb? |
|---|---|---|---|
| Mck-ppt-design-skill | mck_ppt_adapter | default rendering backend plus backend-specific QA execution | external runtime, absorb contract into `10-contracts/` and QA rules into `40-quality/` |
| clean-slides | clean_slides_adapter | dense-table backend | external runtime, absorb schema into `10-contracts/` |
| pptx-from-layouts-skill | template_layout_adapter | template-faithful backend | external runtime, absorb layout-plan ideas into `10-contracts/` and `20-routing/` |
| ProDeck | prodeck_adapter | manual polish taxonomy | external runtime, absorb operation taxonomy into `30-adapters/` and `40-quality/` |
| think-cell-library | think_cell_semantics | semantic chart-reference input, not a direct render backend | keep external, absorb only chart semantics into `30-adapters/` |
