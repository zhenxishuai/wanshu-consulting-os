#!/usr/bin/env python3
"""Initialize and inspect project-level bindings for Wanshu Consulting OS."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "consulting-entry"
CONTROL_DIR = ".consulting-os"

ROUTES = (
    ("60_复盘与知识沉淀", ("复盘", "结项", "沉淀", "案例化", "知识库")),
    ("50_汇报与正式交付", ("CEO汇报", "高管汇报", "汇报", "PPT", "Word", "报告", "交付文件", "送审稿")),
    ("40_项目交付控制", ("周报", "进度", "风险", "变更", "验收", "PMO", "里程碑")),
    ("30_方案与价值", ("方案", "路线图", "ROI", "价值测算", "AI场景", "试点")),
    ("20_证据与诊断", ("调研", "访谈", "诊断", "证据", "数据分析", "对标", "事实")),
    ("10_商机与立项", ("商机", "客户准入", "需求澄清", "提案", "SOW", "范围", "立项")),
)


def _clean(value: str) -> str:
    return value.replace("\n", " ").strip()


def _write_if_missing(path: Path, content: str) -> str:
    if path.exists() or path.is_symlink():
        return "kept"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "created"


def _link_if_free(path: Path) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() and path.resolve() == SKILL.resolve():
        return "kept"
    if path.exists() or path.is_symlink():
        return "conflict"
    path.symlink_to(SKILL, target_is_directory=True)
    return "created"


def _project_card(name: str, client: str) -> str:
    return f"""---
project_name: {_clean(name)}
client: {_clean(client)}
project_type: consulting
stage: 10_商机与立项
status: active
current_deliverable:
fact_cutoff:
owner:
---

# 项目控制卡

## 本轮目标

- 当前最需要交给客户的成果：
- 本轮完成标准：
- 明确不在本轮范围内：

## 项目边界

- 客户要解决的问题：
- 关键决策人：
- 主要约束：
- 下一里程碑：

## 自动路由

每次进入项目先更新 `stage` 和 `current_deliverable`。不确定时保留现状，让 Agent 根据本轮意图与真实产物判断，不凭旧记忆跳阶段。
"""


SOURCES = """# 事实源与证据账本

## 客户原件

| 材料 | 路径/链接 | 日期 | 可支持的判断 | 使用边界 |
| --- | --- | --- | --- | --- |

## 访谈与会议

| 对象/会议 | 原文路径 | 日期 | 引用权限 | 待核实事项 |
| --- | --- | --- | --- | --- |

## 外部证据

| 主张 | 来源 | 数据口径/年份 | 反证或限制 | 置信度 |
| --- | --- | --- | --- | --- |

## 当前缺口

-
"""


DELIVERABLES = """# 合同与交付物映射

状态只使用：`未开始 / 草稿 / 本地已验 / 内部评审 / 已提交 / 客户反馈 / 已签收 / 已验收`。

| 合同/承诺项 | 交付物 | 当前状态 | 事实截止日 | 证据/章节 | 客户责任 | 验收口径 |
| --- | --- | --- | --- | --- | --- | --- |

## 本轮最急交付物

- 名称：
- 目标表面：
- 截止时间：
- 还缺什么：
"""


LOG = """# 项目控制日志

最新记录放在标题下方。只记录已经发生的决定、风险、变更和客户反馈，不用计划冒充结果。

## YYYY-MM-DD

- 决定：
- 风险/依赖：
- 范围变更：
- 客户反馈：
- 下一动作：
"""


def _agents_text() -> str:
    return f"""# 壹步咨询 OS 项目规则

本目录是一个咨询项目。凡涉及客户需求、调研诊断、方案、项目推进、周报、正式报告、PPT、验收或结项，先使用 `consulting-entry`（壹步咨询 OS 总路由）。

进入项目后按顺序读取：

1. `.consulting-os/PROJECT.md`
2. `.consulting-os/DELIVERABLES.md`
3. `.consulting-os/SOURCES.md`
4. `.consulting-os/LOG.md` 的最新记录
5. 上述文件指向的合同、客户原件、当前状态页和交付物

工作边界：

