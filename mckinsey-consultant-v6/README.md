# McKinsey Consultant V6

V6 是技术内核层。

它不是默认的人类入口，也还不替代 `mckinsey-consultant-11`。
它的职责是把 page spec、routing、QA 和 runtime 这类低层合同整理清楚。

## 它主要沉淀什么
- page spec
- render router
- QA gate
- adapter boundaries
- runtime bridge

## 它不负责什么
- 不负责重新讲一遍完整咨询项目流程
- 不负责取代稳定工作流资产层
- 不负责作为默认公开入口

## 目录理解
- `10-contracts/`：page spec 和跨 adapter 合同
- `20-routing/`：渲染路由与 fallback 规则
- `30-adapters/`：适配层边界与后端角色
- `40-quality/`：QA gate 与 warning 语义
- `90-appendix/`：迁移说明和非默认运行材料
- `runtime/`：早期可执行桥接代码

## 怎么用
- 你只是做咨询内容、storyline、dummy pages、页面 grammar → 先看 `consulting-entry` 或 `mckinsey-consultant-11`
- 你要统一 page spec、adapter、routing、QA、runtime → 看这里

## 和另外两个目录的关系
- `consulting-entry/`：公开中文主入口
- `mckinsey-consultant-11/`：稳定工作流与页面语法资产层
- `mckinsey-consultant-v6/`：底层技术内核层
