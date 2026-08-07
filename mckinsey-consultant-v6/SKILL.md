---
name: mckinsey-consultant-v6
description: Use when the user needs page-spec, routing, QA-gate, adapter, or runtime-bridge rules for consulting deck generation across multiple backends in this workspace.
---

# McKinsey Consultant V6

## Overview
这是技术内核层。

只有当任务明确涉及 page spec、routing、QA gate、adapter 或 runtime bridge 时，才应该优先加载这里。
如果用户只是做咨询问题定义、dummy pages 或页面 grammar，默认应先走 `consulting-entry` 或 `mckinsey-consultant-11`。

## Load order
1. `references/00-overview/system-map.md`
2. `references/00-overview/source-map.md`
3. `references/10-contracts/page-spec.md`
4. `references/20-routing/render-router.md`
5. `references/20-routing/adapter-selection.md`
6. `references/40-quality/`

## Rule
在 page spec 没说清楚之前，不要直接跳进具体 backend 逻辑。

## What this package owns
- canonical page spec
- render router
- fallback rules
- adapter boundaries
- QA gate
- runtime bridge

## Phase 2 note
`runtime/` 下已经有默认 `mck_ppt_adapter` 主链路的早期桥接代码。
这说明它已经是技术内核，但还不该替代稳定工作流入口。
