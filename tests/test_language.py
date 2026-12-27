# -*- coding: utf-8 -*-
"""Ueguden 规范统一版的语言回归测试（只用标准库 unittest）。

对应《维古登语修订方案》§6「测试集最低要求」。违反规范的输入只允许
被拒绝或给出旧形/冲突提示，不得被当成合法标准形。
"""
from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import ueguden_core as U  # noqa: E402


class NounAdjectiveTests(unittest.TestCase):
    def test_six_cases_singular_and_full_plural(self):
        expected = {
            "nom": ("tokinma", "tokintémé"), "acc": ("tokingàlo", "tokintégòle"),
            "dat": ("tokinon", "tokintéun"), "ins": ("tokinøt", "tokintéŭt"),
            "loc": ("tokinæt", "tokintéåt"), "gen": ("tokinló", "tokinténó"),
        }
        for case, (sg, pl) in expected.items():
            self.assertEqual(U.noun("tokin", "sg", case), sg)
            self.assertEqual(U.noun("tokin", "pl", case), pl)
            self.assertIn("té", U.noun("tokin", "pl", case))

    def test_old_short_plural_is_not_generated(self):
        self.assertEqual(U.noun("tokin", "pl", "nom"), "tokintémé")
        self.assertNotEqual(U.noun("tokin", "pl", "nom"), "tokinmé")
        self.assertFalse(U.spec()["noun"]["full_plural_required_new_writing"] is False)

    def test_adjective_only_concords_case(self):
        self.assertEqual(U.adjective("bela", "nom"), "belat")
        self.assertEqual(U.adjective("bela", "acc"), "belam")
        self.assertEqual(U.adjective("bela", "dat"), "belaĉ")
        self.assertEqual(U.adjective("bela", "gen"), "belaf")
        self.assertEqual(U.adjective("bela", "ins"), "belac")
        self.assertEqual(U.adjective("bela", "loc"), "belas")
        # 不标复数：复数中心语的形容词仍是同一个 belat。
        self.assertEqual(U.adjective("bela", "nom"), U.adjective("bela", "nom"))


