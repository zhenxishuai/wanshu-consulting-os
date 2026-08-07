# 模块 5：PPT 生产、QA 与交付闭环

## 这个模块管什么
这个模块负责把思路真正变成可交付的 deck，并完成 QA、汇报和交接。

在项目层，`consulting-entry` 负责判断什么时候该进入这里。
进入这里之后，默认的人类 PPT 入口优先是 `consulting-ppt`。

先解决：
- 每一页的 page spec 是什么
- 用什么渲染路由和 adapter
- QA 要卡什么
- 汇报时怎么讲
- 后续怎么交接和复盘

## 典型产出
- page spec
- deck.pptx
- data.xlsx
- qa-report
- handoff notes

## 优先复用的现有资产
- `consulting-ppt/SKILL.md`
- `mckinsey-consultant-11/references/10-workflow/03-delivery-loop.md`
- `mckinsey-consultant-11/references/20-rendering/design-system.md`
- `mckinsey-consultant-11/references/20-rendering/ppt-v4-checklist.md`
- `mckinsey-consultant-11/references/30-grammar/v5-quality-checklist.md`
- `mckinsey-consultant-v6/references/10-contracts/page-spec.md`
- `mckinsey-consultant-v6/references/20-routing/render-router.md`
- `mckinsey-consultant-v6/references/20-routing/adapter-selection.md`
- `mckinsey-consultant-v6/references/40-quality/`
- `mckinsey-consultant-v6/runtime/`

## 用完之后下一步去哪
- 需要继续汇报交付和后续推进 → 在本模块闭环处理
- 如果 deck 暴露出逻辑问题 → 回模块 4
- 如果 deck 暴露出证据缺口 → 回模块 3
