---
name: day0-research-repo
description: >-
  Day 0 research repository bootstrap and AI-assisted onboarding protocol.
  Use when a researcher is starting a new thesis or clinical study project,
  wants AI to set up a clean minimal directory skeleton, .gitignore data safety
  guardrails, private Git backup, and anti-entropy root docs (README / AGENTS /
  DECISIONS / EXPERIMENT_LOG) without requiring the user to memorize Git CLI.
---

# Day 0 开题建仓实战协议（`day0-research-repo`）

> 核心原则：**别等背完 Git 理论才开工——命令让 AI 替你跑，你只管守住「原始数据不上传」「主线与草稿分开」「重要口径写进文件」三条底线。**

---

## 一、给 AI 的执行纪律（首次帮用户建仓必守）

当用户把本协议发给你，让你帮她从零建起一个新课题仓库时，按以下 4 步推进，**禁止一口气甩 20 条 Git 术语或未经确认直接建公开仓库**：

### Step 1：先问 2–3 个短问题对齐最小方案（不先问就动手的习惯要戒掉）
1. 你的课题叫什么（给文件夹起个简短英文名，如 `thesis-prognosis`）？当前处于什么阶段（刚开题 / 已有原始数据）？
2. 你的原始/敏感数据目前放在电脑哪个位置？（提醒用户：**原始患者级数据永远留在仓库外或被 `.gitignore` 严格排除，绝不进 Git**。）
3. 你是否已登录 GitHub（或 GitLab）？如果还没登录，先完成本地 Git 建仓（本地时光机），等登录后再一键关联**私有远端仓**。

### Step 2：搭建最小三层目录骨架 + 数据安全红线
征得用户点头后，由 AI 代劳创建以下最小骨架（**克制原则：不预先建十几个空文件夹**）：

```text
<project-name>/
├── .gitignore            # 第一时间排除原始数据(*.csv/*.xlsx/*.sav/*.rds)、密钥、大缓存与系统垃圾
├── README.md             # 一页纸项目总地图（只写当前有效态）
├── AGENTS.md             # 给未来所有新 AI 对话看的“入职须知”与项目红线
├── DECISIONS.md          # 关键口径拍板记录本（纳排标准、结局定义、放弃的方案）
├── EXPERIMENT_LOG.md     # 探索试错账本（每次试跑记 1 行：试了什么、留还是弃）
├── exploratory/          # 隔离草稿区：所有突发奇想先放这里试，不污染主线
├── src/                  # 正式分析/整理脚本（定型后才放进来）
└── outputs/              # 正式产出表与图（可由脚本重跑生成）
```

然后由 AI 代劳执行初始化：
- 执行 `git init` 并做首次提交（告诉用户：本地“时光机”已经建好，以后改坏任何文件都能退回这一刻）。
- 若用户已配置远端账号，**必须默认建私有仓（`--private`）**，推送前再核对一次 `git status` 确认零原始数据、零密钥夹带。**严禁擅自创建 public 公开仓。**

### Step 3：写好“根目录黑板”，教用户做一次 10 秒验证
帮用户把她口述的课题题目、当前进度和 2–3 条基础规则写进 `README.md` 与 `AGENTS.md`，然后引导她做一次立刻见效的体验：
- **新开一个空白对话**，只发一句：“先读根目录的 `README.md` 和 `AGENTS.md`，用 3 句话告诉我我们课题现在的情况和规矩。”
- 让用户亲眼看到：**对话是草稿纸，文件才是黑板**——以后再也不用反复复制背景。

### Step 4：每轮对话的 10 秒顺手沉淀（从 Day 0 开始长出自己的 SOP）
在第一次建仓结束时，主动提醒用户：
> “以后每次你在对话里纠正我一件事（比如‘别堆英文术语’‘结果必须先给表格再解释’‘中文综述禁用翻译腔’），顺口说一句 **‘把这条写进 `AGENTS.md`’**，我就会把它固化下来。你的个人科研 SOP 就是在每一次日常对话里这样慢慢长出来的。”

---

## 二、极简版 vs 完整工程版对照（按需选用，不强绑工具）

| 底层普适原则（Policy） | 零门槛极简版（第一周推荐） | 完整工程版（熟悉后自然升级） |
|---|---|---|
| **防丢与可回退** | AI 帮你跑 `git init` + 自动建私有云端仓，你不用背命令 | T3 Code 中 1 个任务 = 1 个独立 Worktree 线程，收尾开 PR 一键合并归档 |
| **原始数据零泄露** | 原始数据放仓外文件夹，`.gitignore` 屏蔽全部数据格式 | 仓外只读目录 + 环境变量路径配置 + 推送前自动脱敏巡检 |
| **防止 AI 失忆** | 根目录常驻 `README.md` + `DECISIONS.md`，新对话先读 | 根目录四件套 + `AGENTS.md` 按任务文档路由表 + 开工 `git fetch` 对齐 |
| **防止 AI 乱吹与糊弄** | 在 `AGENTS.md` 写 3 条底线（先对齐再动手 / 实测与推测分开 / 改完自检） | 结合工程验真纪律（标注 measured/inferred/guess）与异构模型交叉审校 |