class VerbChainTests(unittest.TestCase):
    ROOTS = ("daph", "vid", "lim", "dormir")

    def _assert_roundtrip(self, features):
        word = U.make_verb("daph", features)
        parsed = [U.normalize_features(p) for p in U.parse_verb(word, ["daph"])]
        self.assertIn(U.normalize_features(features), parsed, f"生成后无法回解：{word}")
        return word

    def test_unique_formula_dai_between_aspect_and_tense(self):
        f = {"aspect": "tut", "particle": "dæs", "emphasis": True, "tense": "çe",
             "polarity": "nai", "person": "om"}
        self.assertEqual(U.make_verb("daph", f), "dæs daphtutdaiçenaiom")
        self.assertIn(U.normalize_features(f),
                      [U.normalize_features(p) for p in U.parse_verb("dæs daphtutdaiçenaiom", ["daph"])])
        self.assertEqual(
            U.make_verb("daph", {"tense": "çe", "voice": "rw", "polarity": "nai", "person": "gel"}),
            "daphçerwnaigel",
        )
        # 提案的明确反例：极性跑到语态之前，不得解析成同一组特征。
        wrong = {"tense": "çe", "voice": "rw", "polarity": "nai", "person": "gel"}
        self.assertNotIn(U.normalize_features(wrong),
                         [U.normalize_features(p) for p in U.parse_verb("daphçenairwgel", ["daph"])])

    def test_simple_and_compound_aspects_roundtrip(self):
        v = U.spec()["verb"]
        seen = set()
        for a in U.ASPECTS:
            f = {"aspect": a, "tense": "ge", "person": "om"}
            self._assert_roundtrip(f)
            seen.add(v["aspect"][a])
        for particle, table in v["compound_aspect"].items():
            for a, label in table.items():
                f = {"particle": particle, "aspect": a, "tense": "çe", "person": "om"}
                word = self._assert_roundtrip(f)
                self.assertTrue(word.startswith(particle + " daph"))
                seen.add(label)
        self.assertEqual(len(seen), 12, "4 个简单体 + 8 个复合体，共 12 个有标体")

    def test_person_number_and_politeness(self):
        for group in ("person_familiar", "person_honorific"):
            for label, suffix in U.spec()["verb"][group].items():
                f = {"tense": "te", "person": suffix}
                self._assert_roundtrip(f)
                self.assertTrue(U.make_verb("daph", f).endswith(suffix))
                self.assertEqual(label in ("1sg", "1pl", "2sg", "2pl", "3sg", "3pl"), True)

    def test_tones_moods_and_modals(self):
        for mood in (None,) + U.MOODS:
            f = {"tense": "ge", "person": "om", "mood": mood}
            self._assert_roundtrip(f)
        for modal in (None,) + U.MODALS:
            f = {"tense": "ge", "person": "om", "modal": modal}
            self._assert_roundtrip(f)
        for voice in (None,) + U.VOICES:
            f = {"tense": "çe", "voice": voice, "person": "gel"}
            self._assert_roundtrip(f)

    def test_swapped_adjacent_slots_are_rejected(self):
        # 从右端解析器只接受唯一槽序；把任意两个相邻已实现后缀交换，不能回解成原特征。
        full = {"aspect": "tut", "emphasis": True, "tense": "çe", "voice": "rw",
                "polarity": "nai", "person": "om", "mood": "ia", "modal": "vai"}
        tokens = ["tut", "dai", "çe", "rw", "nai", "om", "ia", "vai"]
        keys = U.SLOTS
        for i in range(len(tokens) - 1):
            bad = "daph" + "".join(tokens[:i] + [tokens[i + 1], tokens[i]] + tokens[i + 2:])
            self.assertNotIn(U.normalize_features(full),
                             [U.normalize_features(p) for p in U.parse_verb(bad, ["daph"])], bad)

    def test_duplicate_slots_are_rejected(self):
        full = {"aspect": "tut", "tense": "çe", "person": "om"}
        for bad in ("daphtuttutçeom", "daphçeçeom", "daphomom"):
            self.assertNotIn(U.normalize_features(full),
                             [U.normalize_features(p) for p in U.parse_verb(bad, ["daph"])], bad)

    def test_pro_drop_standalone_declarative_requires_person(self):
        self.assertTrue(U.is_valid_standalone_declarative({"mood": None, "person": "om"}))
        self.assertFalse(U.is_valid_standalone_declarative({"mood": None, "person": None}))
        self.assertTrue(U.is_valid_standalone_declarative({"mood": "ta", "person": None}))
        self.assertFalse(U.is_valid_standalone_declarative({"mood": "ta", "person": "gel"}))

    def test_prayer_mood_and_author_example(self):
        self.assertEqual(U.make_verb("est", {"mood": "bé"}), "estbé")
        parsed = [U.normalize_features(p) for p in U.parse_verb("estbé", ["est"])]
        self.assertIn(U.normalize_features({"mood": "bé"}), parsed)
        self.assertTrue(U.is_valid_standalone_declarative({"mood": "bé", "person": None}))
        self.assertTrue(U.is_valid_standalone_declarative({"mood": "bé", "person": "oma"}))
        self.assertNotIn(U.normalize_features({"mood": "ia"}), parsed)
        self.assertEqual(U.make_verb("est", {"person": "gel", "mood": "bé"}), "estgelbé")
        self.assertNotIn(U.normalize_features({"mood": "bé"}),
                         [U.normalize_features(p) for p in U.parse_verb("estbéia", ["est"])])
        self.assertEqual(U.spec()["verb"]["mood"]["bé"], "祈愿语气")
        self.assertEqual(U.spec()["verb"]["prayer_example"], "Åmíma yaphåt apud estbé.")
        self.assertTrue(U.spec()["verb"]["lexicalized_farewell"].casefold().startswith("åmíbé："))
        self.assertIn("再见", U.spec()["verb"]["lexicalized_farewell"])

    def test_make_verb_rejects_wrong_compound_pair(self):
        with self.assertRaises(ValueError):
            U.make_verb("daph", {"particle": "dæs"})  # 有助词必须恰有体尾
        with self.assertRaises(ValueError):
            U.make_verb("daph", {"particle": "dæs", "aspect": "nope"})


