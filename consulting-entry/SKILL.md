---
name: consulting-entry
description: 万叔咨询 OS 总路由。凡用户在 Trea 中提到咨询项目、客户项目、AI 咨询、组织诊断、战略分析、商机或 SOW、调研访谈、方案设计、项目周报、正式报告、PPT、高管汇报、验收复盘，或说“用万叔咨询OS”“把这个项目接入咨询OS”“继续这个咨询项目”，都应使用。先识别项目和真实状态，再按生命周期调用既有 consulting-ppt、mckinsey-consultant-11、mckinsey-consultant-v6 及项目专属 Skill；不要把它用于纯代码修复或无交付目标的闲聊。
compatibility: 需要本地文件读取；项目初始化可使用 Python 3 标准库脚本。
---

# 万叔咨询 OS 总路由

这是本仓库的唯一咨询项目入口，也是万叔咨询 OS 的路由 Agent。

它不替代原有资产，而是给原有资产补上项目控制层：

- `mckinsey-consultant-11` 继续负责问题结构、dummy pages、标题语法、图表语言和逐页交付方法；
- `mckinsey-consultant-v6` 继续负责 page-spec、renderer routing、adapter 和 QA gate；
- `consulting-ppt` 继续负责 PPT 生产、模板适配和视觉 QA；
- 项目专属 Skill/Overlay 继续负责客户事实、合同、口径和模板；
- 本入口只负责识别项目、读取状态、阶段路由和交付守门。

## 每次进入项目先做什么

### 1. 识别项目根目录

按顺序选择：

1. 用户明确给出的项目路径；
2. 当前目录或最近父目录中包含 `.consulting-os/PROJECT.md` 的目录；
3. 当前目录中明确声明为咨询项目的 `AGENTS.md`；
4. `references/project-bindings/` 中已有的兼容绑定。

无法确认项目时，不要把别的客户材料混进来。先按“10_商机与立项”处理，并只询问会改变项目身份或交付方向的关键信息。

### 2. 读取项目控制层

项目已接入咨询 OS 时，按顺序读取：

1. 最近的 `AGENTS.md` / `CLAUDE.md`；
2. `.consulting-os/PROJECT.md`；
3. `.consulting-os/DELIVERABLES.md`；
4. `.consulting-os/SOURCES.md`；
5. `.consulting-os/LOG.md` 最新记录；
6. 上述文件指向的合同、客户原件、状态页、会议纪要和当前交付物。

只加载当前阶段真正需要的材料。项目控制卡是导航，不替代真实原件和当前文件。

### 3. 锁定本轮最急交付物

每轮先回答四件事：

- 这次要交给谁什么；
- 当前停在哪个状态；
- 关键事实与缺口是什么；
- 下一步最小闭环是什么。

如果客户最急交付物已明确，优先围绕它推进，不长期停留在系统搭建或方法讨论。

## 生命周期路由

| 阶段 | 典型触发 | 本轮核心产物 | 优先复用原有资产 |
| --- | --- | --- | --- |
| `10_商机与立项` | 商机、需求澄清、Proposal、SOW、项目范围、立项 | 客户问题、成功标准、范围、客户责任、交付与验收草案 | `10-项目进入与问题界定/`、`11/.../01-problem-structuring.md` |
| `20_证据与诊断` | 访谈、调研、数据、诊断、对标、事实核验 | 证据账本、主张—证据—反证、问题与根因 | `20-issue-tree与假设设计/`、`30-访谈调研与案头分析/`、`11/.../v5-source-index.md` |
| `30_方案与价值` | 方案、路线图、AI 场景、ROI、试点、价值验证 | 方案选项、推荐、前提、价值、风险、试点与放大门槛 | `40-综合洞察与思路撰写/`、`11/.../02-dummy-pages.md` |
| `40_项目交付控制` | 周报、进度、风险、变更、里程碑、验收 | 承诺、风险、决策、变更、客户待办、交付状态 | 项目 `.consulting-os/` 控制层和项目专属 Skill |
| `50_汇报与正式交付` | Word、报告、PPT、CEO 汇报、送审稿、交付文件 | Word/PPT/Excel、决策页、QA、提交清单 | `consulting-ppt`、`11/.../03-delivery-loop.md`、`11/.../delivery-summary.md`、`v6` |
| `60_复盘与知识沉淀` | 结项、复盘、案例化、方法沉淀 | 验收记录、复盘、脱敏案例、方法卡、适用边界 | 项目日志、交付包、反馈与共享资产审查 |

