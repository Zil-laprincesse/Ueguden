# -*- coding: utf-8 -*-
"""Ueguden 规范统一版 1.0.0 的纯规则内核。

只读取 spec/ueguden-v1.json。所有生成、解析和测试共享这一份数据源，
不引入 spec 以外的语言规则。
"""
from __future__ import annotations

import json
from functools import lru_cache
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "spec" / "ueguden-v1.json"


@lru_cache(maxsize=1)
def spec() -> dict[str, Any]:
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# 名词、形容词
# ---------------------------------------------------------------------------

def noun(root: str, number: str = "sg", case: str = "nom") -> str:
    """生成常规体名词；复数为 -té + 与数一致的格尾。"""
    s = spec()["noun"]
    if number == "sg":
        return root + s["singular"][case]
    if number == "pl":
        return root + s["plural_marker"] + s["plural"][case]
    raise ValueError(f"未知的数：{number}")


def adjective(lemma: str, case: str = "nom") -> str:
    """形容词只取格一致后缀，不标复数。"""
    return lemma + spec()["adjective"]["concord"][case]


# ---------------------------------------------------------------------------
# 动词：生成与从右端试解
# ---------------------------------------------------------------------------

SLOTS = spec()["verb"]["slot_order"]
ASPECTS = tuple(spec()["verb"]["aspect"])
TENSES = tuple(spec()["verb"]["tense"])
VOICES = ("ona", "rw", "de", "mŭ")
POLARITY = ("nai",)
PERSON_FAM = spec()["verb"]["person_familiar"]
PERSON_HON = spec()["verb"]["person_honorific"]
MOODS = tuple(spec()["verb"]["mood"])
MODALS = tuple(spec()["verb"]["modal"])


def make_verb(root: str, features: dict[str, Any]) -> str:
    """按唯一槽序生成动词或带复合体助词的谓语。

    features 的键：
      aspect: 4 个简单体尾之一或 None
      particle: None / "dæs" / "dæ"；有 particle 时必须恰有一个体尾
      emphasis: bool（-dai）
      tense, voice, polarity, person, mood, modal: 后缀字符串或 None
    """
    allowed = {"aspect", "particle", "emphasis", "tense", "voice", "polarity",
               "person", "mood", "modal"}
    extra = set(features) - allowed
    if extra:
        raise ValueError(f"未知特征：{sorted(extra)}")
    aspect = features.get("aspect")
    particle = features.get("particle")
    if particle is not None:
        if particle not in spec()["verb"]["compound_particles"]:
            raise ValueError("未知复合体助词")
        if aspect not in spec()["verb"]["compound_aspect"][particle]:
            raise ValueError("复合体助词与体尾必须成固定配对")
        if features.get("emphasis"):  # 助词仍紧邻动词，-dai 在体尾之后
            pass
    elif aspect is not None and aspect not in ASPECTS:
        raise ValueError("未知体尾")
    affixes: list[str] = []
    if aspect is not None:
        affixes.append(aspect)
    if features.get("emphasis"):
        affixes.append("dai")
    for k in ("tense", "voice", "polarity", "person", "mood", "modal"):
        v = features.get(k)
        if v is not None:
            affixes.append(v)
    word = root + "".join(affixes)
    return (particle + " " + word) if particle else word


def normalize_features(features: dict[str, Any]) -> dict[str, Any]:
    """补全可省略槽的默认值，供生成与回解的完整性比较。"""
    norm: dict[str, Any] = {k: None for k in ("aspect", "particle", "tense", "voice",
                                               "polarity", "person", "mood", "modal")}
    norm.update({k: v for k, v in features.items() if k != "emphasis"})
    norm["emphasis"] = bool(features.get("emphasis", False))
    return norm


def _suffix_options() -> dict[str, tuple[str | None, ...]]:
    v = spec()["verb"]
    people = tuple(v["person_familiar"].values()) + tuple(v["person_honorific"].values())
    return {
        "aspect": (None,) + ASPECTS,
        "emphasis": (None, "dai"),
        "tense": (None,) + TENSES,
        "voice": (None,) + VOICES,
        "polarity": (None,) + POLARITY,
        "person": (None,) + people,
        "mood": (None,) + MOODS,
        "modal": (None,) + MODALS,
    }


def _parse_one(word: str, root: str) -> list[dict[str, Any]]:
    """按槽序从右端递归试解；返回全部合法特征，不擅取第一个。"""
    if not word.startswith(root):
        return []
    rest = word[len(root):]
    opts = _suffix_options()
    out: list[dict[str, Any]] = []

    def walk(i: int, pos: int, acc: dict[str, Any]) -> None:
        if i == len(SLOTS):
            if pos == len(rest):
                out.append(dict(acc))
            return
        name = SLOTS[i]
        for value in opts[name]:
            token = "" if value is None else value
            if rest.startswith(token, pos):
                if name == "emphasis":
                    acc[name] = value is not None
                else:
                    acc[name] = value
                walk(i + 1, pos + len(token), acc)

    walk(0, 0, {})
    return out