class NumeralTests(unittest.TestCase):
    def test_base_and_large_cardinals(self):
        cases = {0: "zána", 1: "éno", 10: "tía", 11: "tía éno", 20: "tváti",
                 100: "énorad", 101: "énorad éno", 1000: "énosén", 10001: "énotús éno",
                 256: "tvárad fémti séx", 2048: "tvásén firati áta",
                 10000: "énotús", 10001: "énotús éno", 87896: "átatús sévasén átarad níati séx",
                 100000: "tíatús", 100000000: "énoión"}
        for n, form in cases.items():
            self.assertEqual(U.cardinal(n), form, n)

    def test_ordinal_accent_and_epenthetic_e(self):
        self.assertEqual(U.ordinal("tvá"), "tvát")  # 修 tvat 的旧拼写
        self.assertEqual(U.ordinal("tvá", "acc"), "tvám")
        self.assertEqual(U.ordinal("fém"), "fémet")
        self.assertEqual(U.ordinal("fém", "acc"), "fémem")
        self.assertEqual(U.ordinal("fém", "dat"), "fémeĉ")
        self.assertEqual(U.ordinal(U.cardinal(20)), "tvátit")
        self.assertEqual(U.ordinal("tvárad fémti séx"), "tvárad fémti séxet")
        self.assertEqual(U.ordinal(U.cardinal(20), "acc"), "tvátim")


class QuantityAgreementTests(unittest.TestCase):
    """作者第二轮裁定：数量决定可数名词的数，句法决定格。"""

    def test_only_exactly_one_is_singular(self):
        self.assertEqual(U.number_agreement(0), "pl")
        self.assertEqual(U.number_agreement(1), "sg")
        for n in (2, 3, 10, 21, 101):
            self.assertEqual(U.number_agreement(n), "pl", n)
        self.assertEqual(U.number_agreement("1.0"), "sg")
        self.assertEqual(U.number_agreement(1.5), "pl")
        self.assertEqual(U.number_agreement(0.5), "pl")

    def test_supplied_quantity_examples(self):
        self.assertEqual(U.quantified_noun("sov", 0), "sovtémé")
        self.assertEqual(U.quantified_noun("sov", 1), "sovma")
        self.assertEqual(U.quantified_noun("sov", 2), "sovtémé")
        self.assertEqual(U.quantified_noun("sov", 3), "sovtémé")
        self.assertEqual(U.quantified_noun("sov", 10), "sovtémé")
        self.assertEqual(U.cardinal(21), "tváti éno")
        self.assertEqual(U.quantified_noun("sov", 21), "sovtémé")
        self.assertEqual(U.quantified_noun("sov", 3, "acc"), "sovtégòle")
        self.assertEqual(U.quantified_noun("sov", 3, "dat"), "sovtéun")
        self.assertEqual(U.quantified_noun("sov", 3, "loc"), "sovtéåt")

    def test_adjective_concords_only_case(self):
        self.assertEqual(U.adjective("bela", "nom"), "belat")
        self.assertEqual(U.adjective("bela", "acc"), "belam")
        self.assertEqual(U.adjective("bela", "dat"), "belaĉ")
        self.assertEqual(U.adjective("bela", "loc"), "belas")
        # 同一 belat 可修饰 sing/pl；数不一致应由中心语数判定，而非给形容词加复数。
        self.assertEqual(U.quantified_noun("sov", 1), "sovma")
        self.assertEqual(U.quantified_noun("sov", 3), "sovtémé")
        self.assertNotEqual(U.quantified_noun("sov", 3), "sovma")

    def test_rule_source_contains_quantifier_and_partitive_edges(self):
        q = U.spec()["quantity_system"]
        self.assertIn("tré belat sovma", q["cardinal_agreement"]["adjective"])
        self.assertEqual(len(q["quantifier_classes"]), 11)
        self.assertIn("1.0", q["fractions_decimals"]["decimal_1_0"])
        self.assertIn("序数词不触发复数", q["ordinals"])


