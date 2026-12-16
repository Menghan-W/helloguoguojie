---
name: lesson-05-skill-iteration
description: >-
  Lesson 05 protocol for continuous daily habit capture, iterating personal
  research Skills from everyday conversations, and optionally adding Nowledge
  Mem for cross-project long-term memory.
---

# 第 5 课：在日常对话里维护规则、迭代 Skill 和可选的跨项目记忆

科研工作规范不是等半年课题做完后专门花一周写出来的，而是在每一次日常对话里顺手记下来、逐步整理而成的。

## 一、零成本必做层：在日常对话里迭代自己的规则和 Skill

### 1. 第 1 阶段：在 `AGENTS.md` 里追加单行规则
- 每次你在对话里纠正 AI 一件事（例如“不要堆砌英文缩写”“缺失超过 15% 必须先提醒”“表格按三线表字段输出”），顺口补一句：“把这条要求写进根目录的 `AGENTS.md`。”
- 保持 `AGENTS.md` 简短精炼，只留高频硬规则，避免越写越长变成 AI 读不进去的大段废话。

### 2. 第 2 阶段：为高频写作和分析建立参考手账
- 精读中英文高质量论文时，遇到好的论证转折、严谨的局限性写法或清晰的统计表述，让 AI 打上章节标签追加到本地的参考文档（例如 `docs/writing-notes.md`）。
- 改稿时遇到 AI 反复犯的毛病，以“改前 vs 改后”的对照形式记进避坑文档，并尽量把能用程序自动检查的条目（例如禁用词、路径检查、引用格式）写成简短的校验脚本。

### 3. 第 3 阶段：用 `/reflect` 复盘并整理成独立 Skill
- 完成一个阶段性任务或修完一个棘手问题后，运行 `/reflect`（或直接让 AI 回顾本次对话里你反复强调的纠正点），筛出真正通用的规则。
- 当某类任务（例如中文综述核验、数据清洗脚本审查）的规则稳定到 10 条以上且需要在多个课题复用时，将它们整理成一个独立的 Skill 文件夹（`SKILL.md` 放核心路由与红线，`references/` 放按需读取的细节，不一口气塞满上下文）。
- 个人 Skill 建议保留一份单一真源并用 Git 版本管理，每次修改后同步到常用 AI 工具，避免在不同工具里各改一份导致版本混乱。

## 二、Optional 可选进阶（付费工具）：跨项目长期记忆 Nowledge Mem

- **适用前提**：如果你目前只专注做单个毕业课题，用上面免费的「仓库文档（`README.md`、`AGENTS.md`、`DECISIONS.md`、`EXPERIMENT_LOG.md`）+ 个人 Skill」已经完全够用，不需要额外花钱。
- **什么时候值得考虑**：当你同时推进多个研究课题，或者在多个 AI 客户端（例如 T3 Code、Codex、Claude Code）之间频繁切换，希望新对话能自动检索几个月前在另一个工具或另一个课题里做过的统计决定、结论演进和偏好记录时，可以按需加装 Nowledge Mem。
- **基本使用原则**：
  - 检索阶段默认只读，先核对历史决定再动手，不凭旧简报直接下结论，而是结合当前仓库实际代码交叉验证。
  - 重要口径发生变化时，新增记录并标记替代关系，不静默覆盖历史演进记录。
