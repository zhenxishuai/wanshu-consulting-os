# Page Spec（页面规格合同）

## 六组字段
1. Identity & Role（身份与角色）
2. Content & Claim（内容与主张）
3. Structure & Headline（结构与标题）
4. Data & Sources（数据与来源）
5. Rendering & Template（渲染与模板）
6. QA & Readiness（质检与就绪状态）

## Ownership rule
这个文件定义 V6 的 canonical page-spec interface。

当你需要确认下面这些内容时，都以这里为唯一准绳：
- 字段名
- 字段类型
- routing / gating 字段允许的取值
- 每个字段归哪个阶段拥有

## Field semantics

| 字段 | 类型 | 允许值 / 含义 | 必填? | 归属 |
|---|---|---|---|---|
| `slide_id` | string | 唯一页面 id，例如 `s-01` | yes | planner |
| `section_id` | string | 所属 section id | yes | planner |
| `page_role` | enum | `cover`, `section-cover`, `body`, `summary`, `appendix` | yes | planner |
| `page_type` | enum | `single-chart`, `split-explainer`, `dense-table`, `process`, `roadmap`, `summary`, `matrix`, `appendix-table` | yes | planner |
| `title` | string | 页面可见标题 | yes | planner |
| `claim` | string | 这一页的主判断 | yes | planner |
| `so_what` | string | 这条判断对管理层意味着什么 | yes | planner |
| `headline_pattern` | enum | `trend`, `comparison`, `driver`, `action`, `path`, `summary` | yes | planner |
| `supporting_points` | list[string] | 支撑 bullet 或子判断 | no | planner |
| `comparison_type` | enum | `trend`, `ranking`, `composition`, `driver`, `relationship`, `distribution`, `timeline`, `non-quant-structure` | yes | planner |
| `chart_candidate` | string | 首选图表或结构候选 | no | planner |
| `data_requirements` | list[string] | 渲染这页所需事实 | no | planner |
| `source_requirements` | list[string] | 所需来源类型或 provenance 要求 | no | planner |
| `footnotes` | list[string] | 脚注或来源说明 | no | planner |
| `renderer` | enum | `mck_ppt_adapter`, `clean_slides_adapter`, `template_layout_adapter`, `prodeck_adapter`, `think_cell_semantics`, `unassigned`；表示这页的主后端或语义阶段，后续 routing 可以追加衍生阶段，例如 semantic pre-pass 或 manual polish | yes | router |
| `template_sensitive` | boolean | 是否要求严格贴模板 | yes | planner |
| `table_density` | enum | `low`, `medium`, `high` | yes | planner |
| `chart_complexity` | enum | `low`, `medium`, `high` | yes | planner |
| `manual_polish_needed` | boolean | 渲染后是否还需要人工微调 | yes | planner |
| `dependency_type` | enum | `independent`, `forward`, `backward`, `requires-doc` | yes | planner |
| `depends_on` | list[string] | 依赖的上游 slide id 或 artifact id | no | planner |
| `requires_doc` | list[string] | 渲染前必须具备的文档 | no | planner |
| `ready_to_render` | boolean | router 阶段判断是否已具备渲染条件 | yes | router |
| `qa_profile` | enum | `standard`, `template-critical`, `chart-critical`, `table-critical`, `exec-summary` | yes | router |
| `must_pass_checks` | list[string] | 允许值：`render-complete`, `title-valid`, `claim-present`, `source-present`, `template-fit`, `chart-fit`, `table-fit`, `delivery-pack-ready`；如果 authoring 阶段省略，可先按 `qa_profile` 推导，但在进入 routing 前必须具体化 | no in authoring / yes at routing | router |
| `expected_output` | list[string] | 允许值：`deck.pptx`, `data.xlsx`, `deck-spec.yaml`, `qa-report.md`, `handoff-notes.md`, `manual-polish-queue.md`；页面级默认值是 `deck.pptx`，除非该页明确贡献给其它输出槽位 | yes | planner + router |

## QA defaults by profile
- `standard` → `render-complete`, `title-valid`, `claim-present`, `source-present`
- `template-critical` → `render-complete`, `title-valid`, `claim-present`, `source-present`, `template-fit`
- `chart-critical` → `render-complete`, `title-valid`, `claim-present`, `source-present`, `chart-fit`
- `table-critical` → `render-complete`, `title-valid`, `claim-present`, `source-present`, `table-fit`
- `exec-summary` → `render-complete`, `title-valid`, `claim-present`, `source-present`

## State rule
- `ready_to_render` 是 pre-render 的 routing 状态。
- QA 不拥有这个字段。
- QA 可以验证 readiness 判断是否合理，但 QA 的 verdict 应通过 QA contract 表达，而不是直接改写 page-spec 语义。
- 如果实例里省略了 `must_pass_checks`，就按上面的 `qa_profile` 默认规则补全。

Schema（字段名必须保持完全一致）:
```yaml
slide_id:
section_id:
page_role:
page_type:
title:
claim:
so_what:
headline_pattern:
supporting_points:
comparison_type:
chart_candidate:
data_requirements:
source_requirements:
footnotes:
renderer:
template_sensitive:
table_density:
chart_complexity:
manual_polish_needed:
dependency_type:
depends_on:
requires_doc:
ready_to_render:
qa_profile:
must_pass_checks:
expected_output:
```
