# 可选报告输出

## Ownership
- **Layer:** 10-workflow
- **Load when:** 用户明确要求在 slides 之外，再输出 Word/report/memo 版本
- **对应生命周期模块:** 模块 5「PPT 生产、QA 与交付闭环」
- **Owns:** 从已完成的 deck 逻辑出发，生成报告式交付物的可选 handoff
- **Does not own:** slide 渲染规则、图表 grammar、通用包 onboarding

## Goal
把已经在 deck 里成立的逻辑，平稳转成报告式交付物，而不是重新发明一套叙事。

## Use only after
- 核心问题结构化已经完成
- dummy pages 已经稳定
- 主要分析页面已经生成，或至少已经被稳定定义

## Output shape
报告必须复用 deck 里已经成立的同一套逻辑：
- problem statement
- key findings
- supporting evidence
- recommendations
- appendix / sources（按需）

## 与 deck 交付的关系
- 先完成主 deck 的 storyline、analysis pages 和 QA
- 再把已经成立的判断转写成 Word-style report、summary memo 或 document 版本
- 不要为了写报告而改写 deck 已经成立的核心判断

## 与 V6 page-spec 的关系
- `expected_output` 可以在默认 `deck.pptx` 之外，扩展到报告型交付槽位
- 如果任务最终需要交付文档版，优先把 deck 逻辑收稳，再补 `handoff-notes.md` 或报告材料
- 文档版是 deck 的延展，不是与 deck 并列的一套新逻辑

## Rule
不要默认主动提供这条输出链。

只有在用户明确要 Word-style report、summary memo 或 document version 时，才加载这份文件。