def parse_word(word: str, roots: tuple[str, ...] | list[str]) -> list[tuple[str, dict[str, Any]]]:
    """返回 (root, 特征) 候选；多解全部保留。"""
    parsed: list[tuple[str, dict[str, Any]]] = []
    for root in roots:
        for f in _parse_one(word, root):
            parsed.append((root, f))
    return parsed


def parse_verb(word: str, roots: tuple[str, ...] | list[str]) -> list[dict[str, Any]]:
    """只返回与 make_verb 同形的特征；带助词时要校验紧邻与配对。"""
    particle = None
    body = word
    if " " in word:
        particle, body = word.split(" ", 1)
        if particle not in spec()["verb"]["compound_particles"]:
            return []
    out: list[dict[str, Any]] = []
    for root, f in parse_word(body, roots):
        if particle is not None:
            if f.get("aspect") not in spec()["verb"]["compound_aspect"][particle]:
                continue
            f["particle"] = particle
        elif f.get("aspect") not in (None,) + ASPECTS:
            continue
        out.append(f)
    return out


def is_valid_standalone_declarative(features: dict[str, Any]) -> bool:
    """独立谓语完整性：陈述须标人称；祈使与祈愿按各自规则处理省略。"""
    if features.get("mood") == "ta":
        return features.get("person") in (None, PERSON_FAM["2sg"], PERSON_FAM["2pl"])
    if features.get("mood") == "bé":
        return True  # 零人称祈愿按第三人称单数解释
    return features.get("person") is not None


# ---------------------------------------------------------------------------
# 数词
# ---------------------------------------------------------------------------

_CARD = {v: k for k, v in spec()["numerals"]["cardinals"].items()}
_SMALL = {k: v for k, v in _CARD.items() if 1 <= k <= 10}


def ordinal_last(word: str) -> str:
    """只把最后一个实际读出的数词变成序数。"""
    # 多词数词只改末词；以空格分隔。
    parts = word.split(" ")
    w = parts[-1]
    if w in spec()["numerals"]["ordinal_examples"]:
        new = spec()["numerals"]["ordinal_examples"][w]
    else:
        # 由乘积构成的 tváti、tvárad 等以元音结尾，直接 -t；
        # 个位辅音尾词已列在表内。
        new = w + ("t" if w[-1] in "aeiouáéíóúæøåãŭ" else "et")
    parts[-1] = new
    return " ".join(parts)


def ordinal(word: str, case: str = "nom") -> str:
    """序数词按形容词格尾变格；辅音尾插 e。"""
    if " " in word:
        prefix, last = word.rsplit(" ", 1)
        return prefix + " " + ordinal(last, case)
    sfx = spec()["adjective"]["concord"][case]
    if word[-1] in "aeiouáéíóúæøåãŭ":
        return word + sfx
    return word + "e" + sfx


def number_agreement(value: object) -> str:
    """作者第二轮数量系统：只有整个数值恰为 1 才取单数，其余取复数。

    0、2、3、10、21 及 0.5、1.5 都取复数；1.0 按一个单位取单数。
    分数部分结构（半所房子、三分之一座建筑）由句法部分关系决定，
    不能只凭数值替换，故此函数仅用于数量词计数的数一致。
    """
    try:
        d = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"不是可判定数值：{value!r}") from exc
    if not d.is_finite():
        raise ValueError("数量必须是有限数值")
    return "sg" if d == Decimal(1) else "pl"


def quantified_noun(root: str, value: object, case: str = "nom") -> str:
    """数词后的可数名词：数量决定数，句法（case）决定格。"""
    return noun(root, number_agreement(value), case)


def _under_10000(n: int) -> list[str]:
    """1–9999 的基数词块（十位和个位按现有十进位规则）。"""
    assert 1 <= n <= 9999
    out: list[str] = []
    th, rem = divmod(n, 1000)
    hu, rem = divmod(rem, 100)
    te, un = divmod(rem, 10)
    if th:
        out.append(_SMALL[th] + "sén")
    if hu:
        out.append(_SMALL[hu] + "rad")
    if te == 1:
        out.append("tía")  # 10；11–19 由 tía + 个位
        if un:
            out.append(_SMALL[un])
    else:
        if te:
            out.append(_SMALL[te] + "ti")
        if un:
            out.append(_SMALL[un])
    return out


def cardinal(n: int) -> str:
    """0–999,999,999 的基数词。只实现提案点名的十进位与四位组。

    量词空位不发音（如 101 = énorad éno）。编号的逐位 zána 读法另属转录，
    不在本函数范围，避免把未规定的编号读法写成标准。
    """
    if not 0 <= n < 1_000_000_000:
        raise ValueError("超出 Ueguden 1.0.0 已规定的数词范围")
    if n == 0:
        return "zána"
    if n < 10000:
        return " ".join(_under_10000(n))
    high, low = divmod(n, 10000)
    parts: list[str] = []
    if high >= 10000:  # 亿位及以上
        yi, wan = divmod(high, 10000)
        parts.append(" ".join(_under_10000(yi)) + "ión")
        if wan:
            parts.extend(_under_10000(wan))
            parts[-1] += "tús"
    else:
        parts.extend(_under_10000(high))
        parts[-1] += "tús"
    if low:
        parts.extend(_under_10000(low))
    return " ".join(parts)
