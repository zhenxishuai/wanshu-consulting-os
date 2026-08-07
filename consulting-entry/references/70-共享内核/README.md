# 共享内核

这里不是新的第四套 Skill，而是把现有可复用底层资产的角色讲清楚。

## 两类共享能力

### 来自 `mckinsey-consultant-11`
负责成熟的咨询工作流资产：
- 问题结构化
- dummy pages
- 页面语法
- 图表语言
- 渲染前后质量规则

### 来自 `mckinsey-consultant-v6`
负责低层技术内核：
- page spec
- render routing
- QA gate
- adapter boundaries
- runtime bridge

## 使用原则
- 先用 `consulting-entry` 判断现在处在哪个生命周期模块
- 需要稳定方法和页面语言时，优先拉 `11`
- 需要合同、路由、adapter、runtime 时，优先拉 `v6`
- 不要让两个包各自再讲一遍完整用户故事
