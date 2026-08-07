# 交付循环

## Ownership
- **Layer:** 10-workflow
- **Load when:** STEP 6 到 STEP 9
- **对应生命周期模块:** 模块 5「PPT 生产、QA 与交付闭环」
- **Owns:** 逐页生成的执行循环与 QA handoff
- **Does not own:** 视觉细则本身，也不直接拥有图表 grammar 本身

## Goal
一页一页生成和修正页面，让上下文保持稳定，并确保每一页过完 QA 再进入下一页。

## Loop
1. 检查当前页的 dependency readiness。
2. 从 Dummy Pages 读取当前页的 page spec。
3. 选择 comparison type 和图表逻辑。
4. 只收集当前页真正需要的证据。
5. 需要时，把数据和来源记录进 Excel workbook。
6. 生成当前页。
7. 跑基础渲染 QA 和咨询页面 QA。
8. 暂停、确认，再进入下一页。

## Default loads at this stage
- `../20-rendering/excel-data-spec.md`
- `../20-rendering/ppt-v4-specs.md`
- `../20-rendering/ppt-v4-config.yaml`（只有版式常量重要时）
- `../20-rendering/ppt-v4-checklist.md`
- `../30-grammar/v5-comparison-to-chart.md`
- `../30-grammar/v5-think-cell-patterns.md`
- `../30-grammar/v5-quality-checklist.md`
- `../30-grammar/v5-advanced-chart-patterns.md`（只在高级图表页面时）

## Iteration rules
- 一次只推进一页，不要整套页面一起做
- 先做 dependency check，再做搜索和取证
- 页面数据旁边要保留 source URL 或来源说明
- 同时跑渲染 QA 和咨询页面 QA
- 如果页面太密，优先拆页或重构，不要无限缩小元素

## Optional extension
如果用户明确要 Word / report 输出，再加载 `delivery-summary.md`。
