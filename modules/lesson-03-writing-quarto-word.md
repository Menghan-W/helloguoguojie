---
name: lesson-03-writing-quarto-word
description: >-
  Lesson 03 protocol for Chinese clinical literature reviews, thesis drafting,
  full-text PubMed verification, anti-translation-slop workflow, Quarto to Word
  rendering, and safe EndNote-preserving .docx edits.
---

# 第 3 课：写中文综述、论文正文和用 Quarto 转 Word

本协议用于指导 AI 协助研究者完成临床医学中文综述、学位论文正文撰写，以及从纯文本稿件安全输出到规范 Word 文档和 EndNote 引用管理。

> 若需要直接安装完整版中文综述实战 Skill（含完整写作详规、5 项审稿量表与 `lint_zh_review.py` 机械质检脚本），可直接抓取 [`../skills/zh-clinical-review/SKILL.md`](../skills/zh-clinical-review/SKILL.md) 或下载 `zh-clinical-review.zip`（目前仅开放中文文献综述部分，其余章节与英文写作暂未公开）。

## 一、文献核验与起草流程

### 1. 先核查全文，再定框架和观点
- 严禁只看检索标题或摘要就拼凑综述结构或下结论。
- 关键文献优先通过合法开放获取渠道（如 PubMed Central、Europe PMC、Unpaywall、OpenAlex、高校馆藏）核对全文的人群、样本量、研究设计和核心局限。
- 所有文献标识符必须经 PubMed 官方接口核验 PMID 和 DOI，提取全文后先核对题名，防止编号错配。未能获取全文的文献，在定稿前由作者补齐馆藏 PDF，或替换为已核实全文的文献。

### 2. 核验与成文分开，阻断英文直译腔
- 读完英文全文后，不要直接对着英文段落逐句翻写中文正文。
- 先把核实后的文献信息整理成紧凑的中文事实提纲（人群、样本量、病程与用药背景、主要指标、正反结果），关掉零碎英文原句，再根据中文提纲起草正文。
- 写作前可让作者提供 2 到 3 篇同课题组的高质量学位论文作为匿名风格参考，对齐段落长度、常用临床动词和克制语气。

### 3. 篇章与改稿顺序
- 改稿必须按以下顺序逐层排查，上一层未改通前不润色字句：
  1. 章节定位是否跑题（例如前言写成了大段综述）。
  2. 段落主旨是否单一、前后衔接是否顺畅，避免连续三句以上按“某作者发现”机械罗列。
  3. 结论是否越过人群边界和证据等级（严格区分首发未用药、短期用药、慢性长期服药等人群；观察性研究不写因果）。
  4. 术语是否全篇统一（为常用量表、疾病名、统计指标建立唯一中文译名表，不为了避重复而随意换词）。
  5. 最后再精简句法、删掉“尽管存在局限但仍有价值”这类防御性套话。

## 二、纯文本写作与 Word 排版分开处理

### 1. 用 Quarto (.qmd) 或 Markdown 写草稿，用 DOI/PMID 锚定文献
- 草稿阶段只在纯文本中写内容，引用位置使用持久标识符（DOI 或 PMID）标记，便于版本对比和反复改稿，不反复复制多份 Word 文件。

### 2. 一键编译成规范学位论文 Word 文档
- 写完章节后，使用 Quarto 搭配定制好的 `reference.docx` 样式模板和中文软换行滤镜（避免单句换行在 Word 中产生多余空格），通过 `quarto render` 直接生成包含规范字体、行距、页眉页码和三线表的 `.docx` 文件。

### 3. 修改已有 EndNote 引用的 Word 文档必须保护域代码
- 一旦 Word 文档已经插入 EndNote 引用或公式，严禁使用会覆盖整段纯文本的普通脚本直接改写，否则会损坏 `ADDIN EN.CITE` 引文域代码和公式对象。
- 安全改稿必须先备份原文件并记录校验值，只在 XML 层面精准替换普通文字节点，保留所有引文域代码、公式和修订记录，改完后核对引文数量和公式数量前后一致。
