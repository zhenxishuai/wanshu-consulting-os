---
name: mckinsey-consultant-11
description: Use when the current task is already inside the stable consulting workflow layer in this workspace and you need specific problem-structuring, dummy-page, page-grammar, or delivery-loop references behind consulting-entry.
license: MIT
metadata:
  author: Qianru Tian
  email: fleurytian@gmail.com
  social: 小红书@如宝｜AI&Analytics
  GitHub: fleurytian
  version: "5.1-structured"
  last_updated: "2026-05-06"
  architecture: "Stable workflow assets behind consulting-entry"
---

# McKinsey Consultant 11

## Overview
这是当前最稳定的咨询工作流与页面语法资产层。

默认情况下，公开入口应该先看 `consulting-entry`。
如果任务已经进入 deck 生产、排版、图表和页级 QA，公开入口应先看 `consulting-ppt`。
只有当任务已经进入稳定咨询工作流阶段，或者明确需要这里的分层资产时，才直接沿这里推进。

## Critical behavior rules

### 1. First-use response rule
当用户说刚添加了这个 skill，或者问它能做什么时，用下面这 4 行回复：

```text
我看到你添加了 mckinsey-consultant-11 skill。
这是稳定资产层，通常我会先走 consulting-entry。

你要我先介绍结构，还是直接推进当前咨询问题？
```

不要扩写。
不要直接变成长问卷。

### 2. Clarification rule
- 只问推进当前步骤所需的 1-2 个问题。
- 不要一次丢整套需求清单。

### 3. Start rule
- 在用户明确要开始之前，不要直接跳进完整工作流。

## What this skill owns
这个文件负责：
- 触发语境
- 首次响应行为
- 稳定工作流顺序
- 每一步该加载哪些 reference
- dependency-aware continuation

这个文件不负责：
- 低层 runtime 细节
- 重复讲视觉规范
- 重复讲所有图表语法细节
- 重复讲全部历史背景

导航总入口：
- `references/00-index/reference-map.md`

## Workflow at a glance

```text
Phase 1  问题结构化
STEP 1   定义边界
STEP 2   搭 Issue Tree
STEP 3   形成假设

Phase 2  页面规划
STEP 4   把假设转成结论标题
STEP 5   生成 Dummy Pages 与依赖关系

Phase 3  交付循环
STEP 6   按页补证据
STEP 7   生成页面与工作簿
STEP 8   可选 Word / report 输出
STEP 9   迭代修正
```

## Load matrix

| 当前在做什么 | 应加载哪些文件 |
|---|---|
| 导航 / ownership | `references/00-index/reference-map.md` |
| STEP 1-3 问题结构化 | `references/10-workflow/01-problem-structuring.md` |
| STEP 4-5 dummy pages | `references/10-workflow/02-dummy-pages.md`, `references/10-workflow/page-dependencies.md`, 需要时再加载 `references/30-grammar/` |
| STEP 6-9 交付循环 | `references/10-workflow/03-delivery-loop.md`, 需要时再加载 `references/20-rendering/` 与 `references/30-grammar/` |
| 追源 | `references/00-index/v5-source-index.md` |
| 仅当明确需要历史背景 | `references/90-archive/*` |

## Phase guide

### STEP 1-3：问题结构化
目标：把业务问题变成可用的咨询结构。

加载：
- `references/10-workflow/01-problem-structuring.md`

只有在需要更深的 MECE / issue tree 方法细节时，再加载：
- `references/90-archive/methodology.md`

预期产出：
- problem boundary
- issue tree
- hypotheses
- evidence needed

### STEP 4-5：Dummy Pages
目标：把假设转成 page-level spec。

加载：
- `references/10-workflow/02-dummy-pages.md`
- `references/10-workflow/page-dependencies.md`
- `references/30-grammar/v5-headline-grammar.md`
- `references/30-grammar/v5-page-archetypes.md`
- `references/30-grammar/layouts.md`

### STEP 6-7：Delivery loop
目标：一页一页把 deck 做出来。

加载：
- `references/10-workflow/03-delivery-loop.md`
- `references/20-rendering/excel-data-spec.md`
- `references/20-rendering/ppt-v4-specs.md`
- `references/20-rendering/ppt-v4-config.yaml`（只有常量重要时）
- `references/20-rendering/ppt-v4-checklist.md`
- `references/30-grammar/v5-comparison-to-chart.md`
- `references/30-grammar/v5-think-cell-patterns.md`
- `references/30-grammar/v5-quality-checklist.md`
- `references/30-grammar/v5-advanced-chart-patterns.md`（只有复杂图表时）

核心规则：
- 一次做一页，不要整套页面一起硬上

### STEP 8：Optional report output
只有用户明确要 Word / report 时才加载：
- `references/10-workflow/delivery-summary.md`

### STEP 9：Iteration and repair
按需加载：
- `references/20-rendering/troubleshooting.md`
- `references/20-rendering/ppt-v4-specs.md`
- `references/20-rendering/ppt-v4-checklist.md`
- `references/30-grammar/` 下需要的文件

## Dependency-aware continuation
依赖逻辑在：
- `references/10-workflow/page-dependencies.md`

使用这些依赖类型：
- `✅ 独立`
- `⏩ 依赖前页`
- `⏪ 依赖后页`
- `📄 需要文档`

生成非独立页面前，先确认：
1. 依赖是否已经满足
2. 所需文档是否已经存在
3. 如果没有，明确告诉用户缺什么，以及下一条最优路径

## Canonical ownership rules
规则冲突时，优先级如下：
1. `references/20-rendering/design-system.md` 负责视觉规则
2. `references/10-workflow/page-dependencies.md` 负责依赖逻辑
3. `references/30-grammar/*` 负责标题/页面/图表语言
4. `references/90-archive/*` 只作背景

## Archive rule
不要默认加载 `references/90-archive/*`。

它们用于：
- 历史背景
- 旧版 walkthrough
- 版本比较
- 深层方法背景

## Execution checklist
结束当前轮次前确认：
- 首次响应规则在该场景下被遵守
- 只加载了当前步骤真正需要的 reference
- 标题是结论，不是主题
- 生成页面前检查了依赖
- 保持一页一页推进
- 做 PPT 时同时过了 V4 渲染 QA 和 V5 页面 QA