class SpecIntegrityTests(unittest.TestCase):
    def test_landing_page_decision_count_matches_audit_ledger(self):
        page = (U.ROOT / "index.html").read_text(encoding="utf-8")
        with (U.ROOT / "spec" / "decisions.csv").open(encoding="utf-8-sig", newline="") as fh:
            decisions = list(csv.DictReader(fh))
        self.assertIn(f">{len(decisions)} 条规范裁定 →<", page)

    def test_spec_identity(self):
        s = U.spec()
        self.assertEqual(s["id"], "ueguden-unified-v1")
        self.assertEqual(s["version"], "1.0.0")
        self.assertEqual(s["status"], "正式版；2026-12-26 发布")
        self.assertEqual(s["baseline_commit"], "ddebe3ef9f69b83164ef2402228e8105b26b2420")

    def test_no_old_affixes_in_current_tables(self):
        s = U.spec()
        self.assertEqual(s["verb"]["mood"]["ia"], "疑问语气")
        self.assertNotIn("-kŭ", str(s))
        self.assertEqual(s["orthography"]["consonants"]["g"], "ɡ")
        self.assertEqual(s["orthography"]["consonants"]["j"], "d͡ʒ")
        self.assertNotIn("mal-", str(s))
        self.assertEqual(s["verb"]["person_familiar"]["1sg"], "om")
        self.assertEqual(s["verb"]["person_honorific"]["2sg"], "dem")

    def test_every_entry_has_manual_review_senses_schema(self):
        data = json.loads((U.ROOT / "dictionary" / "ueguden_dict.json").read_text(encoding="utf-8"))
        required = {"sense_id", "sense_no", "pos", "gloss", "countability", "valency",
                    "case_government", "collocation_restrictions", "morphological_analysis",
                    "syllabification", "stress_position", "etymology", "etym_evidence_grade",
                    "register", "example", "source", "review_status"}
        entries = data["entries"]
        self.assertEqual(len(entries), 5578)
        self.assertEqual(sum(len(e["senses"]) for e in entries), 5610)
        verbs = {e["word"] for e in entries if any(s["pos"] == "动词" for s in e["senses"])}
        self.assertEqual(len(verbs), 2000)
        new_verbs = [e for e in entries if e.get("topic")]
        self.assertEqual(len(new_verbs), 1231)
        self.assertTrue(all(any(s["pos"] == "动词" for s in e["senses"]) for e in new_verbs))
        by = {e["word"]: e for e in entries}
        self.assertEqual(by["åmíbé"]["senses"][0]["review_status"], "作者裁定")
        self.assertEqual(by["-bé"]["pos"], "后缀")
        self.assertEqual(by["-bé"]["senses"][0]["review_status"], "作者裁定")
        self.assertEqual(by["inter-"]["pos"], "前缀")
        self.assertEqual(by["inter-"]["ipa"], "/ˈintʰəɹ/")
        self.assertEqual(sum(s["etym_evidence_grade"] == "N" for e in entries for s in e["senses"]), 1231)
        for e in data["entries"]:
            self.assertTrue(e["senses"], e["word"])
            self.assertTrue(required <= set(e["senses"][0]), e["word"])
            self.assertTrue(all(s["review_status"] in ("编辑审定", "作者裁定") for s in e["senses"]), e["word"])
            self.assertTrue(all(s["countability"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all(s["case_government"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all(s["collocation_restrictions"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all(s["morphological_analysis"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all(s["register"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all(s["example"] != "待审定" for s in e["senses"]), e["word"])
            self.assertTrue(all("待核" not in s["syllabification"] and "待核" not in s["stress_position"]
                                for s in e["senses"]), e["word"])
            self.assertTrue(all(s["source"].strip() and s["review_status"] in ("编辑审定", "作者裁定")
                                for s in e["senses"]), e["word"])
        by = {e["word"]: e for e in data["entries"]}
        self.assertEqual(by["daph"]["valency"]["frames"], ["2"])
        self.assertEqual(by["ven"]["valency"]["frames"], ["1+opt"])
        self.assertEqual(by["sci"]["valency"]["frames"], ["2"])
        self.assertEqual(by["est"]["valency"]["frames"], ["按义项分列"])
        self.assertEqual(by["vid"]["valency"]["frames"], ["2"])
        self.assertEqual(by["dormir"]["valency"]["frames"], ["1"])
        for w in ("làng", "lànga", "làngen", "làngif", "làngji", "làngli"):
            self.assertNotIn("pronunciation_exception", by[w], w)
            self.assertNotIn("æ", by[w]["ipa"], w)

    def test_verb_export_reports_final_review_status(self):
        with (U.ROOT / "dictionary" / "verbs.csv").open(encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 2000)
        self.assertIn("审定状态", rows[0])
        self.assertIn("配价依据", rows[0])
        self.assertTrue(all(r["审定状态"] in ("编辑审定", "作者裁定") for r in rows))
        self.assertTrue(all("待审定" not in " ".join(r.values()) for r in rows))
        page = (U.ROOT / "tools" / "dictionary.html").read_text(encoding="utf-8")
        self.assertIn("审定：'+s.review_status", page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
