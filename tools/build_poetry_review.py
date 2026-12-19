# -*- coding: utf-8 -*-
"""为两首现存古体诗建立逐行复核工作表。

工作表不填造分析；每行各分析列留待标，旧诗原貌不动。
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    out = ROOT / "poetry" / "review"
    out.mkdir(parents=True, exist_ok=True)
    for src in sorted((ROOT / "corpus" / "poems").glob("*.md")):
        rows = []
        for i, line in enumerate(src.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            rows.append({"line": i, "text": line, "grammatical_line": "", "person": "", "case": "",
                         "focus": "", "syllable_count": "", "omission": "", "variant_note": "",
                         "status": "待逐行标注：不得倒推已符合古体表，也不追溯判错"})
        dst = out / (src.stem + ".csv")
        with dst.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["line", "text", "grammatical_line", "person", "case",
                                                "focus", "syllable_count", "omission", "variant_note", "status"])
            w.writeheader()
            w.writerows(rows)
        print(src.name, len(rows), "行 →", dst.relative_to(ROOT))


if __name__ == "__main__":
    main()
