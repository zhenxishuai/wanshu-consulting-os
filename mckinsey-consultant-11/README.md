# McKinsey Consultant 11

这是当前最稳定的咨询工作流资产包。

现在它的定位不再是唯一公开入口，而是 `consulting-entry` 与 `consulting-ppt` 背后的稳定资产层。

## 它主要沉淀什么
- 问题结构化
- dummy pages
- page-by-page delivery loop
- 页面语法
- 图表语言
- 渲染前后质量规则

## 它不负责什么
- 不负责做唯一对外入口
- 不负责承载所有低层 contracts / routing / runtime 规则
- 不负责把整个咨询生命周期重新讲一遍

## 目录结构

```text
mckinsey-consultant-11/
├── SKILL.md
├── README.md
├── examples/
└── references/
    ├── 00-index/
    ├── 10-workflow/
    ├── 20-rendering/
    ├── 30-grammar/
    └── 90-archive/
```

## 怎么用

### 推荐情况
优先从 `consulting-entry` 进入。
如果已经明确是在做 deck 生产、排版、图表和页级 QA，优先从 `consulting-ppt` 进入。

入口会先判断你当前在咨询生命周期的哪一段，再按需调用这里的稳定资产。

### 直接进入这里的情况
只有当你已经明确知道自己要复用的是这一层稳定资产时，才直接从这里开始，例如：
- 问题结构化
- dummy pages
- 咨询页面 grammar
- page-by-page delivery

否则优先从 `consulting-entry` 进入。

## 分层理解
- `00-index/`：找路
- `10-workflow/`：流程顺序
- `20-rendering/`：视觉系统与渲染 QA
- `30-grammar/`：标题、页面、图表语言
- `90-archive/`：历史资产，默认不进运行路径

## 和另外两个目录的关系
- `consulting-entry/`：公开项目主控入口
- `consulting-ppt/`：公开 PPT 生产入口
- `mckinsey-consultant-11/`：稳定资产层
- `mckinsey-consultant-v6/`：技术内核层

这四者是协作关系，不是替代关系。
