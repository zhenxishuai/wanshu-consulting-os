# 壹步咨询 OS

一个面向管理咨询顾问、AI 咨询操盘手和企业项目交付者的开源项目级 Agent OS。

它不替你“自动做完咨询”，而是让 AI 每次进入项目时先读项目事实、交付状态和证据，再路由到问题界定、调研诊断、方案设计、项目控制、正式汇报或复盘沉淀。

> 第一次使用请从 [START_HERE.md](START_HERE.md) 开始。不会命令行也能用。

## 它解决什么

- 不同聊天之间，AI 不再每次从零理解项目；
- 客户原件、事实、判断、建议和待确认事项分开管理；
- 草稿、本地成品、已提交、已签收和已验收不再混为一谈；
- 原有咨询方法、PPT 生产与 QA 能力按阶段调用，不一次塞给 Agent；
- 每个客户项目保留自己的口径，共享方法不被客户内容污染。

## 三种用法

### 1. WorkBuddy 等无代码工具

下载本仓库 ZIP，向 Agent 上传：

1. `START_HERE.md`
2. `consulting-entry/SKILL.md`
3. 你的项目材料

然后说：

> 请按壹步咨询 OS 接入这个项目。先识别项目阶段、最急交付物、事实缺口和下一步最小闭环，不要直接做整套 PPT。

### 2. Codex / Claude Code 等本地 Agent

```bash
git clone https://github.com/zhenxishuai/wanshu-consulting-os.git
cd wanshu-consulting-os
python3 scripts/consulting_os.py init <项目目录> --name "项目名" --client "客户名"
```

以后从该项目目录开启任务，直接说“继续推进这个项目”即可。

### 3. 只复制一段提示词

无法上传仓库时，复制 [START_HERE.md](START_HERE.md) 中的“通用启动词”，再上传客户材料。这种方式能使用工作法，但没有项目控制卡和跨会话状态回读。

## 壹步咨询方法论

公开版采用“[五真工作法](docs/壹步咨询方法论.md)”：

1. 真问题：从客户要做什么决策开始；
2. 真证据：让结论能回到原件、访谈和数据；
3. 真方案：同时讲价值、成本、风险和成立条件；
4. 真交付：交付物、状态和验收证据分层；
5. 真沉淀：脱敏、复盘、审核后再复用。

它贯穿六段咨询价值链：商机与立项 → 证据与诊断 → 方案与价值 → 项目交付控制 → 汇报与正式交付 → 复盘与知识沉淀。

## 架构

```text
consulting-entry/                 # 唯一项目入口与生命周期路由
├── references/                  # 问题界定、研究、洞察、交付方法
consulting-ppt/                   # PPT 生产、模板适配、视觉 QA
mckinsey-consultant-11/           # 兼容的结构化咨询与页面资产层
mckinsey-consultant-v6/           # page spec、渲染路由、QA 技术内核
scripts/consulting_os.py          # 项目接入和状态检查
tests/                            # 最小回归检查
```

新项目接入后只增加一个轻量控制层：

```text
客户项目/
├── AGENTS.md
└── .consulting-os/
    ├── PROJECT.md                # 项目、阶段、本轮目标
    ├── DELIVERABLES.md           # 承诺、交付、状态、验收
    ├── SOURCES.md                # 原件、访谈、外部证据、缺口
    └── LOG.md                    # 决定、风险、变更、反馈
```

初始化器只补缺失文件，不覆盖已有 `AGENTS.md` 或控制卡。

## 自动读取的边界

这不是常驻后台进程。支持项目规则的 Agent 会在每次新任务开始时读取项目目录；仅支持上传文件的工具，需要你把入口文件和项目材料一并上传。没有前端不影响使用：项目目录是控制面，聊天是操作入口，Word/PPT/Excel/飞书是交付表面。

## 验证

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s mckinsey-consultant-v6/runtime/tests
```

## 公开边界

- 本项目与 McKinsey & Company 无关联、无背书；相关名称仅用于说明兼容的历史模块和通用咨询表达风格。
- 公开仓库不包含客户材料、客户项目 binding、第三方 PPTX 或版权状态不清晰的样例。
- 请只把脱敏或已获授权的项目材料交给 Agent；对外发送、公开发布、签约和付款仍需人工授权。

详细说明见 [NOTICE.md](NOTICE.md)。项目代码与原创文档采用 MIT License；第三方兼容资产保留其原许可。
