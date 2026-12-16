---
name: t3-project-workflow
description: >-
  Portable T3 Code workflow and AI-assisted project governance playbook. Use when
  setting up T3 Code worktree-to-PR workflows, bootstrapping a new project repo,
  cleaning up chaotic threads/directories, adopting anti-entropy project docs
  (AGENTS.md / DECISIONS.md / EXPERIMENT_LOG.md), designing subagent/model usage
  habits, or onboarding a new user's AI to selectively adopt these practices.
---

# T3 Code 与 AI 项目管理实战协议（`t3-project-workflow`）

> 核心理念：**线程速朽、文档常青、探索有结案、收尾靠 PR 一键归档。**
> 原则：本 Skill 按**渐进式按需加载**设计——不要一口气全盘照搬或强推所有条款，只根据用户的实际场景读取对应模块。

---

## 一、首次引入时的「按需学习 / 裁剪」流程

当用户第一次把本 Skill 发给你，让你“学习一下”“看看哪些有用”或“帮我配到自己的环境里”时，按以下 3 步执行：

1. **先做轻量诊断（最多问 2–3 个短问题，如果上下文已明确则直接判断）**：
   - 你平时主要做什么项目？（软件工程 / 数据分析与科研 / 内容与文档项目）
   - 你是否使用 T3 Code + GitHub（或 GitLab）？是单人开发还是多人共仓？
   - 操作系统是 Windows 还是 macOS / Linux？
2. **给出“推荐采纳清单”与“可跳过清单”**：
   - 把下表 4 个模块拆成「立即可用（高收益低成本）」「按需选用」「暂不需要」，用人话讲清每项解决什么痛点。
3. **只落地用户点头的模块**：
   - 征得确认后，帮用户把选中的习惯写成对应落点（例如全局规则文件、项目根目录 `AGENTS.md`、或初始化项目四件套），**不要把未选中的重规则硬塞进用户的全局提示词**。

---

## 二、按需路由表（单次任务只读相关模块）

| 当前需求 / 场景 | 只读这 1 份参考文档 | 核心收益 |
|---|---|---|
| 配置 T3 Code 日常工作流、解决侧边栏对话堆积、新项目上私有仓、多人/多窗口协作冲突 | [`references/01-t3-worktree-pr-loop.md`](./references/01-t3-worktree-pr-loop.md) | 跑通「1 任务 = 1 Worktree 线程 → PR → 一键合并归档」闭环 |
| 优化模型选择与 token 成本、安排子代理/定时任务、避免 Windows 下 worktree 踩坑 | [`references/02-t3-models-and-pitfalls.md`](./references/02-t3-models-and-pitfalls.md) | 避开双模型缓存失效、定时任务顶出老窗口、Windows 目录联接删数据等坑 |
| 新开中长期/探索型项目、搭最小目录骨架、整理混乱的 `v2`/`round1-5` 试错文件 | [`references/03-project-repo-governance.md`](./references/03-project-repo-governance.md) | 落地最小三层骨架、根目录防遗忘四件套与探索结案三步走 |
| 写/审查 R 或 Python 数据分析脚本、防止科研汇报过度推断与事后圆故事 | [`references/04-research-code-and-rigor.md`](./references/04-research-code-and-rigor.md) | 保持脚本轻量透明、分析绘图解耦、观测事实与候选解释严格分离 |

配套模板（按需复制改写，不强行全套照搬）：
- [`templates/AGENTS.md.tmpl`](./templates/AGENTS.md.tmpl) — 精简版项目 AI 导航与文档路由表
- [`templates/DECISIONS.md.tmpl`](./templates/DECISIONS.md.tmpl) — 关键拍板账本（ADR）
- [`templates/EXPERIMENT_LOG.md.tmpl`](./templates/EXPERIMENT_LOG.md.tmpl) — 探索轮次结案账本

---

## 三、一页纸速览（6 条最值得先落地的黄金习惯）

如果用户只想先试最有效、零负担的几条，优先推荐这 6 条：

1. **1 个想法 = 1 个独立 Worktree 线程，收尾默认开 PR**：人只在右上角看结果、点“合并 PR”并顺手归档对话，让侧边栏永远只剩“此刻还在干的活”。
2. **新项目 Day 0 自动配 `.gitignore` + 建私有远端仓**：绝不擅自建 public 仓；从第一天起就能用 PR 闭环与云端备份。
3. **把“部门记忆”搬进 `AGENTS.md` + `docs/` 路由表**：规矩写进仓库而不是困在几百条聊天记录里，新线程一睁眼就能按任务只读对应文档。
4. **开工先 `git fetch` 对齐 `origin/main` + 3–6 行人话交接**：避免基于旧分支开工和多人/多窗口文件打架。
5. **探索轮次严格结案（1 行记账 → 打 Git Tag → `git rm` 清草稿）**：既能随时回溯历史试错，又让工作区永远只有当前有效主线。
6. **原始/敏感数据永不进 Git，且 Windows Worktree 严禁 `mklink /J`**：仓外只读数据一律通过环境变量 + 薄路径配置访问。
