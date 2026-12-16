#!/usr/bin/env python3
"""Deterministic linter for Chinese doctoral literature reviews (zh-clinical-review).

Enforces mechanically checkable prose, citation, fulltext-verification, and privacy rules
so the skill documentation stays lean and only carries irreducible judgment calls.

Usage:
  python -X utf8 scripts/lint_zh_review.py --file path/to/standalone_review.qmd [--registry path/to/corpus_registry.csv] [--strict-warnings]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

AI_CLICHES = [
    "剪刀差", "撕裂", "坍塌", "击穿", "破局", "赋能", "锚点", "底层逻辑",
    "范式跃迁", "天花板", "黄金窗口", "双刃剑", "抓手", "蓝图", "织锦",
    "铁证如山", "彻底证明", "全面失效", "揭示底层密码", "证实因果闭环",
]

INTERNAL_TAG_RE = re.compile(
    r"(?:支柱[一二三四五]|红线\s*\d+|\[(?:fulltext-verified|abstract-verified|metadata-verified|仅摘要核实|全文核实)\])"
)
RAW_STAT_RE = re.compile(
    r"(?:\b(?:OR|RR|HR|AUC|SMD|CI)\s*=|\b[rgpP]\s*[=<>]|[β]\s*=|I2\s*=|I²\s*=)"
)
THREE_STEP_ESCALATION_RE = re.compile(r"不仅[^。\n]{0,40}而且[^。\n]{0,40}更")
NOT_ONLY_BUT_RE = re.compile(r"这不仅仅是[^。\n]{0,30}更是")
ABS_PATH_RE = re.compile(r"(?:[A-Za-z]:\\Users\\|/Users/|/home/[a-zA-Z0-9_.-]+/)")
MATH_CMP_RE = re.compile(r"[≤≥]")
ENGLISH_META_RE = re.compile(r"\bMeta\s*分析")
CLUNKY_OPENING_RE = re.compile(r"(?:^|[。；])就[^，。]{1,15}而言，")
VERBOSE_WRAPPER_RE = re.compile(r"针对[^，。]{2,25}开展的")
DATA_ENG_JARGON = {
    "数据集": "研究/队列",
    "同源分析": "同一队列的另一项分析",
    "总体稀疏": "数量有限",
    "生物腔室": "样本来源/体液类型",
    "信号捕捉": "有效信号的识别",
    "蛋白面板": "蛋白组",
    "评估基准": "评估标准/增量检验",
    "研究水平调节": "亚组及调节分析",
    "假发现率": "多重比较校正（具体 FDR 沉入表注）",
}
TRANSLATIONESE_LEXICON = {
    "偏移": "改变/异常",
    "系统性代谢紊乱": "外周代谢异常/全身代谢异常",
    "近期起病": "早期（或写明具体病程年限）",
    "改变轮廓": "改变特征",
    "糖脂参数": "糖脂指标",
    "代谢综合征参数": "代谢综合征指标",
    "生化表型活动": "（删去空泛包装，直接写测了哪些分子/通路）",
}
EMPTY_WRAPPER_RE = re.compile(
    r"(?:直接刻画[^，。]{2,14}状态|反映[^，。]{2,12}表型活动)"
)
ROADMAP_FILLER_RE = re.compile(
    r"(?:以下按[^。\n]{2,25}加以梳理|下文将梳理|本节将从[^。\n]{2,25}展开)"
)
OVERLAP_TERM_RE = re.compile(r"(?:跨病程与首发|近期起病与首发|早期首发)")
BILINGUAL_DEF_PAREN_RE = re.compile(
    r"（[A-Za-z0-9][^）]{2,80}）|\([A-Za-z0-9][^)]{2,80}\)"
)
SINGLE_CIT_RE = re.compile(r"\[(\d+)\]")


def strip_frontmatter_and_comments(text: str) -> str:
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return text


def split_body_and_refs(text: str) -> tuple[str, str]:
    m = re.search(r"^#\s*参考文献\s*$", text, flags=re.M)
    if not m:
        return text, ""
    return text[: m.start()], text[m.end() :]


def expand_citation_group(group: str) -> list[int]:
    nums: list[int] = []
    for tok in group.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "-" in tok:
            parts = tok.split("-", 1)
            if parts[0].strip().isdigit() and parts[1].strip().isdigit():
                a, b = int(parts[0]), int(parts[1])
                nums.extend(range(a, b + 1))
        elif tok.isdigit():
            nums.append(int(tok))
    return nums


def load_registry_status(registry_path: Path) -> dict[str, str]:
    status_by_pmid: dict[str, str] = {}
    with registry_path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            pmid = (row.get("pmid") or "").strip()
            if pmid:
                status_by_pmid[pmid] = (row.get("verification_status") or "").strip()
    return status_by_pmid


def lint_review(
    file_path: Path, registry_path: Path | None = None
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    raw = file_path.read_text(encoding="utf-8")
    cleaned = strip_frontmatter_and_comments(raw)
    body, refs_block = split_body_and_refs(cleaned)

    # Privacy: absolute local paths anywhere in file
    for m in ABS_PATH_RE.finditer(raw):
        errors.append(f"[PRIVACY] Local absolute path leaked: {m.group(0)!r}")

    # Body paragraph & line checks
    sections = re.split(r"^##\s+", body, flags=re.M)
    for sec_idx, sec in enumerate(sections):
        zh_note_count = sec.count("值得注意的是")
        if zh_note_count > 2:
            errors.append(
                f"[STYLE] Section {sec_idx}: '值得注意的是' appears {zh_note_count} times (max 2); replace with exact logical connectors."
            )

    body_lines = [
        ln.strip()
        for ln in body.splitlines()
        if ln.strip()
        and not ln.strip().startswith("#")
        and not ln.strip().startswith("（无编号")
    ]

    prev_single_cit: str | None = None
    for idx, line in enumerate(body_lines, 1):
        is_table_or_note = (
            line.startswith("|") or line.startswith(":") or line.startswith("注：")
        )
        if is_table_or_note:
            prev_single_cit = None
            continue
        if re.match(r"^[-*•]\s+", line):
            errors.append(
                f"[FORMAT] Line {idx}: bullet list found in review prose; convert to flowing paragraphs."
            )
        if "**" in line:
            errors.append(
                f"[FORMAT] Line {idx}: inline bold '**' found in review prose; remove bolding."
            )
        if "——" in line:
            errors.append(
                f"[FORMAT] Line {idx}: em-dash '——' found; replace with comma or short sentence."
            )
        if INTERNAL_TAG_RE.search(line):
            errors.append(
                f"[FORMAT] Line {idx}: internal planning/verification tag leaked: {INTERNAL_TAG_RE.search(line).group(0)!r}"
            )
        for word in AI_CLICHES:
            if word in line:
                errors.append(
                    f"[AI-CLICHE] Line {idx}: banned cliché {word!r}; replace with neutral clinical phrasing."
                )
        if THREE_STEP_ESCALATION_RE.search(line) or NOT_ONLY_BUT_RE.search(line):
            errors.append(
                f"[AI-CLICHE] Line {idx}: banned escalation template ('不仅…而且…更…' / '这不仅仅是…更是…')."
            )
        m_stat = RAW_STAT_RE.search(line)
        if m_stat:
            errors.append(
                f"[RAW-STAT] Line {idx}: raw effect-size/test token {m_stat.group(0)!r} in Chinese review prose; move raw stats to notes/tables and keep intuitive rates or fold-changes."
            )
        for jargon, suggestion in DATA_ENG_JARGON.items():
            if jargon in line:
                warnings.append(
                    f"[ZH-STYLE] Line {idx}: data-engineering/translation-ese term {jargon!r}; prefer {suggestion!r}."
                )
        for term, suggestion in TRANSLATIONESE_LEXICON.items():
            if term in line:
                warnings.append(
                    f"[ZH-TRANSLATIONESE] Line {idx}: non-clinical translationese {term!r}; prefer {suggestion!r}."
                )
        m_wrap = EMPTY_WRAPPER_RE.search(line)
        if m_wrap:
            warnings.append(
                f"[ZH-EMPTY-WRAPPER] Line {idx}: vague functional wrapper {m_wrap.group(0)!r}; state concrete molecules/pathways directly."
            )
        m_road = ROADMAP_FILLER_RE.search(line)
        if m_road:
            warnings.append(
                f"[ZH-ROADMAP] Line {idx}: PPT-style roadmap filler {m_road.group(0)!r}; delete and start evidence directly."
            )
        m_ov = OVERLAP_TERM_RE.search(line)
        if m_ov:
            warnings.append(
                f"[ZH-OVERLAP] Line {idx}: overlapping/redundant clinical stage phrasing {m_ov.group(0)!r}; separate distinct stages cleanly."
            )
        # Overlong prose sentence check (excluding bilingual definition brackets and citation tags)
        stripped_sent = BILINGUAL_DEF_PAREN_RE.sub("", line)
        stripped_sent = re.sub(r"\s*\[[0-9,\-\s]+\]", "", stripped_sent)
        if len(stripped_sent) > 110:
            warnings.append(
                f"[ZH-RHYTHM] Line {idx}: prose sentence length {len(stripped_sent)} chars (>110); split into 40-65 char sentences."
            )
        if MATH_CMP_RE.search(line):
            warnings.append(
                f"[ZH-STYLE] Line {idx}: math symbol '≤/≥' in prose; prefer '……以内/……以上'."
            )
        if ENGLISH_META_RE.search(line):
            warnings.append(
                f"[ZH-STYLE] Line {idx}: 'Meta 分析' in Chinese prose; prefer '荟萃分析'."
            )
        if CLUNKY_OPENING_RE.search(line):
            warnings.append(
                f"[ZH-STYLE] Line {idx}: '就……而言，' opening; lead directly with the subject or comparison."
            )
        if VERBOSE_WRAPPER_RE.search(line):
            warnings.append(
                f"[ZH-STYLE] Line {idx}: verbose wrapper '针对……开展的'; tighten subject phrase."
            )
        paren_count = line.count("（") + line.count("(")
        if paren_count >= 3:
            warnings.append(
                f"[ZH-STYLE] Line {idx}: {paren_count} parentheticals in one sentence; keep <=1–2 and move granular subgroup details to tables/notes."
            )
        # Check one sentence per line for CJK Quarto export (multiple '。' on one line)
        if line.count("。") >= 2:
            warnings.append(
                f"[FORMAT] Line {idx}: multiple sentences on one line ({line.count('。')} '。'); keep 1 sentence per line for cjk-linebreaks.lua."
            )
        # Check consecutive lines repeating the exact same single citation
        all_cits = re.findall(r"\[[0-9,\-\s]+\]", line)
        cur_single = all_cits[0] if len(all_cits) == 1 and SINGLE_CIT_RE.fullmatch(all_cits[0]) else None
        if cur_single and cur_single == prev_single_cit:
            warnings.append(
                f"[CITATION] Line {idx}: consecutive sentence repeats the exact same single citation {cur_single}; cite once at the end of the study block."
            )
        prev_single_cit = cur_single

    # Paragraph-level parenthetical density check (catches 1-2 parens per line adding up to 8-14 per paragraph)
    paragraphs = re.split(r"\n\s*\n", body)
    prose_para_idx = 0
    for para in paragraphs:
        p_lines = [ln.strip() for ln in para.splitlines() if ln.strip()]
        if not p_lines:
            continue
        if any(
            ln.startswith("#")
            or ln.startswith("|")
            or ln.startswith(":")
            or ln.startswith("注：")
            or ln.startswith("（无编号")
            for ln in p_lines
        ):
            continue
        prose_para_idx += 1
        joined_para = "".join(p_lines)
        non_def_text = BILINGUAL_DEF_PAREN_RE.sub("", joined_para)
        non_def_parens = non_def_text.count("（") + non_def_text.count("(")
        if non_def_parens >= 3:
            preview = joined_para[:28]
            warnings.append(
                f"[ZH-PAREN-DENSITY] Paragraph {prose_para_idx} ({preview!r}...): {non_def_parens} non-definition parentheticals (>=3); weave sample/stage details into prose clauses."
            )

    # Citation monotonicity & reference integrity
    cited_order: list[int] = []
    for m in re.finditer(r"\[([0-9,\-\s]+)\]", body):
        for num in expand_citation_group(m.group(1)):
            if num not in cited_order:
                cited_order.append(num)

    if cited_order:
        expected = list(range(1, len(cited_order) + 1))
        if cited_order != expected:
            errors.append(
                f"[CITATION] Citations not strictly monotonic 1..{len(cited_order)}: first-appearance order={cited_order}"
            )

    ref_lines = [ln.strip() for ln in refs_block.splitlines() if ln.strip().startswith("[")]
    ref_nums: list[int] = []
    ref_pmids: list[tuple[int, str]] = []
    for rl in ref_lines:
        m_num = re.match(r"^\[(\d+)\]\s*", rl)
        if not m_num:
            continue
        rnum = int(m_num.group(1))
        ref_nums.append(rnum)
        has_doi = "DOI:" in rl or "doi:" in rl
        m_pmid = re.search(r"PMID:(\d+)", rl)
        if not has_doi and not m_pmid:
            errors.append(
                f"[CITATION] Reference [{rnum}] lacks persistent identifier (DOI/PMID)."
            )
        if m_pmid:
            ref_pmids.append((rnum, m_pmid.group(1)))

    if cited_order and set(cited_order) != set(ref_nums):
        missing = sorted(set(cited_order) - set(ref_nums))
        unused = sorted(set(ref_nums) - set(cited_order))
        errors.append(
            f"[CITATION] Body vs reference list mismatch: missing_in_refs={missing}, unused_in_body={unused}"
        )

    # Optional 100% fulltext-verified gate via corpus_registry.csv
    if registry_path is not None:
        reg = load_registry_status(registry_path)
        for rnum, pmid in ref_pmids:
            st = reg.get(pmid, "NOT_IN_REGISTRY")
            if st != "fulltext-verified":
                errors.append(
                    f"[FULLTEXT-GATE] Reference [{rnum}] (PMID:{pmid}) has status={st!r} != 'fulltext-verified'; obtain full text or prune/replace."
                )

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint Chinese doctoral literature review drafts.")
    ap.add_argument("--file", required=True, type=Path, help="Path to .qmd/.md draft")
    ap.add_argument("--registry", type=Path, default=None, help="Optional corpus_registry.csv for 100%% fulltext-verified gate")
    ap.add_argument("--strict-warnings", action="store_true", help="Treat style warnings as errors")
    args = ap.parse_args()

    errors, warnings = lint_review(args.file, args.registry)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")

    print(f"SUMMARY: {len(errors)} error(s), {len(warnings)} warning(s)")
    if errors or (args.strict_warnings and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
