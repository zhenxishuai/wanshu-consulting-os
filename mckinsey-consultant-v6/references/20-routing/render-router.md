# Render Router（渲染路由）

## Purpose
这个文件定义 V6 的路由顺序。

路由决策必须由字段驱动。
不要凭偏好随手选 backend。

## Decision order
1. `template_sensitive: true` → `template_layout_adapter`
2. `table_density: high` → `clean_slides_adapter`
3. `chart_complexity: high` → 先走 `think_cell_semantics`，再决定最终 renderer
4. 否则 → `mck_ppt_adapter`
5. 如果 `manual_polish_needed: true` → 追加 `prodeck_adapter`

## Chain rule
- page-spec 里的 `renderer` 表示主后端或主语义阶段。
- routing 可以在主选择之后追加衍生阶段。
- `think_cell_semantics` 是 semantic pre-pass，不是默认最终 renderer。
- `prodeck_adapter` 是渲染后的 polish 阶段，不是主 renderer。

## Router output shape
路由结果应该明确输出：
- primary route
- optional semantic pre-pass
- optional post-render polish
- qa_profile
- must_pass_checks

## Examples
- template-sensitive 的高管页 → `template_layout_adapter`
- 高密度 benchmark table → `clean_slides_adapter`
- 标准咨询内容页 → `mck_ppt_adapter`
- 复杂图表页 → `think_cell_semantics` + 选定 renderer
- 需要人工润色的 summary 页 → 主 renderer + `prodeck_adapter`
