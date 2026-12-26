# -*- coding: utf-8 -*-
"""Ueguden 规范统一版（复核稿）仓库验证器。

检查：统一版元数据、5575 条词典 JSON/CSV/Markdown/HTML 一致性、稳定 ID、
必读规范存在、历史归档隔离、词典逐条审核覆盖、文档旧形告警。
默认只做无外部依赖的结构检查；`--corpus` 额外做迁移候选扫描（提示级）。
退出码：0 无错误（可含提示）；1 有错误；--strict 时提示也失败。
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec" / "ueguden-v1.json"
errors: list[str] = []
warns: list[str] = []

WORD_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZæøåãŭáéíóúǽàòäëïöüçĉ-")
IPA_CHARS = set("abcdefghijklmnopqrstuvwxyzæøåʌɐɜəɔʁɹŋɲʃʒˈˌ.ʰʲː͡\u0303\u0329\u031fɡ")


def err(s: str) -> None:
    errors.append(s)


def warn(s: str) -> None:
    warns.append(s)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_standard() -> dict:
    s = load_json(SPEC)
    for k in ("id", "version", "status", "baseline_commit", "noun", "adjective", "verb"):
        if not s.get(k):
            err(f"spec/ueguden-v1.json 缺 {k}")
    if s.get("id") != "ueguden-unified-v1" or s.get("version") != "1.0.0-review.2":
        err("spec 版本不是第二轮复核稿 ueguden-unified-v1 / 1.0.0-review.2")
    if "quantity_system" not in s:
        err("spec 缺作者第二轮 quantity_system")
    return s


def check_dict(spec: dict) -> dict:
    path = ROOT / "dictionary" / "ueguden_dict.json"
    data = load_json(path)
    es = data["entries"]
    if data.get("count") != len(es):
        err(f"JSON count {data.get('count')} != {len(es)}")
    if len(es) != 5575:
        err(f"统一版复核稿应保留 5575 条，实得 {len(es)}")
    if data.get("standard_version") != spec["version"]:
        err("词典 standard_version 与 spec 不同步")
    if data.get("standard") != spec["id"]:
        err("词典 standard 与 spec 不同步")
    if data.get("dict_rev") != 7:
        err("词典版次 dict_rev 应保持 7（沿用第七版基线）")
    if [e["n"] for e in es] != list(range(1, len(es) + 1)):
        err("n 不是 1..5575 连续")
    for field in ("uid", "word", "ipa", "pos", "gloss", "etym"):
        if any(not str(e.get(field, "")).strip() for e in es):
            err(f"存在空字段 {field}")
    uid = [e.get("uid") for e in es]
    if len(set(uid)) != len(uid) or any(not re.fullmatch(r"U7-\d{4}", u or "") for u in uid):
        err("uid 缺失、重复或格式不符 U7-0001..")
    verbs = {e["word"] for e in es if any(s["pos"] == "动词" for s in e.get("senses", []))}
    if len(verbs) != 2000:
        err(f"含动词义的独立词头应有 2000 个，实得 {len(verbs)}")
    words = [e["word"] for e in es]
    if len(set(words)) != len(words):
        err("词形重复：" + "、".join(w for w, c in Counter(words).items() if c > 1)[:120])
    for e in es:
        tag = f"{e['uid']} {e['word']}"
        badw = sorted({c for c in e["word"] if c not in WORD_CHARS})
        if badw:
            err(f"{tag} 词形含表外字符 {badw}")
        badi = sorted({c for c in e["ipa"] if c not in IPA_CHARS and c != "/"})
        if badi:
            err(f"{tag} 音标含表外字符 {badi}：{e['ipa']}")
        if "à" in e["ipa"] or "ò" in e["ipa"]:
            err(f"{tag} IPA 混入重音字母 à/ò")
    # 提案点名、可直接判定的三处
    by = {e["word"]: e for e in es}
    if by["doktrino"]["ipa"] != "/doˈkʰ.tʰri.no/":
        err("doktrino 未按统一版补 kʰ")
    if by["projekciilo"]["ipa"] != "/pro.d͡ʒəkʰˈkiː.lo/":
        err("projekciilo 未按统一版补 kʰ")
    # 作者第二轮：不批准 làng 历史例外，六个音标按规则重化，不允许残留例外。
    rule_lang = {"làng": "/laŋɡ/", "lànga": "/ˈlaŋ.ɡa/", "làngen": "/ˈlaŋ.ɡən/",
                 "làngif": "/ˈlaŋ.ɡif/", "làngji": "/ˈlaŋɡ.d͡ʒi/", "làngli": "/ˈlaŋɡ.li/"}
    for w, expected_ipa in rule_lang.items():
        if w not in by or by[w]["ipa"] != expected_ipa:
            err(f"{w} 未按作者第二轮裁定重化 IPA 为 {expected_ipa}")
        if "pronunciation_exception" in by.get(w, {}):
            err(f"{w} 仍残留被作者拒绝的历史读音例外")
    senses_required = {"sense_id", "sense_no", "pos", "gloss", "countability", "valency",
                       "case_government", "collocation_restrictions", "morphological_analysis",
                       "syllabification", "stress_position", "etymology", "etym_evidence_grade",
                       "register", "example", "source", "review_status"}
    for e in es:
        if not e.get("senses") or any(not senses_required <= set(s) for s in e["senses"]):
            err(f"{e['word']} 缺作者第二轮规定的逐义项人工审定字段")
            break
    if data.get("lexicon_schema") != "ueguden-sense-v1":
        err("词典 lexicon_schema 不是 ueguden-sense-v1")
    valency_words = {"daph", "vid", "dormir", "ven", "sci", "est"}
    for word in valency_words:
        if not any(s["pos"] == "动词" and "作者明示" in s.get("frame_source", "")
                   for s in by[word]["senses"]):
            err(f"{word} 缺作者明示的动词义项")
    if any("valency" not in by[w] for w in valency_words):
        err("作者第二轮明示的 6 个动词配价未写全")
    # CSV 与 JSON 同数据
    csv_path = ROOT / "dictionary" / "ueguden_dict.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    fields = ["n", "uid", "word", "ipa", "pos", "gloss", "etym"]
    expect = [{k: str(e[k]) for k in fields} for e in es]
    if rows != expect:
        err("ueguden_dict.csv 与 JSON 不同步，请运行 export_unified_dict.py")
    md = (ROOT / "dictionary" / "ueguden_dict.md").read_text(encoding="utf-8")
    if f"entries: {len(es)}" not in md or "dict_rev: 7" not in md:
        err("ueguden_dict.md 元数据落后")
    # 派生网页：缓存号必须一致，行数完整
    for name, rev in (("dictionary.html", 42), ("dictation.html", 42)):
        # Both offline views embed the same sense inventory.
        t = (ROOT / "tools" / name).read_text(encoding="utf-8")
        if f"DICT_REV = {rev}" not in t and f"DICT_REV={rev}" not in t:
            err(f"{name} 缓存号未写为 DICT_REV={rev}")
        if "const DATA=" not in t or t.count('"uid":"U7-') != len(es):
            err(f"{name} 内嵌条目数不完整，请重建网页")
    return data


def check_audit_and_decisions(data: dict) -> None:
    csvp = ROOT / "spec" / "dictionary-review.csv"
    with csvp.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != len(data["entries"]):
        err(f"dictionary-review.csv 行数 {len(rows)} != {len(data['entries'])}")
    if [r["uid"] for r in rows] != [e["uid"] for e in data["entries"]]:
        err("dictionary-review.csv 的 uid 顺序与词典不符")
    if sum(1 for r in rows if r["valency"]) != 6:
        err("dictionary-review.csv 应记 6 条作者第二轮明示配价")
    if any(not r["status"] for r in rows):
        err("dictionary-review.csv 有未标状态的行")
    verb_heads = sum(any(s["pos"] == "动词" for s in e.get("senses", [])) for e in data["entries"])
    if verb_heads != 2000:
        err(f"动词词头应为 2000，实得 {verb_heads}")
    if any(s.get("review_status") in ("待审定", "部分审定", "有争议") for e in data["entries"] for s in e.get("senses", [])):
        err("存在未完成编辑审定的义项")
    dp = ROOT / "spec" / "decisions.csv"
    with dp.open(encoding="utf-8-sig", newline="") as fh:
        ds = list(csv.DictReader(fh))
    ids = [r["id"] for r in ds]
    if not ds or ids != [f"D{i:02d}" for i in range(1, len(ds) + 1)]:
        err("decisions.csv 的 D01..Dxx 编号不连续")
    if any(not r["record"].strip() for r in ds):
        err("decisions.csv 有空记录")


REQUIRED = ["README.md", "00-unified-grammar.md", "01-phonology.md", "02-orthography.md",
            "03-syllable-stress.md", "04-morphology.md", "05-aspect.md", "06-syntax.md",
            "07-clauses.md", "09-poetic-register.md", "10-poetic-tables.md"]


def check_docs(spec: dict) -> None:
    for name in REQUIRED:
        p = ROOT / "docs" / name
        if not p.exists() or len(p.read_text(encoding="utf-8").strip()) < 80:
            err(f"现行 docs 缺 {name} 或内容为空壳")
    old = ROOT / "archive" / "docs-v7-pre-unification"
    if not (old / "14-errata.md").exists() or not (old / "15-rewrite-spec-v2.md").exists():
        err("旧版 docs 未完整冻结到 archive/docs-v7-pre-unification")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for needle in ("Ueguden 规范统一版", "1.0.0-review.2", "5575"):
        if needle not in readme:
            err(f"根 README 缺统一版声明：{needle}")


# 现行文档里不允许以“例词”等形式出现的旧规范词（只在明确历史/禁止语境才可保留）。
LEGACY = {
    "-kŭ": re.compile("kŭ"),
    "旧疑问 -nya": re.compile(r"daphgenya|daphgenya"),
    "旧前缀 mal- 作例": re.compile(r"malgranda|malfrui|redaph\b|nefinitá|retroventet"),
}


def check_legacy_wording() -> None:
    for name in REQUIRED:
        p = ROOT / "docs" / name
        if not p.exists():
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if any(x in line for x in ("历史", "禁止", "旧", "不得", "不再", "代替", "替代")):
                continue
            for label, rx in LEGACY.items():
                if rx.search(line):
                    warn(f"docs/{name}:{i} 出现 {label}，请确认只在反例/历史语境：{line[:90]}")


def check_corpus() -> None:
    base = ROOT / "corpus"
    if not base.exists():
        warn("无 corpus 目录，跳过迁移扫描")
        return
    # 仅提示旧稿世界语残余与旧短复数潜在候选；最终以 migration 台账人工结论为准。
    esp = {"la", "kaj", "ĉu", "ĉar", "povas", "devus", "estas", "estis", "kion"}
    hit = Counter()
    for p in sorted(base.glob("*/*.md")):
        text = re.sub(r"^---.*?^---", "", p.read_text(encoding="utf-8"), flags=re.S | re.M)
        for tok in re.findall(r"[^\W\d_]+", text.lower()):
            if tok in esp:
                hit[tok] += 1
    if hit:
        warn("语料仍疑似有世界语形式（须按 migration 台账逐句复核）：" + "、".join(f"{k}×{v}" for k, v in hit.most_common()))
    else:
        warn("语料为迁移基线快照；逐句复核状态见 migration/corpus-review.csv，不把未人工裁定写成已审")


def main(argv: list[str]) -> int:
    print("Ueguden 规范统一版（复核稿）仓库验证")
    print("-" * 56)
    spec = check_standard()
    data = check_dict(spec)
    check_audit_and_decisions(data)
    check_docs(spec)
    check_legacy_wording()
    if "--corpus" in argv:
        check_corpus()
    for w in warns:
        print("  提示", w)
    for e in errors:
        print("  错误", e)
    print("-" * 56)
    if data:
        print(f"词典：{data['count']} 条 ｜ dict_rev={data['dict_rev']} ｜ standard={data.get('standard_version')}")
    print(f"错误 {len(errors)} ｜ 提示 {len(warns)}")
    if errors:
        return 1
    return 1 if warns and "--strict" in argv else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
