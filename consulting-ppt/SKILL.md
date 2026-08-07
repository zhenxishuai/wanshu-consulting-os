---
name: consulting-ppt
description: Use when the user wants consulting-style PPT, deck, slides, page layout, chart selection, visual QA, template adaptation, or unified formatting in this workspace, especially after storyline or dummy pages are ready or when an existing deck needs consultant-style polish.
---

# 咨询PPT工厂

## Overview
这是公开的 deck 生产入口。

它负责把咨询内容变成统一风格的可交付页面。
默认先用当前麦肯锡式克制风格；一旦有项目模板库、案例页或客户标准，它们优先覆盖通用默认。

## Use when
- 出 PPT / deck / slides
- 调整排版、颜色、图表和页级 QA
- 把诊断稿、方案稿、storyline 改成咨询风格页面
- 基于现有 deck 继续补页、改页、统一版式
- 用户给了模板库、案例页、参考文件，希望作为默认排版基线

## Working rule
1. 先判断输入是原始素材、storyline、dummy pages，还是现成 deck。
2. 如果还没到页级生产，就回 `consulting-entry` 补前置阶段。
3. 默认视觉和图表规则优先读取：
   - `mckinsey-consultant-11/references/20-rendering/design-system.md`
   - `mckinsey-consultant-11/references/30-grammar/v5-comparison-to-chart.md`
   - `mckinsey-consultant-11/references/30-grammar/v5-think-cell-patterns.md`
   - `mckinsey-consultant-11/references/30-grammar/v5-quality-checklist.md`
4. 需要 page spec、routing、adapter、runtime 时，再下钻 `mckinsey-consultant-v6`。
5. 有项目模板库或案例页时，项目模板优先于通用默认。

## Load first
- `references/00-总览/PPT生产地图.md`
- `references/00-总览/模板库接入规则.md`

## Do not use
- 问题界定
- issue tree
- 纯研究和访谈设计
- 没有 deck 目标的开放式分析
