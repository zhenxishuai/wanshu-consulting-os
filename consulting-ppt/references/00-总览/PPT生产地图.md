# PPT 生产地图

## 这个入口解决什么
这个入口解决的是“已经到了页级生产，要怎么稳定做出咨询风格 deck”。

它默认把 PPT 工作分成四段：
1. 判断输入状态
2. 补页面结构
3. 生成与修正页面
4. 过 QA 并交付

## 先判断输入状态
常见输入有四类：
- 原始素材
- storyline
- dummy pages
- 现成 deck

判断规则：
- 只有原始素材，还没有结构 → 回 `consulting-entry` 或模块 4
- 已有 storyline / dummy → 直接进入页级生产
- 已有 deck 但风格不统一 → 直接做版式、图表和 QA 修正

## 当前默认设计系统
当前默认先继承这些已有资产：
- `mckinsey-consultant-11/references/20-rendering/design-system.md`
- `mckinsey-consultant-11/references/10-workflow/03-delivery-loop.md`
- `mckinsey-consultant-11/references/30-grammar/v5-headline-grammar.md`
- `mckinsey-consultant-11/references/30-grammar/v5-page-archetypes.md`
- `mckinsey-consultant-11/references/30-grammar/v5-comparison-to-chart.md`
- `mckinsey-consultant-11/references/30-grammar/v5-think-cell-patterns.md`
- `mckinsey-consultant-11/references/30-grammar/v5-quality-checklist.md`
- `mckinsey-consultant-v6/references/10-contracts/page-spec.md`
- `mckinsey-consultant-v6/references/20-routing/render-router.md`

## 典型输出
- page spec
- deck.pptx
- qa-report
- handoff notes

## 入口边界
- 要判断项目现在该推进哪一步 → `consulting-entry`
- 要稳定复用方法层和页面语法 → `mckinsey-consultant-11`
- 要碰到底层合同和运行时 → `mckinsey-consultant-v6`
