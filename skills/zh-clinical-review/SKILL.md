---
name: zh-clinical-review
description: >-
  Chinese clinical medicine and psychiatry doctoral literature review drafting,
  structural revision, deterministic linting, and rubric-based self-audit skill.
  Enforces fulltext-before-framing, PubMed PMID/DOI verification, Content Plan
  IR decoupling (to prevent English translationese), flowing Chinese clinical
  prose, and two-stage pre-delivery gates (lint_zh_review.py + 5-item rubric).
---

# 中文医学《文献综述》写作与质检协议（`zh-clinical-review`）

本技能专为中文临床医学与精神病学学位论文《文献综述》打磨，聚焦“先核全文再定框架、核验与成文分开、去直译腔与 AI 套话、交稿前双门禁检查”。

说明：本公开包仅包含已打磨成熟的「中文文献综述」模块，不包含其他论文章节与英文写作模块，也不直接修改 `.docx` 或 EndNote 二进制文件。

## 一、使用流程（按顺序执行，严禁跳过核验直接起草）

1. **动笔前读完整写作详规**：先阅读 [`references/review-guide.md`](./references/review-guide.md)，掌握主题句写法、单向推进顺序、四阶证据成熟度标尺、四级情态动词边界与去 AI 腔规则。
2. **先核查全文，再提炼中文事实规划（Content Plan IR）**：
   - 关键文献优先通过合法开放获取渠道（PubMed Central、Europe PMC、Unpaywall、OpenAlex 或高校馆藏）核对全文，绝不只凭标题或摘要拼凑框架。
   - 所有文献标识符经 PubMed 官方接口核验 PMID 与 DOI，提取全文后先核对题名防错配。
   - 把核实后的文献信息整理成紧凑的中文事实提纲（研究对象、样本量、病程与用药状态、检测平台、临床结局与正反结果，不夹杂英文原句），再基于这份提纲起草正文，阻断英文直译腔。
3. **对齐已有正例语感**：写续节前，先回读同文稿已定稿的上一节 1 到 2 个自然段（或作者提供的匿名高分范本），对齐句长、朴素临床动词和低括注密度。
4. **改稿遵循五层顺序**：上一层未改通前不做下一层润色。
   `章节定位 → 段落主旨与单向衔接 → 证据与人群边界（首发未用药/短期用药/慢性服药） → 术语全篇统一 → 句法与去 AI 腔`
5. **交稿前必须通过两道质检门禁**：
   - **门禁一（确定性脚本质检）**：运行 [`scripts/lint_zh_review.py`](./scripts/lint_zh_review.py) 拦截 AI 套话、英文直译词、PPT 报幕句、单段括注过密、正文裸统计串、引用序号错乱、DOI/PMID 缺失与本机绝对路径泄露：
     ```bash
     python -X utf8 scripts/lint_zh_review.py --file <draft.qmd> --strict-warnings
     ```
   - **门禁二（五项二元语义裁判，最多 2 轮）**：对照 [`references/rubric_zh_review.md`](./references/rubric_zh_review.md) 的 R1 至 R5 逐项核查（优先由独立上下文或子代理评审），只定点修改命中的具体句子并回核事实提纲，严禁整节推倒重写导致数字漂移。

## 二、跨文件协作边界

- 草稿建议保存为 Quarto（`.qmd`）或 Markdown（`.md`），坚持**一行一句**，引用位置保留 DOI 或 PMID 方便后续转 Word 与 EndNote 绑定。
- 本技能只负责纯文本写作与内容核验，不直接编辑 `.docx` 或 `.enl` 文件。

## 三、目录清单

- [`SKILL.md`](./SKILL.md)：入口与执行流程
- [`references/review-guide.md`](./references/review-guide.md)：中文医学文献综述完整写作规范
- [`references/rubric_zh_review.md`](./references/rubric_zh_review.md)：五项二元放行量表（R1–R5）与最多 2 轮精修停止条件
- [`scripts/lint_zh_review.py`](./scripts/lint_zh_review.py)：零第三方依赖的 Python 确定性机械质检脚本