- 先确认本轮最急交付物与当前阶段，再加载对应方法；不要一次吞入全部咨询资料。
- 区分事实、判断、建议、假设和待确认事项。
- 区分草稿、本地实现、真实文件验收、对外提交、签收和验收。
- 客户专属口径留在本项目；共享方法的唯一真源是 `{ROOT}`。
- 没有明确授权时，不对外发送、发布或替客户作承诺。
"""


def _has_project_rules(text: str) -> bool:
    if "壹步咨询 OS 项目规则" in text:
        return True
    # 兼容使用旧标题的已有项目，避免重新接入时额外生成规则片段。
    body = "本目录是一个咨询项目。凡涉及客户需求、调研诊断、方案、项目推进、周报、正式报告、PPT、验收或结项，先使用 `consulting-entry`（"
    return "咨询 OS 项目规则" in text and body in text


def init_project(project: Path, name: str | None = None, client: str = "") -> dict[str, str]:
    project = project.expanduser().resolve()
    if not project.is_dir():
        raise ValueError(f"项目目录不存在：{project}")

    control = project / CONTROL_DIR
    control.mkdir(exist_ok=True)
    result = {
        "PROJECT.md": _write_if_missing(control / "PROJECT.md", _project_card(name or project.name, client)),
        "SOURCES.md": _write_if_missing(control / "SOURCES.md", SOURCES),
        "DELIVERABLES.md": _write_if_missing(control / "DELIVERABLES.md", DELIVERABLES),
        "LOG.md": _write_if_missing(control / "LOG.md", LOG),
        ".agents skill": _link_if_free(project / ".agents/skills/consulting-entry"),
        ".claude skill": _link_if_free(project / ".claude/skills/consulting-entry"),
    }
    agents = project / "AGENTS.md"
    if not agents.exists():
        result["AGENTS.md"] = _write_if_missing(agents, _agents_text())
    elif _has_project_rules(agents.read_text(encoding="utf-8", errors="replace")):
        result["AGENTS.md"] = "kept"
    else:
        result["AGENTS.md"] = "existing-not-modified"
        result["AGENTS_SNIPPET.md"] = _write_if_missing(control / "AGENTS_SNIPPET.md", _agents_text())
    return result


def _frontmatter(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    result: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def route(project: Path, intent: str = "") -> dict[str, object]:
    project = project.expanduser().resolve()
    control = project / CONTROL_DIR
    card = _frontmatter(control / "PROJECT.md")
    stage = card.get("stage") or "10_商机与立项"
    reason = "项目控制卡"
    lowered = intent.lower()
    for candidate, keywords in ROUTES:
        hit = next((word for word in keywords if word.lower() in lowered), None)
        if hit:
            stage, reason = candidate, f"本轮意图包含“{hit}”"
            break
    files = [control / name for name in ("PROJECT.md", "DELIVERABLES.md", "SOURCES.md", "LOG.md")]
    missing = [str(path) for path in files if not path.exists()]
    return {
        "project": str(project),
        "project_name": card.get("project_name") or project.name,
        "stage": stage,
        "reason": reason,
        "current_deliverable": card.get("current_deliverable", ""),
        "read_first": [str(path) for path in files if path.exists()],
        "missing": missing,
        "ready": not missing,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="壹步咨询 OS：接入或检查咨询项目")
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="把已有目录接入咨询 OS")
    init.add_argument("project", type=Path)
    init.add_argument("--name")
    init.add_argument("--client", default="")
    status = commands.add_parser("status", help="查看项目控制卡和本轮路由")
    status.add_argument("project", type=Path)
    status.add_argument("--intent", default="")
    status.add_argument("--json", action="store_true")
    args = parser.parse_args()

    try:
        if args.command == "init":
            print(json.dumps(init_project(args.project, args.name, args.client), ensure_ascii=False, indent=2))
            return 0
        result = route(args.project, args.intent)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"项目：{result['project_name']}")
            print(f"路由：{result['stage']}（{result['reason']}）")
            print(f"控制卡：{'完整' if result['ready'] else '缺失'}")
            if result["current_deliverable"]:
                print(f"当前交付物：{result['current_deliverable']}")
            for path in result["missing"]:
                print(f"缺少：{path}")
        return 0 if result["ready"] else 2
    except ValueError as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
