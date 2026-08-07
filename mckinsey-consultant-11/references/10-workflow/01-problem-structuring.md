# 问题结构化

## Ownership
- **Layer:** 10-workflow
- **Load when:** STEP 1 到 STEP 3
- **对应生命周期模块:** 模块 1「项目进入与问题界定」与模块 2「Issue Tree 与假设设计」
- **Owns:** 问题边界、issue tree、假设、研究准备
- **Does not own:** 页面语法、渲染规则、PPT QA

## Goal
在任何页面设计开始之前，先把业务问题变成一个可操作的咨询结构。

## Sequence
1. 定义问题边界。
2. 搭一个 2-3 层的 issue tree。
3. 形成假设，并写清楚什么证据会支持或证伪它。
4. 在进入页面设计前，先记录候选数据源、案例源和研究路径。

## Output contract
这一阶段的结果必须能够跨会话延续，而不是只适用于当前一轮对话。

```markdown
## Problem Definition（问题定义）
### Is
- ...
### Is not
- ...

## Issue Tree（问题树）
- Lv1
  - Lv2
    - Lv3

## Hypotheses（假设）
- H1
- H2
- H3

## Evidence Needed（所需证据）
- data point
- case
- benchmark
```

## Loading guidance
- 如果需要更深的 MECE / issue-tree 方法细节，只在必要时再加载 `../90-archive/methodology.md`。
- 这一阶段不要提前加载页面语法或渲染文档。

## Quality bar
- 问题边界是明确的
- issue tree 足够 MECE，能指导后续研究
- 假设是可验证的
- 证据清单具体到足以驱动后续 dummy pages