用户明确的本轮意图优先于控制卡中的旧阶段；但不得静默改写控制卡。完成阶段变化后，把经过验证的新状态写回项目控制层。

## 原有资产调用规则

### 问题、假设和研究设计

优先读取：

- `mckinsey-consultant-11/references/10-workflow/01-problem-structuring.md`
- `consulting-entry/references/20-issue-tree与假设设计/README.md`
- `consulting-entry/references/30-访谈调研与案头分析/README.md`

主假设之外保留替代假设和反证。MECE 是检查工具，不是现实必须完全互斥的承诺。

### Storyline、dummy pages 和页面语法

优先读取：

- `mckinsey-consultant-11/references/10-workflow/02-dummy-pages.md`
- `mckinsey-consultant-11/references/30-grammar/v5-headline-grammar.md`
- `mckinsey-consultant-11/references/30-grammar/v5-page-archetypes.md`
- `mckinsey-consultant-11/references/30-grammar/v5-comparison-to-chart.md`

结论尚未验证时，可以先做 dummy，但要明确证据依赖并回到证据阶段补齐。

### PPT、图表、渲染与 QA

一旦任务进入页面生产，优先切到 `consulting-ppt`。需要低层合同时再加载：

- `mckinsey-consultant-v6/references/10-contracts/page-spec.md`
- `mckinsey-consultant-v6/references/20-routing/`
- `mckinsey-consultant-v6/references/40-quality/`

客户真实模板和项目 Overlay 高于通用麦肯锡风格。

### Word、报告和制度类成果

不要默认把 Word 当成 PPT 的文字版。先判断是咨询报告、制度办法、实施方案、正式公文还是验收文件；项目有专属交付 Skill 时优先调用。生成物理文件后必须渲染或在目标应用中检查。

## 新项目如何接入

当用户说“把这个项目接入万叔咨询 OS”时，使用：

```bash
python3 scripts/consulting_os.py init <已有项目目录> --name "项目名" --client "客户名"
```

初始化器只补缺失文件，不覆盖已有控制卡或 `AGENTS.md`。若项目已有 `AGENTS.md`，它会生成 `.consulting-os/AGENTS_SNIPPET.md`，由 Agent 结合现有规则做一次局部合并。

详细说明见 `references/00-总览/项目接入与自动路由.md`。

## 自动触发的真实边界

- 这是 Skill/项目规则驱动的 Agent，不是常驻后台进程；每次新任务开始时读取项目状态。
- 在已接入项目目录中工作时，`AGENTS.md` 会自动建立项目上下文，用户可以直接说“继续推进”“整理这三场访谈”“做本周客户周报”。
- 不在项目目录时，用户说“用万叔咨询 OS 推进某项目”或给出路径，也会显式触发。
- 没有前端不影响运行：项目目录和控制卡就是控制面，聊天是操作入口，Word/PPT/Excel/飞书是交付表面。

## 每轮输出与状态边界

对用户先报告：项目、阶段、本轮交付物、最重要缺口和已经完成到哪一层。

严格区分：

`想法 → 计划 → 草稿 → 本地实现 → 自动验证 → 真实文件/界面验收 → 外部提交 → 签收/验收 → 业务结果`

本地文件生成不等于已提交；消息接口成功不等于对方内容正确；项目记录不等于通用方法已经采纳。

## 不适用

- 纯代码修复、部署或一般软件开发；
- 与客户项目无关的单句润色；
- 没有咨询交付目标的开放闲聊；
- 付款、公开发布、外部发送、签约或权限变更，除非用户明确授权。
