# -*- coding: utf-8 -*-
"""生成古 Ueguden 77 个逐格阴性样例行（42+21+7+7）。

这些行只是形态表试写样例，不是对任何现存诗句的判读，也不改变旧诗。
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = ["主格", "宾格", "与格", "工具格", "方位格", "属格", "夺格"]

NOUN = {
    "1sg": ["-ma", "-gàló", "-on", "-øt", "-æt", "-ló", "-sa"],
    "1pl": ["-mé", "-góle", "-un", "-ŭt", "-åt", "-nó", "-se"],
    "2sg": ["-mo", "-gàsó", "-ŭn", "-at", "-ãt", "-tú", "-so"],
    "2pl": ["-mŭ", "-gòse", "-én", "-ét", "-ut", "-mö", "-sæ"],
    "3sg": ["-mu", "-gàtó", "-an", "-ut", "-fa", "-ty", "-sw"],
    "3pl": ["-mø", "-gòte", "-øn", "-it", "-fe", "-äb", "-sy"],
}
VERB = {
    "1": ["-om", "-der", "-gel", "-omo", "-sil", "-rá", "-ky"],
    "2": ["-oma", "-das", "-gal", "-dem", "-sól", "-ro", "-ka"],
    "3": ["-os", "-dap", "-tíz", "-taph", "-sal", "-ru", "-ké"],
}
ADJ = ["-t", "-àt", "-òt", "-èt", "-óf", "-ãf", "-ŭf"]
ADV = ["-x", "-àx", "-òx", "-èx", "-óp", "-ãp", "-ŭp"]


def main() -> None:
    rows: list[dict[str, str]] = []
    for person, vals in NOUN.items():
        for col, suffix in zip(COLS, vals):
            rows.append({"table": "noun42", "row": person, "column": col, "suffix": suffix,
                         "sample_note": f"名词按所指选行、按角色选列；{person} {col}；行已含数，禁再叠 -té"})
    for person, vals in VERB.items():
        for col, suffix in zip(COLS, vals):
            rows.append({"table": "verb21", "row": person, "column": col, "suffix": suffix,
                         "sample_note": f"动词默认主语人称选行、主格选列；{person} {col}；突出该参与者可作焦点"})
    for col, suffix in zip(COLS, ADJ):
        rows.append({"table": "adj7", "row": "adj", "column": col, "suffix": suffix,
                     "sample_note": f"形容词随中心语格：{col}"})
    for col, suffix in zip(COLS, ADV):
        rows.append({"table": "adv7", "row": "adv", "column": col, "suffix": suffix,
                     "sample_note": f"副词随谓语焦点格：{col}"})
    assert len(rows) == 77
    out = ROOT / "poetry"
    out.mkdir(exist_ok=True)
    with (out / "old-ueguden-77-samples.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["table", "row", "column", "suffix", "sample_note"])
        w.writeheader()
        w.writerows(rows)
    print("已生成 77 个古体试写样例：", len(rows))


if __name__ == "__main__":
    main()
