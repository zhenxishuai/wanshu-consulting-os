# Adapter Selection（适配器选择）

| Condition（条件） | Primary adapter（主适配器） | Why（原因） |
|---|---|---|
| template-sensitive 页面 | `template_layout_adapter` | placeholder 和母版保真 |
| 高密度结构化表格 | `clean_slides_adapter` | schema-driven 的表格输出 |
| 默认咨询页面 | `mck_ppt_adapter` | 稳定的 McKinsey 风格默认渲染 |
| 高复杂度图表 | `think_cell_semantics` + 选定 renderer | 先定图表 grammar，再定最终渲染 |
| 最后的人工修饰 | `prodeck_adapter` | 渲染之后再 polish |

## Selection notes
- `think_cell_semantics` 先塑造图表决策，再进入最终 renderer。
- `prodeck_adapter` 只在需要人工 polish 时追加在渲染之后。
- 如果没有特殊条件，默认路由到 `mck_ppt_adapter`。
