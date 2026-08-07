# Dummy Pages（占位页规划）

## Ownership
- **Layer:** 10-workflow
- **Load when:** STEP 4 到 STEP 5
- **对应生命周期模块:** 模块 4「综合洞察与思路撰写」
- **Owns:** 把假设与判断转成 page spec
- **Does not own:** 低层渲染修补、历史教程细节

## Goal
把每一个假设或关键判断，转成可以跨会话延续的 page-level spec。

## Sequence
1. 把页面标题写成一个结论句，而不是主题词。
2. 选择 page archetype。
3. 标记 dependency type。
4. 定义 comparison type、chart candidate、data requirements 和 sources。
5. 决定该页主要依赖 Excel 数据、文本结构，还是两者都需要。

## Required supporting files
- `../30-grammar/v5-headline-grammar.md`
- `../30-grammar/v5-page-archetypes.md`
- `../30-grammar/layouts.md`
- `page-dependencies.md`
- 如果从结论一眼就能看出图表类型，尽早加载 `../30-grammar/v5-comparison-to-chart.md`

## Dummy page spec template
```markdown
## Page X: [conclusion headline]

**Dependency（依赖类型）:** ✅ 独立 / ⏩ 依赖前页 / ⏪ 依赖后页 / 📄 需要文档
**Page archetype（页面原型）:** single-chart / split-explainer / dense-table / process / roadmap / summary
**Comparison type（比较类型）:** trend / ranking / composition / driver / relationship / roadmap / non-quant structure
**Chart candidate（图表候选）:** ...
**Data needs（数据需求）:** ...
**Sources（来源）:** ...
**Excel sheet（工作表）:** ...
**Notes（备注）:** ...
```

## Quality bar
- 一页只承载一个主判断
- 标题与页面结构匹配
- 依赖关系是显式的
- 数据需求具体到足以启动检索和分析
- 这份 spec 完整到足以在后续会话里继续推进
