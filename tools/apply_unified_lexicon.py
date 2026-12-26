# -*- coding: utf-8 -*-
"""从正式词典 JSON 重建逐词头审定索引，不修改词条内容。"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "dictionary" / "ueguden_dict.json"
REVIEW_CSV = ROOT / "spec" / "dictionary-review.csv"
FIELDS = ["uid", "n", "word", "pos", "ipa", "valency", "status",
          "flags", "editorial_frames", "form_refs", "unresolved"]


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    if data.get("standard_version") != "1.0.0" or data.get("lexicon_schema") != "ueguden-sense-v1":
        raise SystemExit("拒绝从非正式版或未审定词典生成发布索引。")
    entries = data["entries"]
    rows = []
    for entry in entries:
        senses = entry.get("senses", [])
        statuses = list(dict.fromkeys(sense.get("review_status", "") for sense in senses))
        explicit = [sense for sense in senses if sense.get("frame_source") in ("作者明示", "据作者明示拆分")]
        frames = list(dict.fromkeys(sense.get("case_government", "") for sense in senses
                                    if sense.get("pos") == "动词"))
        flags = []
        if entry.get("topic"):
            flags.append("编辑新造")
        if entry.get("previous_ipa"):
            flags.append("IPA 已编辑调整；旧值保留")
        rows.append({
            "uid": entry["uid"], "n": entry["n"], "word": entry["word"],
            "pos": entry["pos"], "ipa": entry["ipa"],
            "valency": " / ".join(sense.get("case_government", "") for sense in explicit),
            "status": " / ".join(statuses), "flags": "；".join(flags),
            "editorial_frames": " / ".join(frames),
            "form_refs": " ".join(entry.get("form_refs", [])), "unresolved": "",
        })
    with REVIEW_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已从 Ueguden 1.0.0 JSON 重建 {len(rows)} 条词头审定索引；未修改词条。")


if __name__ == "__main__":
    main()
