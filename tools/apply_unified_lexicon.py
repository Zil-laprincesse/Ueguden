# -*- coding: utf-8 -*-
"""把《维古登语修订方案》中可直接裁决的词典修改写入 JSON（幂等）。

不新增或删除词条；不编造义项、配价、词源。无证据的字段保持缺省，
并在 spec/dictionary-review.csv 标记“待逐义项复核”。
"""
from __future__ import annotations

import csv
from sense_review import concordance, review
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "dictionary" / "ueguden_dict.json"
REVIEW_CSV = ROOT / "spec" / "dictionary-review.csv"


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    entries = data["entries"]
    # An adjudicated lexicon is authoritative. The initial review migration below
    # must never replace the full sense records with baseline placeholders.
    if data.get("dictionary_revision") == "unified-v1-editor-adjudicated":
        with REVIEW_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
            fields = ["uid", "n", "word", "pos", "ipa", "valency", "status",
                      "flags", "editorial_frames", "form_refs", "unresolved"]
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            for e in entries:
                senses = e.get("senses", [])
                explicit = [s for s in senses if s.get("frame_source") in ("作者明示", "据作者明示拆分")]
                proposals = [s.get("case_government", "") for s in senses if s.get("pos") == "动词"]
                flags = []
                if e.get("topic"):
                    flags.append("编辑拟词")
                if e.get("previous_ipa"):
                    flags.append("IPA 已编辑调整；旧值保留")
                writer.writerow({
                    "uid": e["uid"], "n": e["n"], "word": e["word"],
                    "pos": e["pos"], "ipa": e["ipa"],
                    "valency": " / ".join(s.get("case_government", "") for s in explicit),
                    "status": "编辑审定", "flags": "；".join(flags),
                    "editorial_frames": " / ".join(dict.fromkeys(proposals)),
                    "form_refs": " ".join(e.get("form_refs", [])), "unresolved": "",
                })
        print(f"已保留编辑审定版 {len(entries)} 条；更新逐词头审核摘要")
        return
    # 稳定引用 ID：以统一版基线第七版 n 为初始顺序一次发放；以后 n 可重排，uid 不变。
    refs = concordance()
    for e in entries:
        e.setdefault("uid", f"U7-{e['n']:04d}")
        # 幂等清理旧试验留下的临时说明
        e.pop("pronunciation_exception", None)
        e.pop("valency", None)

    by = {e["n"]: e for e in entries}

    # §4.2：可直接判定的漏送气。
    by[717]["ipa"] = "/doˈkʰ.tʰri.no/"
    by[717]["review_note"] = "统一版：补 k 的送气 /kʰ/；仍列为待试听复核。"
    by[3044]["ipa"] = "/pro.d͡ʒəkʰˈkiː.lo/"
    by[3044]["review_note"] = "统一版：补词干 k 的 /kʰ/；c 仍为 /k/；待试听复核。"

    # §4.2：oe 读法逐条按词源/辨音保留，不机械重拼；仅登记为规范读音例外。
    oe = {
        16: "açoen：词条原音 /ˈa.so.ən/ 的 oe 分读按词源/词素说明登记为例外；待复核。",
        111: "amikoelf：词条原音 /a.mi.kʰoˈelf/ 的 o+e 按词素分界登记例外；待复核。",
        1086: "foedus：借词原音 /foˈedus/ 的 oe 分读登记例外；待复核。",
        2633: "oboediar：借词原音 /oˈbo.e.djaɹ/ 的 oe 分读登记例外；待复核。",
        2635: "oboedientli：词条原音 /o.bo.e.diˈentʰ.li/ 的 oe 分读登记例外；待复核。",
        2935: "poema：借词原音 /poˈe.ma/ 的 oe 分读登记例外；待复核。",
        2936: "poena：词条原音 /poˈena/ 的 oe 分读登记例外；待复核。",
        2937: "poesis：词条原音 /poˈesis/ 的 oe 分读登记例外；待复核。",
    }
    for n, why in oe.items():
        by[n]["pronunciation_exception"] = {"class": "lexical_syllabification", "note": why, "status": "复核稿例外，待试听"}

    # 作者第二轮裁定：不批准 làng 历史读音例外，撤销例外并按统一版规则重新生成六个音标。
    # à 只标重音、元音仍 /a/；n 在 g 前同化 /ŋ/；g 一律 /ɡ/；非重读 e→/ə/。
    rule_lang = {
        2102: "/laŋɡ/", 2103: "/ˈlaŋ.ɡa/", 2104: "/ˈlaŋ.ɡən/",
        2105: "/ˈlaŋ.ɡif/", 2106: "/ˈlaŋɡ.d͡ʒi/", 2107: "/ˈlaŋɡ.li/",
    }
    for n, revised in rule_lang.items():
        by[n]["ipa"] = revised
        by[n]["review_note"] = "作者第二轮裁定：撤销 làng 历史读音例外，按规则重化为 " + revised

    # §4.2：iter- 词族标记为“旧读待重新试定”，不伪造新的正式 IPA。
    for n in range(1605, 1615):
        by[n]["ipa_status"] = "待试听复核：沿用的旧前缀读法不含现役 iter- 的 /i.tʰəɹ/；候选未定为正式音标。"

    # 作者第二轮明示的六个动词配价（其余动词仍不得编造）。
    valency = {
        745: (["1"], "主格＋动词", "睡觉。", "作者第二轮裁定：dormir 一价：主格＋动词。"),
        578: (["2"], "主格＋宾格＋动词", "阅读。", "作者第二轮裁定：daph 二价；上下文可省受事但词典保留受事角色。"),
        4199: (["2"], "主格＋宾格＋动词", "看（静态）。", "作者第二轮裁定：vid 二价：主格＋宾格＋动词。"),
        4162: (["1+opt"], "主格＋可选与格＋动词", "来。", "作者第二轮裁定：ven 一价，可附目标；主格＋可选与格＋动词。"),
        3343: (["2"], "主格＋宾格或命题从句＋动词", "知道。", "作者第二轮裁定：sci 二价；主格＋宾格或命题从句＋动词。"),
        923: (["按义项分列"], "系词结构／存在结构", "是（状态）。", "作者第二轮裁定：est 按义项分别规定；系词结构或存在结构；义项拆分待人工审定。"),
    }
    for n, (frames, structure, _, basis) in valency.items():
        by[n]["valency"] = {"frames": frames, "structure": structure, "basis": basis, "status": "作者已明示配价；例句与细目待审"}

    # 作者第二轮《词典人工证据不足的问题》：每条每个义项具备统一字段；无证据一律写“待审定”，不造内容。
    for e in entries:
        if e.get("topic") and e["n"] > 4344:
            continue  # 新拟词自带义项，不套用第七版复核规则
        known = e["n"] in valency
        sense = {
            "sense_id": f"{e['uid']}-S1", "sense_no": 1, "pos": e["pos"], "gloss": e["gloss"],
            "countability": "待审定",
            "valency": valency[e["n"]][0] if known else "待审定",
            "case_government": valency[e["n"]][1] if known else "待审定",
            "collocation_restrictions": "待审定",
            "morphological_analysis": "待审定",
            "syllabification": "待审定",
            "stress_position": "待审定",
            "etymology": e["etym"],
            "etym_evidence_grade": "待审定",
            "register": "待审定",
            "example": "待审定",
            "source": "词典第七版基线词条（归档）；统一版人工审校底表",
            "review_status": "配价已由作者第二轮明示，其余字段待审定" if known else "待审定",
        }
        review(e, sense, refs)

    data["standard"] = "ueguden-unified-v1"
    data["standard_version"] = "1.0.0-review.2"
    data.setdefault("dictionary_revision", "unified-v1-review")
    data["count"] = len(entries)
    data["lexicon_schema"] = "ueguden-sense-v1"
    data.setdefault("review_note",
        "基于词典第七版 4344 条的规范统一复核稿；未增删词条；"
        "词源/义项保留原文；未逐条核定的配价、读音等字段未伪造。"
    )
    JSON_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 全量逐条审计清单：全部有明确状态，不把“结构已检”写成“语义已审”。
    rows = []
    for e in entries:
        n = e["n"]
        flags = []
        val = ""
        status = e["senses"][0]["review_status"]
        if n in oe:
            flags.append("oe 读音例外")
        if 2102 <= n <= 2107:
            flags.append("已按作者第二轮裁定撤销历史例外并重化 IPA")
        if 1605 <= n <= 1614:
            flags.append("iter- 词族旧 IPA 待试听重定")
        if n in (717, 3044):
            flags.append("已补 kʰ，待试听")
        if n in valency:
            val = " / ".join(valency[n][0]) + "：" + valency[n][1]
            status = "配价有作者第二轮明示依据；其余人工审定项待复核"
            flags.append("valency 已按作者第二轮裁定写入")
        proposals = [s["case_government"] for s in e["senses"] if s.get("frame_source") == "编辑推定"]
        rows.append({
            "uid": e["uid"], "n": n, "word": e["word"], "pos": e["pos"],
            "ipa": e["ipa"], "valency": val, "status": status,
            "flags": "；".join(flags),
            "editorial_frames": " / ".join(proposals),
            "form_refs": " ".join(e["form_refs"]),
            "unresolved": "；".join(s["sense_id"] + " " + ",".join(k for k,v in s.items() if v=="待审定") for s in e["senses"]),
        })
    with REVIEW_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"已写 {len(entries)} 条统一版词典记录；审核清单 {len(rows)} 行")


if __name__ == "__main__":
    main()
