# -*- coding: utf-8 -*-
"""可回滚的保守语料迁移：只做提案 §2.1 可判定的短复数补 -té。

基线永远是 archive/corpus-v7-pre-unification/；逐行保存原文、新文、规则和状态。
不做语义改写、不把未人工回译的句子标为已审、不把 mal- 等词汇化形式盲替换。
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "archive" / "corpus-v7-pre-unification"
OUT = ROOT / "corpus"
MIG = ROOT / "migration"
ENDS = ["gòle", "mé", "un", "ŭt", "åt", "nó"]


def main() -> None:
    lexicon = json.loads((ROOT / "dictionary" / "ueguden_dict.json").read_text(encoding="utf-8"))
    nouns = {e["word"].lower() for e in lexicon["entries"] if "名词" in e["pos"] and "代词" not in e["pos"]}
    rows = []
    summary = []
    legacy_rows = []
    for src in sorted(BASE.glob("*/*.md")):
        rel = src.relative_to(BASE)
        original = src.read_text(encoding="utf-8")
        lines = original.splitlines()
        new_lines = []
        counts = Counter()
        for lineno, line in enumerate(lines, 1):
            def repl(m: re.Match) -> str:
                tok = m.group(0)
                low = tok.lower()
                for suffix in sorted(ENDS, key=len, reverse=True):
                    if low.endswith(suffix):
                        base = low[: -len(suffix)]
                        if base.endswith("té"):
                            return tok
                        if base in nouns:
                            cand = base + "té" + suffix
                            if tok[0].isupper():
                                cand = cand[0].upper() + cand[1:]
                            counts["short_plural"] += 1
                            return cand
                return tok

            new = re.sub(r"[^\W\d_]+", repl, line)
            changed = new != line
            rows.append({
                "file": str(rel).replace("\\", "/"), "line": lineno,
                "original": line, "new": new, "changed": "yes" if changed else "no",
                "rule": "§2.1 旧短复数→完整 -té+复数格尾" if changed else "",
                "review_status": "拟改：仅形态替换；中文原意回译待作者复核" if changed
                else "未改：无本版可自动裁决的替换；原意复核待作者",
            })
            new_lines.append(new)
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text("\n".join(new_lines) + ("\n" if original.endswith("\n") else ""), encoding="utf-8")
        # 只登记、不盲改：旧词形常被屈折/派生包住，须逐句裁定是否反义、已词汇化或拼写误用。
        legacy_rx = re.compile(r"(?i)kŭ|ĝ|\bmal[a-zà-ǿ]+\b")
        for lineno, line in enumerate(new_lines, 1):
            hits = legacy_rx.findall(line)
            if hits:
                legacy_rows.append({"file": str(rel).replace("\\", "/"), "line": lineno,
                                    "tokens": "、".join(dict.fromkeys(hits)),
                                    "action": "未改：待逐句判定旧形/词汇化反义词/拼写，不自动删除或替换"})
        summary.append({"file": str(rel).replace("\\", "/"), "lines": len(lines),
                        "changed_lines": sum(1 for r in rows if r["file"] == str(rel).replace("\\", "/") and r["changed"] == "yes"),
                        "replacements": counts["short_plural"]})
    MIG.mkdir(exist_ok=True)
    with (MIG / "corpus-review.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "line", "original", "new", "changed", "rule", "review_status"])
        w.writeheader()
        w.writerows(rows)
    (MIG / "corpus-review-summary.json").write_text(
        json.dumps({"baseline": "archive/corpus-v7-pre-unification", "files": summary,
                    "changed_lines": sum(x["changed_lines"] for x in summary),
                    "replacements": sum(x["replacements"] for x in summary),
                    "status": "仅形态机械拟改；未完成逐句人工原意回译；不得宣称全量已审"}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    with (MIG / "legacy-wording.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "line", "tokens", "action"])
        w.writeheader()
        w.writerows(legacy_rows)
    print("迁移完成（保守形态替换）：", sum(x["replacements"] for x in summary), "处；",
          sum(x["changed_lines"] for x in summary), "行；全部行已登记")


if __name__ == "__main__":
    main()
