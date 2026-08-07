# Consulting PPT

这是管理咨询体系里公开的 PPT 生产入口。

它不负责重新定义问题，也不负责重讲一遍完整咨询流程。
它负责把 storyline、dummy pages、诊断稿或现有 deck 做成统一风格的可交付 PPT。

## 它主要沉淀什么
- 默认麦肯锡式颜色、版式和图表表达
- 页级生产顺序
- deck QA 与修正
- 模板库、案例页和项目默认版式接入
- 对 `mckinsey-consultant-11` 与 `mckinsey-consultant-v6` 的 PPT 向导式封装

## 它不负责什么
- 不负责问题界定和 issue tree
- 不负责替代 `consulting-entry` 做项目主控
- 不负责单独承载全部底层 runtime 规则

## 推荐怎么用
- 还不知道项目现在该推进哪一步 → 先去 `consulting-entry`
- 已经要出页、调版、做图表、过 QA → 直接用这里
- 要直接改 page spec、routing、adapter、runtime → 继续下钻 `mckinsey-consultant-v6`

## 当前默认风格
当前默认先继承已有咨询页设计系统：
- `mckinsey-consultant-11/references/20-rendering/design-system.md`
- `mckinsey-consultant-11/references/30-grammar/v5-think-cell-patterns.md`
- `mckinsey-consultant-11/references/30-grammar/v5-quality-checklist.md`

后续当你给出自有或已获授权的金标准案例、模板库或客户标准页时，这里会把它们提炼成更高优先级的项目默认版式。
