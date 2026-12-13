# -*- coding: utf-8 -*-
"""生成《维古登语教程》（重编版）docx —— 排版美化 + 教学结构。

内容以《词典第七版》标准（含 -ia 疑问语气/亲昵小称、词干尾不省略）为准。
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
TEXTS = json.load(open(os.path.join(HERE, "texts.json"), encoding="utf-8"))["texts"]

# ---------------- 配色与字体 ----------------
INK = RGBColor(0x08, 0x1F, 0x5C)
MID = RGBColor(0x33, 0x4E, 0xAC)
SOFT = RGBColor(0x70, 0x96, 0xD1)
GRAY = RGBColor(0x5F, 0x63, 0x6E)
DARK = RGBColor(0x22, 0x22, 0x22)
HDR_FILL = "0B2A66"   # 表头深蓝
ALT_FILL = "EEF2FA"   # 隔行浅蓝
NOTE_FILL = "EAF1FB"  # 提示框浅蓝
LINE = "B7C6E8"       # 细线蓝

CN = "宋体"
CN_H = "微软雅黑"
LATIN = "Times New Roman"

doc = Document()

# 页面 A4 + 页边距
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.2)
sec.left_margin = sec.right_margin = Cm(2.4)


def _set_font(run, size, bold=False, italic=False, color=None, latin=LATIN, east=CN):
    run.font.name = latin
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    rf.set(qn("w:ascii"), latin)
    rf.set(qn("w:hAnsi"), latin)
    rf.set(qn("w:eastAsia"), east)


def _shade(el_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    el_pr.append(shd)


def _p_border(p, sides=("bottom",), color=LINE, size=8, space=4):
    ppr = p._p.get_or_add_pPr()
    pbr = ppr.find(qn("w:pBdr"))
    if pbr is None:
        pbr = OxmlElement("w:pBdr")
        ppr.append(pbr)
    for s in sides:
        e = OxmlElement("w:" + s)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(size))
        e.set(qn("w:space"), str(space))
        e.set(qn("w:color"), color)
        pbr.append(e)


def _par(spacing=1.35, before=2, after=6, align=None, indent=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = spacing
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if align:
        p.alignment = align
    if indent:
        pf.first_line_indent = Cm(indent)
    return p


def _rich(p, text, size=10.5, color=DARK, bold_color=None):
    """解析 **粗体** 片段。"""
    for i, part in enumerate(text.split("**")):
        if not part:
            continue
        r = p.add_run(part)
        bold = (i % 2 == 1)
        _set_font(r, size, bold=bold, color=(bold_color or INK) if bold else color)


def P(text, size=10.5, color=DARK, indent=0.74, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = _par(indent=indent, align=align)
    _rich(p, text, size=size, color=color)
    return p


def H1(text):
    p = _par(spacing=1.1, before=16, after=10)
    r = p.add_run(text)
    _set_font(r, 17, bold=True, color=INK, east=CN_H)
    _p_border(p, sides=("bottom",), color="0B2A66", size=12, space=6)
    return p


def H2(text):
    p = _par(spacing=1.1, before=10, after=5)
    r = p.add_run(text)
    _set_font(r, 13, bold=True, color=MID, east=CN_H)
    return p


def H3(text):
    p = _par(spacing=1.1, before=6, after=4)
    r = p.add_run(text)
    _set_font(r, 11, bold=True, color=INK)
    return p


def TBL(headers, rows, widths=None, font=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0]
    for j, h in enumerate(headers):
        c = hdr.cells[j]
        c.text = ""
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        _set_font(r, font + 0.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        _shade(c._tc.get_or_add_tcPr(), HDR_FILL)
    for i, row in enumerate(rows):
        cells = t.add_row().cells
        for j, v in enumerate(row):
            c = cells[j]
            c.text = ""
            p = c.paragraphs[0]
            r = p.add_run(str(v))
            _set_font(r, font, bold=(j == 0), color=DARK)
            if i % 2 == 1:
                _shade(c._tc.get_or_add_tcPr(), ALT_FILL)
    if widths:
        for j, w in enumerate(widths):
            for row in t.rows:
                row.cells[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def NOTE(text, label="注意"):
    p = _par(spacing=1.3, before=4, after=8)
    p.paragraph_format.left_indent = Cm(0.35)
    _p_border(p, sides=("left",), color=SOFT.__str__() if False else "7096D1", size=20, space=6)
    _shade(p._p.get_or_add_pPr(), NOTE_FILL)
    r = p.add_run("◆ " + label + "　")
    _set_font(r, 10, bold=True, color=INK)
    _rich(p, text, size=10, color=RGBColor(0x2A, 0x33, 0x50))
    return p


def EX(ug, zh=None, label=None):
    """示例：维古登语（Times 粗体，解析 **强调**）+ 中文。"""
    p = _par(spacing=1.25, before=1, after=4)
    p.paragraph_format.left_indent = Cm(0.35)
    if label:
        r = p.add_run(label + "　")
        _set_font(r, 10, bold=True, color=SOFT)
    _rich(p, ug, size=10.5, color=INK, bold_color=INK)
    if zh:
        r = p.add_run("　" + zh)
        _set_font(r, 10, color=GRAY)
    return p


def DIALOG(speaker, text):
    p = _par(spacing=1.25, before=1, after=4)
    p.paragraph_format.left_indent = Cm(0.35)
    r = p.add_run(speaker + "：")
    _set_font(r, 10.5, bold=True, color=MID, east=CN_H)
    _rich(p, text, size=10.5)
    return p


def Q(items):
    for i, it in enumerate(items, 1):
        p = _par(spacing=1.3, before=2, after=3)
        r = p.add_run("%d. " % i)
        _set_font(r, 10.5, bold=True, color=INK)
        _rich(p, it, size=10.5)
    return


def ANS(text):
    p = _par(spacing=1.25, before=0, after=6)
    p.paragraph_format.left_indent = Cm(0.35)
    r = p.add_run("▸ 答案　")
    _set_font(r, 9.5, bold=True, color=SOFT)
    _rich(p, text, size=9.5, color=GRAY, bold_color=GRAY)
    return p


def SUMMARY(points):
    p = _par(spacing=1.3, before=8, after=4)
    _p_border(p, sides=("left",), color="0B2A66", size=20, space=6)
    _shade(p._p.get_or_add_pPr(), "F4F1EA")
    r = p.add_run("本章要点")
    _set_font(r, 10.5, bold=True, color=INK)
    for pt in points:
        q = _par(spacing=1.25, before=0, after=3)
        q.paragraph_format.left_indent = Cm(0.6)
        r = q.add_run("· ")
        _set_font(r, 10, bold=True, color=MID)
        _rich(q, pt, size=10, color=DARK)


def RD_HEAD(n, theme, title, words):
    p = _par(spacing=1.1, before=12, after=2)
    r = p.add_run("课文 %d · %s · %s" % (n, theme, title))
    _set_font(r, 13, bold=True, color=MID, east=CN_H)
    r = p.add_run("　（约 %d 词）" % words)
    _set_font(r, 9.5, color=SOFT)


def RD_BODY(ug):
    p = _par(spacing=1.55, before=4, after=4)
    p.paragraph_format.left_indent = Cm(0.35)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _p_border(p, sides=("left",), color="0B2A66", size=18, space=8)
    _shade(p._p.get_or_add_pPr(), "F5F7FC")
    r = p.add_run(ug)
    _set_font(r, 10.5, color=INK, latin=LATIN, east=CN)


def RD_ZH(zh):
    p = _par(spacing=1.35, before=2, after=8)
    p.paragraph_format.left_indent = Cm(0.35)
    r = p.add_run("译　" + zh)
    _set_font(r, 9.5, color=GRAY)


def RD_Q(qs):
    p = _par(spacing=1.2, before=2, after=1)
    r = p.add_run("思考题")
    _set_font(r, 9.5, bold=True, color=MID)
    for i, q in enumerate(qs, 1):
        pp = _par(spacing=1.2, before=0, after=2)
        pp.paragraph_format.left_indent = Cm(0.6)
        r = pp.add_run("%d. " % i)
        _set_font(r, 9.5, bold=True, color=INK)
        _rich(pp, q, size=9.5, color=DARK)


# ================= 封面 =================
for _ in range(5):
    doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("U E G U D E N")
_set_font(r, 15, color=SOFT, latin=LATIN, east=CN)
p.paragraph_format.space_after = Pt(10)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("维古登语教程")
_set_font(r, 36, bold=True, color=INK, east=CN_H)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("自学课本 · 重编版")
_set_font(r, 15, color=MID, east=CN_H)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
r = p.add_run("语音 · 词法 · 动词 · 派生 · 句法 · 语用 · 诗歌体")
_set_font(r, 11, color=GRAY)
# 装饰线
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
_p_border(p, sides=("bottom",), color="0B2A66", size=16, space=1)
p.paragraph_format.space_before = Pt(22)
p.paragraph_format.space_after = Pt(22)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("以《词典第七版》为词汇标准 ｜ 词库 4344 条 ｜ DICT_REV = 7")
_set_font(r, 10.5, color=GRAY)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("2026 年 12 月")
_set_font(r, 10.5, color=GRAY)
doc.add_page_break()

# ================= 目录 =================
p = doc.add_paragraph()
r = p.add_run("目 录")
_set_font(r, 17, bold=True, color=INK, east=CN_H)
_p_border(p, sides=("bottom",), color="0B2A66", size=12, space=6)

TOC = [
    ("前言", "使用说明与符号约定"),
    ("第一章", "语音与拼写"),
    ("第二章", "名词、代词与数词"),
    ("第三章", "动词系统"),
    ("第四章", "形容词、副词与派生"),
    ("第五章", "句法"),
    ("第六章", "语用与敬体"),
    ("第七章", "诗歌体（古 Ueguden）"),
    ("第八章", "课文选读（人与自然·自我·社会）"),
    ("附录 A", "语法词缀速查"),
    ("附录 B", "数词速查"),
    ("附录 C", "分课词汇表（按课时顺序）"),
    ("附录 D", "完整例句集"),
    ("附录 E", "综合对话"),
]
for num, title in TOC:
    p = _par(spacing=1.5, before=2, after=2)
    r = p.add_run(num + "　")
    _set_font(r, 11, bold=True, color=MID)
    r = p.add_run(title)
    _set_font(r, 11, color=DARK)
doc.add_page_break()

# ================= 前言 =================
H1("前言")
P("**维古登语**（Ueguden）是一门为艺术创作而设计的人造语言（constructed language）。它属于**黏着语**：语法意义通过**后缀层层叠加**来表达，核心语序为 **SOV**（主语—宾语—谓语）。")
P("本教程按“**语音 → 名词与代词 → 动词 → 形容词与派生 → 句法 → 语用 → 诗歌体**”的顺序编排，由浅入深；每章含要点讲解、表格、课文对话与**练习（附答案）**，适合自学。")
NOTE("音标用斜杠 / / 括起；尖音符（á é í ó ú ǽ）标记长元音；“词根-词缀”中的连字符表示构词边界；中文释义用引号“…”标示。", "符号约定")
NOTE("① 语序 SOV，主语＋宾语＋谓语；② 名词加格后缀、动词按“词根+体态+时态+语态+极性+人称+语气+情态”叠加；③ 否定用 -nai，疑问用 -ia，祈使用 -ta。", "快速上手三句话")

# ================= 第一章 =================
H1("第一章　语音与拼写")
H2("1.1 字母表")
P("基本字母 26 个，另有 7 个扩展字母（ã æ å ø ŭ + ç ĉ）。")
TBL(["字母", "音值", "说明"],
    [["A a", "/a/", "开前不圆唇元音"],
     ["B b", "/b/", "浊双唇塞音"],
     ["C c", "/k/（不送气）", "ç 发 /s/；c 发不送气 /k/，与 k /kʰ/ 成对立，可出现在任何位置"],
     ["D d", "/d/", "浊齿龈塞音"],
     ["E e", "/ə/", "中央元音（非重读常弱化）"],
     ["F f", "/f/", "清唇齿擦音"],
     ["G g", "/g/", "浊软腭塞音，所有位置统一读 /g/"],
     ["H h", "/h/", "清声门擦音"],
     ["I i", "/i/", "闭前不圆唇元音"],
     ["J j", "/d͡ʒ/", "浊颚龈塞擦音"],
     ["K k", "/kʰ/", "送气清软腭塞音"],
     ["L l", "/l/ 或 /l̩/", "辅音；无其他元音字母时作音节核"],
     ["M m", "/m/", "双唇鼻音"],
     ["N n", "/n/", "齿龈鼻音"],
     ["O o", "/o/", "半闭后圆唇元音"],
     ["P p", "/p/", "清双唇塞音"],
     ["Q q", "/ku/", "固定组合"],
     ["R r", "/ʁ/ /ɹ/ /r/", "三重变体，见 1.4"],
     ["S s", "/s/", "清齿龈擦音"],
     ["T t", "/tʰ/", "送气清齿龈塞音"],
     ["U u", "/u/", "闭后圆唇元音"],
     ["V v", "/v/", "浊唇齿擦音"],
     ["W w", "/w/", "浊圆唇软腭近音"],
     ["X x", "/ks/", "固定组合"],
     ["Y y", "/j/", "硬腭近音"],
     ["Z z", "/z/", "浊齿龈擦音"]],
    widths=[3.0, 3.2, 9.8])
TBL(["扩展字母", "音值", "说明"],
    [["Ã ã", "/ɐ̃/", "鼻化央元音（罕见但允许）"],
     ["Æ æ", "/æ/", "开前不圆唇元音"],
     ["Å å", "/ɔː/", "长开后圆唇元音"],
     ["Ø ø", "/ø/", "半闭前圆唇元音"],
     ["Ŭ ŭ", "/ʌ/", "半开后不圆唇元音"]],
    widths=[3.0, 3.2, 9.8])

H2("1.2 元音系统")
P("基本单元音：/a/ a、/æ/ æ、/e/ e（非重读弱化为 /ə/）、/i/ i、/o/ o、/u/ u、/ø/ ø、/ʌ/ ŭ。")
P("**尖音符＝长元音**：á /aː/、é /eː/、í /iː/、ó /oː/、ú /uː/、ǽ /æː/。例：**éno**（一）/ˈeː.no/、**áta**（八）/ˈaː.tʰa/、**tía**（十）/ˈtʰiː.a/、**óda**（颂歌）/ˈoː.da/、**úla**（除了）/ˈuː.la/、**fyǽli**（花瓣）/ˈfjæː.li/。")
P("鼻化元音 **ã** /ɐ̃/（如 **fãk** 词）；**å** /ɔː/（如 **åmí** 爱）。")
TBL(["组合", "音值", "说明"],
    [["oe", "/oə/", "无分音符号"],
     ["oë", "/o.ə/", "分音符号＝音节断开"],
     ["er", "/ɜ/", "常规组合"],
     ["ér", "/ɜː/", "带长音符号"],
     ["sh", "/ʃ/", "清颚龈擦音"],
     ["shch", "/ʃːʲ/", "长颚化擦音（快速时简化为 /ʃː/）"]],
    widths=[3.5, 3.5, 9.0])

H2("1.3 辅音系统")
TBL(["类型", "音位", "拼写", "例词"],
    [["塞音", "/p/ /b/", "p / b", "panón 写 / banie 楼房"],
     ["塞音", "/tʰ/ /d/", "t / d", "tokin 人 / daph 读"],
     ["塞音", "/kʰ/ /g/", "k / g", "kiem 教室 / ganta 拿"],
     ["塞音", "/k/", "c", "cadir 帐篷、scen 景"],
     ["塞擦音", "/d͡ʒ/", "j、dr", "join 结合"],
     ["擦音", "/f/", "f、ph", "føhn 疯子"],
     ["擦音", "/v/", "v", "vøns 沸腾"],
     ["擦音", "/s/ /z/", "s、ç / z", "sov 房子 / zeni 枕头"],
     ["擦音", "/ʃ/", "sh", "shchŭ 行动"],
     ["擦音", "/h/", "h", "hødi 独立"],
     ["鼻音", "/m/ /n/", "m / n / mn", "mason 电脑 / noheøn 地板 / mlnk 书"],
     ["流音", "/l/", "l", "lànga 光"],
     ["颤音/近音", "/ʁ/ /ɹ/ /r/", "r", "rogam 床"],
     ["半元音", "/w/ /j/", "w / y", "vay 它 / ya 我"]],
    widths=[2.6, 3.2, 3.2, 7.0])

H2("1.4 条件变体与特殊拼写")
TBL(["字母", "位置", "读音", "例词"],
    [["ç", "任何位置", "/s/", "çorton 制作"],
     ["c", "任何位置", "/k/", "scen 景"],
     ["g", "任何位置", "/g/", "-ga 也"],
     
     ["r", "音节首", "/ʁ/", "réna 真实的"],
     ["r", "元音后", "/ɹ/", "andar 去"],
     ["r", "辅音后", "/r/", "prant 棉花"],
     ["l", "词中有其他元音", "/l/", "lànga 光"],
     ["l", "词中无其他元音字母", "/l̩/", "zlmp 耳机"]],
    widths=[2.4, 4.2, 3.0, 6.4])

H2("1.5 音节结构")
P("基本模板 **(C₁)(C₂)V(C₃)(C₄)**：词首最多两个辅音，词尾最多两个辅音；元音为音节核心，若词中无元音字母，则 **l** 或 **r** 可充任元音。")
P("音节划分遵循“最大首音原则”与响度层级：元音 ＞ 滑音 ＞ 流音 ＞ 鼻音 ＞ 擦音 ＞ 塞音。词素边界优先于一般规则：tokin-gàlo → to.kin.ˈgà.lo。")
TBL(["音节类型", "频率", "示例"],
    [["CV", "45%", "to、ma、so"], ["CVC", "30%", "tok、man、sol"],
     ["V", "8%", "a、e、o"], ["VC", "7%", "an、et、ot"],
     ["CCV", "5%", "pra、tri、kla"], ["CVCC", "3%", "kant、mars、lomp"],
     ["CCVC", "2%", "kran、blok、swet"], ["VCC", "<1%", "ast、orn、ilk"]],
    widths=[4.0, 3.5, 8.5])

H2("1.6 重音与语调")
P("采用**音高重音**：重读音节音高提高约 50Hz，时长延长 10–20%；重读元音保持完整、不弱化。")
P("默认规则：重音落在倒数第二音节（**ˈto.kin**）；双音节词在第一个音节（**ˈtoki**）；**长元音不额外吸引重音**；复合词保留第一成分主重音、第二成分次重音（**ˈkænˌsov**）。")
TBL(["语调类型", "模式"],
    [["陈述句", "整体音高渐降，末尾轻微下降"],
     ["一般疑问句", "句末音高显著上升"],
     ["特殊疑问句", "疑问词重读，句末音高中性"],
     ["祈使句", "音高较高而平，句末轻微下降"],
     ["感叹句", "音高大范围波动，强调音节极高"]],
    widths=[4.0, 12.0])

H2("1.7 音变规则")
TBL(["变化", "条件", "结果", "优先级"],
    [["元音弱化", "非重读 /a/、/e/、/o/", "/ə/", "中"],
     ["辅音清化", "词尾浊塞音", "清化", "高"],
     ["同化", "鼻音＋软腭音", "/ŋ/", "高"],
     ["插入元音", "三辅音相连", "/ə/", "中"],
     ["脱落", "/t/＋/g/", "/ɡ/", "高"],
     ["连读滑音", "元音＋元音", "插入 /j/ 或 /w/", "中"]],
    widths=[3.0, 5.0, 4.5, 3.5])
P("词缀连接同样适用以上规则：lànga-an → /læŋ.ga.jan/（插入 j）；toki-i → /to.kiː/（同元音合并为长元音）。")

H2("课文　拼读练习")
P("下面短文仅用于**拼读练习**（语法将在后续章节学习）。注意 é 读长音 /eː/、ç 读 /s/、n＋g 同化为 /ŋ/、r 在元音后读 /ɹ/。")
EX("Lànga noktæt, çola dienæt.", "光在夜里，太阳在白天。")
EX("Mlnk tokinæt est, flama makontæt est.", "书在人那里，火在山里。")
EX("Nokt, nokt, shiléntat nokt.", "夜，夜，安静的夜。")
EX("Çola, çola, glæna çéla.", "太阳，太阳，清澈的天空。")
EX("Éno, tvá, tré — séva, áta, nía.", "一、二、三——七、八、九。")

H2("第一章练习")
Q(["说明字母 c、g、r、l 的条件变体。",
   "尖音符表示什么？举两个例词。",
   "划分音节并标重音：tokin、mason、lànga。"])
ANS("ç 发 /s/、c 发不送气的 /k/（与 k /kʰ/ 成送气对立，可出现在任何位置）；g 在任何位置都读 /g/（/d͡ʒ/ 写作 j）；r 音节首发 /ʁ/、元音后发 /ɹ/、辅音后发 /r/；l 词中有其他元音时发 /l/，无其他元音字母时发成音节 /l̩/。")
ANS("表示长元音：éno（一）/ˈeː.no/、áta（八）/ˈaː.tʰa/。")
ANS("ˈto.kin、ˈma.son、ˈlæŋ.ga（lànga 倒数第二音节 ga 为轻音节，重音前移至 læŋ）。")
SUMMARY(["26 基本字母 + 7 扩展字母（ã æ å ø ŭ ç ĉ）。",
         "c /k/ 与 k /kʰ/ 送气对立；g、r、l 各有条件变体。",
         "尖音符＝长元音；重音默认在倒数第二音节。"])

# ================= 第二章 =================
H1("第二章　名词、代词与数词")
H2("2.1 名词的特点")
P("名词有**数与格**的变化，**没有性的变化**（代词才有性区分）。格由后缀直接黏着于词干表示。")
H2("2.2 名词的格（单数）")
TBL(["格", "后缀", "发音", "用法", "示例（tokin 人）"],
    [["主格", "-ma", "/ma/", "作主语", "tokinma"],
     ["宾格", "-gàlo", "/ga.lo/", "作直接宾语", "tokingàlo"],
     ["与格", "-on", "/on/", "间接宾语／方向", "tokinon"],
     ["工具格", "-øt", "/øt/", "工具、方式、手段", "tokinøt"],
     ["方位格", "-æt", "/æt/", "静态位置", "tokinæt"],
     ["属格", "-ló", "/loː/", "所属（前置）", "tokinló"]],
    widths=[2.6, 2.8, 3.0, 4.6, 3.0])
P("属格位于核心名词之前：**tokinló sov**（人的房子）。")
H2("2.3 复数")
P("复数由**复数标记 -té**（黏着于词干）加**复数格后缀**体现：tokinté（人们）→ tokintémé（主格）、tokintégòle（宾格）……")
TBL(["复数格", "后缀", "发音", "示例"],
    [["主格", "-mé", "/meː/", "tokintémé"], ["宾格", "-gòle", "/go.le/", "tokintégòle"],
     ["与格", "-un", "/un/", "tokintéun"], ["工具格", "-ŭt", "/ʌt/", "tokintéŭt"],
     ["方位格", "-åt", "/ɔːt/", "tokintéåt"], ["属格", "-nó", "/noː/", "tokinténó"]],
    widths=[3.2, 2.8, 3.0, 7.0])
H2("2.4 人称代词")
TBL(["人称", "单数", "复数", "宾格", "属格"],
    [["第一人称", "ya 我", "yaph 我们", "yagàlo", "yaló"],
     ["第二人称", "lot 你", "loph 你们", "lotgàlo", "lotló"],
     ["第三人称（阳）", "mon 他", "monph 他们", "mongàlo", "monló"],
     ["第三人称（阴）", "el 她", "monph 她们", "elgàlo", "eló"],
     ["第三人称（中）", "vay 它", "monph 它们", "vaygàlo", "vayló"]],
    widths=[3.4, 3.0, 3.2, 3.2, 3.2])
NOTE("人称代词属格：单数加 -ló、复数加 -nó（yaló 我的、yaphnó 我们的）；宾格加 -gàlo（单）/-gòle（复）。")
H2("2.5 指示、疑问与不定代词")
TBL(["类别", "词", "用法"],
    [["近指", "toki", "这／这里／这个"],
     ["远指", "toka、ta", "那／那里／那个"],
     ["疑问", "tokinia 谁、vøia 什么、møia 多少、særia 为什么、sæia 哪里、tokalia 如何", "特殊疑问词"],
     ["不定", "ífa 某、næra 没有人、omni 所有的", "不定／否定／全称"]],
    widths=[2.6, 8.6, 4.8])
P("指示代词作定语**不变格**（toki tokin 这个人）；作独立代词时按名词格规则变化（**tokigàlo** 这个，宾格）。")
H2("2.6 数词")
TBL(["数字", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
    [["词", "éno", "tvá", "tré", "fira", "fém", "séx", "séva", "áta", "nía", "tía"]],
    widths=[3.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3])
P("大数位词缀：十 -ti、百 -rad、千 -sén、万 -tús、亿 -ión。组合从高位到低位依次排列：**tvásén firati áta**（2048）。")
P("**序数词**：基数词加主格形容词后缀 -t（éno → **énot** 第一）；变格时叠加格后缀：**énom**（宾格）、**énoĉ**（与格）、**énof**（属格）。例：**énom tokingàlo**（第一个人，宾格）。")
NOTE("zána（零）既可作数词也可作名词；数词作定语不参与格变（tré tokin 三个人）。")

H2("课文　对话　教室里的问候")
DIALOG("A", "**Salút! Tokinia lot?**（你好！你是谁？）")
DIALOG("B", "**Salút! Ya profesor. Lot tokinia?**（你好！我是老师。你是谁？）")
DIALOG("A", "**Ya tokin. Toki kiemæt tré tokin est.**（我是人。这个教室里有三个人。）")
DIALOG("B", "**Wa. Yaph mlnkgàlo daphge. Yaló mlnk belat est.**（是的。我们在读书。我的书是美丽的。）")
DIALOG("A", "**Éno, tvá, tré mlnk tabloæt est.**（一、二、三本书在桌上。）")
DIALOG("B", "**Græses! Yaph tré mlnkgòle daphoma.**（谢谢！我们读三本书。）")

H2("第二章练习")
Q(["写出 tokin（人）的六个单数格形式。",
   "翻译：“我看见这个人。”",
   "翻译：“我们的书”（mlnk 书）。",
   "写出 356。",
   "翻译：“第三个人”（宾格）。"])
ANS("tokinma、tokingàlo、tokinon、tokinøt、tokinæt、tokinló。")
ANS("Ya toki tokingàlo vidge.（toki 不变格，tokin 加宾格 -gàlo）")
ANS("yaphnó mlnk（yaph 复数 + 属格 -nó）。")
ANS("trérad fémti séx。")
ANS("trém tokingàlo（序数词按形容词变格：tré + 宾格 -m → trém）。")
SUMMARY(["名词六格：-ma / -gàlo / -on / -øt / -æt / -ló；复数标记 -té。",
         "人称代词主格用原形，宾格/属格加后缀。",
         "序数词＝基数词＋ -t，按形容词变格。"])

# ================= 第三章 =================
H1("第三章　动词系统")
H2("3.1 动词词缀公式")
P("动词形式由 **词根＋体态＋时态＋语态＋极性＋人称＋语气＋情态** 依次叠加。这是“构形顺序”；阅读时按相反方向解码（人称→时态→极性→情态→语态→体态→词根→语气）。")
TBL(["位置", "范畴", "常用词缀"],
    [["1", "体态", "-mis / -tut / -pha / -shŭ"],
     ["2", "时态", "-çe / -ge / -te"],
     ["3", "语态", "-ona（零）/ -rw / -de / -mŭ"],
     ["4", "极性", "（零）/ -dai / -nai"],
     ["5", "人称", "-om / -der / -gel …（常体）；-os / -dem / -tís …（敬体）"],
     ["6", "语气", "（零）/ -ia / -ta / -se / -re"],
     ["7", "情态", "-lai / -vai / -sai"]],
    widths=[1.6, 2.8, 11.6])
EX("**daph**（读）+ **-tut**（终止体）+ **-çe**（过去时）+ **-rw**（被动）+ **-nai**（否定）+ **-om**（1sg）+ **-ia**（疑问）+ **-vai**（应该）→ **daphtutçerwnaiomnyavai?**", "我难道不应该被读完吗？")

H2("3.2 体态（简单体）")
P("简单体直接加在词根后，无需助词。")
TBL(["体态", "词缀", "含义"],
    [["起始体", "-mis", "动作刚开始的一瞬间（开始……）"],
     ["终止体", "-tut", "动作彻底结束（……完）"],
     ["持续体", "-pha", "动作不断延续（一直……着）"],
     ["反复体", "-shŭ", "多次重复／再次发生（反复……）"]],
    widths=[3.4, 2.6, 10.0])

H2("3.3 体态（复合体）")
P("复合体 ＝ 助词 **dæs**（影响／客观）或 **dæ**（情感／主观）＋ 动词词干（带简单体词缀）。助词为独立功能词，**紧贴谓语动词之前，中间不得插入任何成分**。")
TBL(["助词", "词缀", "复合体", "含义"],
    [["dæs", "-tut", "完成体", "动作作为完整整体，强调是否结束"],
     ["dæs", "-shŭ", "惯常体", "习惯性、规律性发生"],
     ["dæs", "-pha", "进行体", "动作内部过程正持续展开"],
     ["dæs", "-mis", "即将体", "动作还没发生，马上开始"],
     ["dæ", "-tut", "经历体", "曾有过某种经验（……过）"],
     ["dæ", "-shŭ", "存续体", "结束后结果／状态仍保留"],
     ["dæ", "-pha", "瞬时体", "极短瞬间完成"],
     ["dæ", "-mis", "尝试体", "试着去做，强调意图"]],
    widths=[2.2, 2.2, 3.4, 8.2])
EX("**Ya poemagàlo dæs daphtutçeom.**", "我读完了那首诗。")
EX("**Ya poemagàlo dæs daphtutçenaiom.**", "我没有读完那首诗。")

H2("3.4 时态")
TBL(["时态", "词缀", "用法"],
    [["过去时", "-çe", "过去发生的动作或状态（了／过／曾经）"],
     ["现在时", "-ge", "现在或一般状态（零形式常替代，加缀表强调）"],
     ["将来时", "-te", "将来发生的动作或状态（将／要）"]],
    widths=[3.4, 2.6, 10.0])

H2("3.5 语态")
TBL(["语态", "词缀", "用法"],
    [["主动语态", "-ona 或零形式", "施事者执行动作"],
     ["被动语态", "-rw", "受事作主语（被／受／由）"],
     ["中动语态", "-de", "自然发生、不强调外力；易于／难以"],
     ["反身语态", "-mŭ", "施动者对自己施行；或表互相"]],
    widths=[3.6, 3.6, 8.8])

H2("3.6 极性")
TBL(["极性", "词缀", "用法"],
    [["肯定", "（零形式）", "日常陈述，不加标记"],
     ["强调", "-dai", "确实、的确（仅强调时使用；位于体态后、时态前）"],
     ["否定", "-nai", "不／没／未（附着于动词，不可独立使用）"]],
    widths=[3.4, 3.4, 9.2])

H2("3.7 人称（常体与敬体）")
TBL(["人称", "常体", "敬体"],
    [["第一人称单数", "-om", "-os"], ["第一人称复数", "-oma", "-omo"],
     ["第二人称单数", "-der", "-dem（您）"], ["第二人称复数", "-das", "-dap"],
     ["第三人称单数", "-gel", "-tís"], ["第三人称复数", "-gal", "-tæph"]],
    widths=[4.5, 4.0, 7.5])
NOTE("敬体用于对长辈、上级或正式场合。例：Lot mlnkgàlo daphgedemia?（您读书吗？）")

H2("3.8 语气")
TBL(["语气", "词缀", "用法"],
    [["陈述语气", "（零形式）", "陈述事实（默认）"],
     ["疑问语气", "-ia", "构成一般疑问句（吗／呢）"],
     ["祈使语气", "-ta", "命令、请求（吧／请）"],
     ["条件语气", "-se", "如果……就"],
     ["虚拟语气", "-re", "要是……就好了（反事实）"]],
    widths=[3.4, 3.0, 9.6])

H2("3.9 情态")
TBL(["情态", "词缀", "含义"],
    [["能够", "-lai", "能、能够"], ["应该", "-vai", "应该、应"], ["想要", "-sai", "想、想要"]],
    widths=[3.4, 2.6, 10.0])
P("情态词缀位于词缀链最后（可选）。例：**daphgeomvai**（我应该读：daph＋ge＋om＋vai）。")

H2("课文　对话　读书")
DIALOG("A", "**Lot toki mlnk dæ daphtutçeder?**（你读过这本书吗？——经历体）")
DIALOG("B", "**Wa, ya dæ daphtutçeom.**（是的，我读过。）")
DIALOG("A", "**Daia lot dæ daphtutçeder?**（你什么时候读的？）")
DIALOG("B", "**Yester. Nun ya toki mlnk dæs daphphageom.**（昨天。现在我正在读这本书。——进行体）")
DIALOG("A", "**Daia lot daphtute, ya toki mlnk loton donar.**（你读完之后，我把这本书给你。——将来时）")
DIALOG("B", "**Græses! Ya esperom.**（谢谢！我期待。）")

H2("第三章练习")
Q(["把 daph（读）变成“过去时、第一人称单数”。",
   "用完成体翻译：“我读完了那首诗。”",
   "翻译：“我没有读完那首诗。”",
   "“您读书吗？”（敬体）",
   "把“应该”加进“我读”（现在时）。"])
ANS("daphçeom（daph＋çe＋om）。")
ANS("Ya poemagàlo dæs daphtutçeom.")
ANS("Ya poemagàlo dæs daphtutçenaiom.")
ANS("Lot mlnkgàlo daphgedemia?（daph＋ge＋dem＋nya）")
ANS("daphgeomvai（词根＋时态＋人称＋情态）。")
SUMMARY(["动词＝词根＋体态＋时态＋语态＋极性＋人称＋语气＋情态。",
         "简单体 4 种；复合体 8 种（dæs 客观 / dæ 主观）。",
         "否定 -nai、疑问 -ia、祈使 -ta、情态 -lai/-vai/-sai。"])

# ================= 第四章 =================
H1("第四章　形容词、副词与派生")
H2("4.1 形容词变格")
P("形容词必须与所修饰名词在**格与数上完全一致**：主格 -t、宾格 -m、与格 -ĉ、属格 -f、工具格 -c、方位格 -s。")
TBL(["格", "后缀", "例（bela 美丽的）"],
    [["主格", "-t", "belat"], ["宾格", "-m", "belam"], ["与格", "-ĉ", "belaĉ"],
     ["属格", "-f", "belaf"], ["工具格", "-c", "belac"], ["方位格", "-s", "belas"]],
    widths=[3.5, 3.0, 9.5])
P("例：**tokinma belat**（美丽的人，主格）；**tokingàlo belam**（美丽的人，宾格）。")
NOTE("形容词可省略所修饰名词而独立作名词，保留其变格形式（如 shiléntat 这个安静，见《在信里写给你》）。")

H2("4.2 副词")
P("副词一般由形容词加 **-li**（方式）或 **-ment**（正式）构成，本身不变化：**shiléntli**（安静地）、**korektament**（正确地）。常见独立副词：**tre**（很）、**sempre**（总是）、**nun**（现在）、**fine**（终于）。")

H2("4.3 派生构词")
P("**名词化**：")
TBL(["来源", "词缀", "作用", "示例"],
    [["动词→名词", "-an", "动作的结果", "lim（吃）→ liman（食物）"],
     ["动词→施动者", "-er", "执行动作的人", "kantar（唱歌）→ kantarer（歌手）"],
     ["动词→施动者", "-anto", "持续／习惯性施动者", "am（爱）→ amanto（爱人）"],
     ["形容词→抽象名词", "-es", "抽象性质", "bonitá（好的）→ bonitáes（善良）"],
     ["动词→抽象名词", "-ion", "抽象结果或过程", "inform（告知）→ informion（信息）"]],
    widths=[4.0, 2.6, 4.2, 5.2])
P("**形容词化**：")
TBL(["来源", "词缀", "作用", "示例"],
    [["名词→形容词", "-i", "具有……性质", "flama（火）→ flamai（火热的）"],
     ["外来词→形容词", "-la", "外来词干", "tinyénla（理所当然的）"],
     ["动词→形容词", "-bela", "可以被……的", "lim（吃）→ limabela（可食用的）"],
     ["动词→状态形容词", "-itá", "动作完成后的结果", "openar（打开）→ openaritá（被打开的）"]],
    widths=[4.0, 2.6, 4.2, 5.2])
P("**副词化**：-li（shiléntli 安静地）、-ment（korektament 正确地）。")
P("**动词化**：-if 用……操作（masonif 用电脑操作）、-en 变成……（granden 变大）、-ize 使……化（novize 使更新）、-ji 使动（fortiji 使坚强）、-ij 变成（oldij 变老）。")

H2("4.4 前缀与中缀")
TBL(["前缀", "含义", "示例"],
    [["va-", "否定、相反", "bona（好）→ vabona（坏）"],
     ["iter-", "再次、回", "daph（读）→ iterdaph（重读）"],
     ["inter-", "相互", "shchŭ（行动）→ intershchŭ（互动）"],
     ["over-", "过度", "lim（吃）→ overlim（吃得过多）"],
     ["sen-", "无、否定", "senhalte（不停歇地）"],
     ["ho-", "此（强调）", "nokt（夜）→ honokt（此夜）"],
     ["næ-", "不、非", "næfinitá（未完成的）"],
     ["retro-", "向后、回", "retroventet（将回的）"]],
    widths=[3.0, 3.0, 10.0])
P("后缀 **-tet**（将来分词）：retroventet（将回的）。")
NOTE("前缀否定（mal-/sen-/ne-）仅用于派生构词；句法否定一律用动词词缀 -nai。")

H2("4.5 复合词")
P("复合词由两个或以上词根直接拼合，语序为**修饰语＋核心词**：")
TBL(["类型", "示例", "含义"],
    [["名词＋名词", "kænsov（kæn 家＋sov 房子）", "家庭住宅"],
     ["动词＋名词", "limtablo（lim 吃＋tablo 桌子）", "餐桌"],
     ["形容词＋名词", "grandanimó（granda 大＋animó 灵魂）", "宽宏大量"]],
    widths=[3.6, 7.6, 4.8])

H2("课文　我们的房子")
EX("**Yaphnó sov makontæt est.**", "我们的房子在山里。")
EX("**Toki sov belat æ grandat est.**", "这房子是美丽的和大大的。")
EX("**Belas sovæt yaph æ kamaradi kune parlaroma.**", "在这座美丽的房子里，我和朋友一起说话。")
EX("**Yaló mlnk, limabelam édàgàlo æ sènam vingàlo tabloæt vidoma.**", "我们看见我的书、可食用的食物和甜的酒在桌上。")
EX("**Toki kænsov yaphnó kæn est.**", "这座家庭住宅是我们的家。")
EX("**Yaph kune félat estoma.**", "我们在一起很开心。")

H2("第四章练习")
Q(["写出“美丽的”（bela）的宾格单数。",
   "用 -i 把 flama（火）变成形容词。",
   "用前缀 re- 构成“重读”。",
   "形容词独立作名词：“这个安静”怎么说？（shilénta 安静的）"])
ANS("belam。")
ANS("flamai（火热的）。")
ANS("iterdaph。")
ANS("shiléntat（主格形，保留变格形式）。")
SUMMARY(["形容词随名词变格：-t/-m/-ĉ/-f/-c/-s。",
         "副词化 -li/-ment；动词化 -if/-en/-ize/-ji/-ij。",
         "复合词语序＝修饰语＋核心词。"])

# ================= 第五章 =================
H1("第五章　句法")
H2("5.1 基本语序与省略")
P("核心语序 **SOV**：**Tokinma poemagàlo daphge.**（人读诗。）")
P("**省略主语**：上下文明确时主语可省略（第一人称单数尤常见），但**人称词缀必须保留**：**Lotgàlo vidgeom.**（我看见你）。主谓均明确时，可仅保留动词：——Lot poemagàlo daphgeia?（你读诗吗？）——Daphgeom.（读。）")
H2("5.2 名词短语")
P("修饰语顺序：**指示词＋数词＋属格＋形容词＋核心名词＋关系从句**。")
EX("toki tré tokinló bela sov ve makontæt est", "这三个人的美丽房子，它在那座山里的。")
H2("5.3 肯定与否定")
P("肯定：极性零形式；强调用 **-dai**（确实、的确）：Ya poemagàlo daphdaige.（我的确读诗。）")
P("否定：动词加 **-nai**（时态之后、人称之前）：**Ya poemagàlo daphgenaiom.**（我不读诗。）存在否定：**Mlnk estnai.**（没有书。）")
NOTE("ne-/sen-/mal- 仅用于派生构词，不可用于句法否定。")
H2("5.4 疑问句")
P("是非问：动词加 **-ia**（置于情态之前）：**Ya poemagàlo daphgeia?**（我读诗吗？）。口语可仅靠句末升调（书面不推荐）。")
P("特殊问：疑问词置于句首，动词**不加** -ia：**Tokinia poemagàlo daphge?**（谁读诗？）、**Møia mlnk lot daphçe?**（你读了多少本书？）。")
H2("5.5 祈使句与感叹句")
P("祈使：动词加 **-ta**，主语（第二人称）通常省略：**Poemagàlo daphta.**（读诗吧！）。否定祈使：**Poemagàlo daphnata.**（不要读诗！）")
P("感叹：句首叹词＋正常语序＋感叹号：**Ah, toki poema bela!**（啊，这首诗真美！）")
H2("5.6 并列、转折与选择")
P("并列用 **æ**（和）：**Ya lot æ el vidge.**（我看见你和她。）")
P("转折用 **abo**：**Ya poemagàlo daphsaiom, abo mlnk estnai.**（我想读诗，但是书不在。）选择用 **gála**（或者）。")
H2("5.7 关系从句与名词性从句")
P("关系从句由 **ve** 引导，**后置**于被修饰名词，从句内保持 SOV：**Tokin ve ya vidge, dormirge.**（我看见的那个人在睡觉。）")
P("名词性从句同样由 ve 引导：宾语从句后置于主句谓语之后——Ya sci ve lot venge.（我知道你来了。）；主语从句置于句首——Ke lot venge bonitá est.（你来是件好事）。")
NOTE("ve 本身不充当从句成分；先行词在从句中的角色通过语序与格后缀体现。")
H2("5.8 状语从句")
TBL(["从句", "引导", "示例"],
    [["时间", "daia（当……时候）", "Daia ya venge, lot vidgeom."],
     ["原因", "sær（因为）", "Sær nokt est, yaph dormir."],
     ["条件", "-se（动词加条件语气）", "Lot limse, ya vidge."],
     ["让步", "abo（尽管）", "Abo ya vol, ya povnai."],
     ["目的", "enta（以便）", "Ya toki mlnk daphge, enta ya lernar."]],
    widths=[2.4, 5.4, 8.2])
H2("5.9 语序变体（强调）")
P("强调宾语时用 **OSV**，宾语必须保留宾格后缀：**Lotgàlo ya vidge.**（你，我看见。）")

H2("课文　对话　借书")
DIALOG("A", "**Ya sci ve lot toki mlnk daphçeder.**（我知道你读过这本书。——名词性从句）")
DIALOG("B", "**Wa. Toki mlnk belat est, sær ya toki mlnk dæs daphphageom.**（是的。这本书很美，因为我在读它。——原因从句）")
DIALOG("A", "**Ke lot volse, ya toki mlnk loton donar.**（如果你想要的话，我把这本书给你。——条件从句）")
DIALOG("B", "**Græses! Daia ya daphtute, ya lotgàlo revidom.**（谢谢！我读完时，会再见到你。——时间从句）")
DIALOG("A", "**Tial ya esperom.**（所以我期待。）")

H2("第五章练习")
Q(["翻译：“我知道你来了。”（知道 sci、来 venir）",
   "改否定：“我不读诗。”",
   "翻译：“如果你来，我就高兴。”（高兴 féla）",
   "用 OSV 强调宾语：“你，我看见。”"])
ANS("Ya sci ve lot venge.（宾语从句后置于主句谓语之后）")
ANS("Ya poemagàlo daphgenaiom.")
ANS("Lot venirse, ya félat estom.")
ANS("Lotgàlo ya vidge.")
SUMMARY(["核心语序 SOV；疑问 -ia、否定 -nai、祈使 -ta。",
         "从句统一由 ve / daia / sær / abo / enta 引导并后置。",
         "强调宾语用 OSV，宾格后缀必须保留。"])

# ================= 第六章 =================
H1("第六章　语用与敬体")
H2("6.1 常体与敬体")
P("维古登语有两套人称词缀：**常体**用于日常口语，**敬体**用于正式场合（对长辈、上级等）。敬体第二人称单数 -dem 即“您”。")
TBL(["人称", "常体", "敬体"],
    [["1sg / 1pl", "-om / -oma", "-os / -omo"],
     ["2sg / 2pl", "-der / -das", "-dem / -dap"],
     ["3sg / 3pl", "-gel / -gal", "-tís / -tæph"]],
    widths=[3.6, 5.4, 7.0])
EX("**Lot mlnkgàlo daphgedemia?**", "您读书吗？（敬体）")
EX("**Lot mlnkgàlo daphgederia?**", "你读书吗？（常体）")
H2("6.2 功能助词")
TBL(["助词", "功能"],
    [["dæ / dæs", "情感／影响动作助词（构成复合体态）"],
     ["ve", "引导关系从句与名词性从句"],
     ["kra", "判断助词（是）"],
     ["da", "时间词根（久，用于复合词，如 togioda）"],
     ["-ga", "也（接续）"]],
    widths=[4.0, 12.0])
H2("6.3 叹词与礼貌用语")
P("叹词：a（啊）、ah（啊）、Hey（嘿）、Wa（是的）。礼貌语：**salút**（你好）、**græses**（谢谢）、**benidik**（祝福）。")

H2("课文　对话　学生与老师（敬体）")
DIALOG("学生", "**Profesor, lot toki mlnk daphdem?**（老师，您读这本书吗？）")
DIALOG("老师", "**Wa, ya toki mlnk daphge. Lot, vøia lot nun daphge?**（是的，我读这本书。你，你现在读什么？）")
DIALOG("学生", "**Ya toki mlnk dæs daphphageom, abo ífa fãk ya komprenaiom.**（我正在读这本书，但有些词我不懂。）")
DIALOG("老师", "**Ke lot volse, ya toki fãkàlo loton informom.**（如果你愿意，我把这些词告诉你。）")
DIALOG("学生", "**Græses, profesor! Ya toki mlnk dæs daphtutçeos.**（谢谢老师！我读完了这本书。）")

H2("第六章练习")
Q(["“您”的敬体人称词缀是什么？",
   "列举两个复合体态助词及其分工。"])
ANS("第二人称单数敬体 -dem（如 daphdem）。")
ANS("dæs（影响／客观：完成、惯常、进行、即将）；dæ（情感／主观：经历、存续、瞬时、尝试）。")
SUMMARY(["常体 / 敬体两套人称词缀；敬体 2sg = -dem。",
         "dæ/dæs 构成复合体态；-ga 表追加。"])

# ================= 第七章 =================
H1("第七章　诗歌体（古 Ueguden）")
H2("7.1 适用范围")
P("诗歌体是维古登语的**历史方言变体**，仅用于诗歌、史诗等文体；日常口语与散文一律使用常规体。若混用体裁，以常规体音系为准。")
H2("7.2 音系调整")
P("① 字母 r 统一读大舌颤音 /r/；② **取消全部送气**（清浊对立仍保留，如 t/d、k/g 以清浊区分）；③ 废除音高重音，改用**节律重音**——以句中主要动词词根音节为整句唯一重音；④ 词首 dæ-/dæs- 在重读音节中变为 **dræ-/dræs-**。")
H2("7.3 格与变位")
P("名词启用古 **42 位变格表**（6 个人称 × 7 个格，含夺格 -sa 等）；动词启用古 **21 位变位表**。")
NOTE("古 42 位变格表与 21 位变位表为诗歌体独立系统，其人称与格形式不与常规体／敬体人称词缀一一对应，禁止与常规体混用。")
H2("7.4 语调")
P("四种基础调型：陈述句（重音位置降调）、疑问句（句首抬升后逐步下降）、祈使句（重音位置抬升）、特殊疑问句（首尾两处抬升、中段平缓）。")

H2("课文　短诗（诗歌体诵读）")
P("用诗歌体诵读以下短诗：取消送气、以动词词根为句重音、词首 dæs- 读作 dræs-。")
EX("**Lànga noktæt,**", "光在夜里，")
EX("**çola dienæt.**", "太阳在白天。")
EX("**Ya lotló kordiæt,**", "我在你的心里，")
EX("**lot yaló memoriæt.**", "你在我的记忆里。")
EX("**Dræs revenonta, daia çola ráda.**", "当太阳升起时，我即将归来。")

H2("第七章练习")
Q(["诗歌体与常规体的关系是什么？",
   "诗歌体取消了什么、保留了什么？"])
ANS("历史方言变体，独立系统，仅限诗歌文体，禁止与常规体混用。")
ANS("取消送气与音高重音；保留清浊对立（t/d、k/g）。")
SUMMARY(["诗歌体：取消送气、r 全颤音、节律重音、夺格。",
         "42 位变格 + 21 位变位，禁止与常规体混用。"])

# ================= 第八章 =================
doc.add_page_break()
H1("第八章　课文选读")
P("本章收录六篇原创短文，分「人与**自然**」「人与**自我**」「人与**社会**」三组，每组两篇，篇幅由约 50 词递增至约 165 词。建议先读维古登语原文，再对照中译，最后做思考题。")
P("阅读提示：**一词一义**——生词先看词根（可查《词典》），再按词缀链拆解；**格与时相**——名词看词尾的格标记，动词看体态/时态/人称的叠加顺序；**语序**——SOV 是骨架，定语在核心词前，从句由 ve / daia / sær / se / abo 引导并后置。")
QUESTIONS = {
    1: ["文中写到了哪些自然之物？「我」的心情如何？", "找出一个带格后缀的名词与一个带时态词缀的动词。"],
    2: ["「我」在哪里行走？他看见了什么？", "本文的「我」为什么快乐？"],
    3: ["「我」在向自己追问什么？他给出了什么答案？", "「心」在文中反复出现，试说明它的作用。"],
    4: ["夜里「我」做了哪几件事？", "「过去」与「未来」在文中各是什么颜色？为什么？"],
    5: ["桥上「我」遇见了谁？两人为何一同行走？", "两人的家分别在哪里？这说明了什么？"],
    6: ["文中出现了哪几类人？他们在做什么？", "「我」对这座城市的感情如何？从哪些句子看出来？"],
}
for _t in TEXTS:
    _words = len(re.findall(r"[A-Za-zÀ-ɏ]+", _t["ug"]))
    RD_HEAD(_t["n"], _t["theme"], _t["title"], _words)
    RD_BODY(_t["ug"])
    RD_ZH(_t["zh"])
    RD_Q(QUESTIONS[_t["n"]])

# ---- 分课词汇（按首次出现，供附录 C 使用）----
DICT = {x["word"]: x for x in json.load(open(
    os.path.join(REPO_ROOT, "dictionary", "ueguden_dict.json"),
    encoding="utf-8"))["entries"]}
_DW = {k.lower(): v for k, v in DICT.items()}
_AFF = sorted(set((
    "gàlo gòle ona anto bela itá ment ize mis tut pha shŭ nai dai lai vai sai çe ge te rw de mŭ "
    "ma mé on un øt ŭt æt åt ló nó om oma der das gel gal os omo dem dap tís tæph nya ta se re "
    "an er es ion il lok li if i ti rad sén tús ión té t m f c s ia get çet tet næ va iter").split()),
    key=len, reverse=True)


def _resolve(tok):
    wl = tok.lower()
    if wl in _DW:
        return _DW[wl]
    for a in _AFF:
        if wl.endswith(a) and len(wl) > len(a):
            r = wl[:-len(a)]
            if r in _DW:
                return _DW[r]
            for a2 in _AFF:
                if r.endswith(a2) and len(r) > len(a2) and r[:-len(a2)] in _DW:
                    return _DW[r[:-len(a2)]]
    return None


CH_SET = {"第一章　语音与拼写", "第二章　名词、代词与数词", "第三章　动词系统",
          "第四章　形容词、副词与派生", "第五章　句法", "第六章　语用与敬体",
          "第七章　诗歌体（古 Ueguden）", "第八章　课文选读"}


def _p_sz(el):
    szs = [int(s.get(qn("w:val"))) for s in el.iter(qn("w:sz")) if s.get(qn("w:val"))]
    return max(szs) if szs else 0


per_ch = {}
_cur = None
_uabo = set()
for el in doc.element.body.iterchildren():
    if el.tag == qn("w:p"):
        txt = "".join(x.text or "" for x in el.iter(qn("w:t")))
        if txt.strip() in CH_SET and _p_sz(el) >= 32:
            _cur = txt.strip()
            per_ch[_cur] = []
            continue
        if _cur is None:
            continue
        txt = re.sub(r"/[^/]*/", " ", txt)
        for tok in re.findall(r"[A-Za-zÀ-ɏ]+", txt):
            if len(tok) < 2:
                continue
            w = _resolve(tok)
            if w and w["word"] not in _uabo:
                _uabo.add(w["word"])
                per_ch[_cur].append(w["word"])
    elif el.tag == qn("w:tbl") and _cur is not None:
        txt = "\n".join("".join(x.text or "" for x in c.iter(qn("w:t"))) for c in el.iter(qn("w:tc")))
        txt = re.sub(r"/[^/]*/", " ", txt)
        for tok in re.findall(r"[A-Za-zÀ-ɏ]+", txt):
            if len(tok) < 2:
                continue
            w = _resolve(tok)
            if w and w["word"] not in _uabo:
                _uabo.add(w["word"])
                per_ch[_cur].append(w["word"])

# ================= 附录 A =================
doc.add_page_break()
H1("附录 A　语法词缀速查")
H2("名词／形容词")
TBL(["范畴", "单数", "复数"],
    [["主格", "-ma", "-mé（复数标记 -té＋格后缀）"], ["宾格", "-gàlo", "-gòle"],
     ["与格", "-on", "-un"], ["工具格", "-øt", "-ŭt"],
     ["方位格", "-æt", "-åt"], ["属格", "-ló", "-nó"],
     ["形容词格", "-t/-m/-ĉ/-f/-c/-s", "同单数"]],
    widths=[4.0, 5.0, 7.0])
H2("动词（按构形顺序）")
TBL(["范畴", "词缀"],
    [["体态（简单）", "-mis 起始 / -tut 终止 / -pha 持续 / -shŭ 反复"],
     ["体态（复合）", "dæs＋(-tut 完成 / -shŭ 惯常 / -pha 进行 / -mis 即将)；dæ＋(-tut 经历 / -shŭ 存续 / -pha 瞬时 / -mis 尝试)"],
     ["时态", "-çe 过去 / -ge 现在 / -te 将来"],
     ["语态", "-ona（零）主动 / -rw 被动 / -de 中动 / -mŭ 反身"],
     ["极性", "（零）肯定 / -dai 肯定强调 / -nai 否定"],
     ["人称（常体）", "-om / -oma / -der / -das / -gel / -gal"],
     ["人称（敬体）", "-os / -omo / -dem / -dap / -tís / -tæph"],
     ["语气", "（零）陈述 / -ia 疑问 / -ta 祈使 / -se 条件 / -re 虚拟"],
     ["情态", "-lai 能够 / -vai 应该 / -sai 想要"]],
    widths=[4.0, 12.0])

# ================= 附录 B =================
doc.add_page_break()
H1("附录 B　数词速查")
TBL(["数", "词", "数", "词"],
    [["1", "éno", "6", "séx"], ["2", "tvá", "7", "séva"],
     ["3", "tré", "8", "áta"], ["4", "fira", "9", "nía"],
     ["5", "fém", "10", "tía"], ["0", "zána", "百", "-rad"],
     ["十", "-ti", "千", "-sén"], ["万", "-tús", "亿", "-ión"]],
    widths=[3.0, 5.0, 3.0, 5.0])
P("序数词＝基数词＋主格形容词后缀 -t（éno → énot）；序数作形容词按格变（énom 宾格）。")

# ================= 附录 C =================
doc.add_page_break()
H1("附录 C　分课词汇表")
P("本表按**课次顺序**编排：每课列出该课首次出现的词，共 %d 词。可作课前预习与课后复习之用；词形与词义以《词典第七版》为准。" % sum(len(v) for v in per_ch.values()))
for _title, _words in per_ch.items():
    if not _words:
        continue
    H2("%s　（%d 词）" % (_title, len(_words)))
    TBL(["词", "音标", "词类", "释义"],
        [[w, DICT[w]["ipa"], DICT[w]["pos"], DICT[w]["gloss"].rstrip("。")] for w in _words],
        widths=[3.2, 3.6, 2.4, 7.0], font=9.0)

# ================= 附录 D =================
doc.add_page_break()
H1("附录 D　完整例句集")
P("以下例句由简到繁，覆盖本教程全部语法点：")
TBL(["维古登语", "中文"],
    [["Làngom.", "我喜欢你。（省略主语与宾语）"],
     ["Tokinma poemagàlo daphge.", "人读诗。"],
     ["Ya toki tokingàlo vidge.", "我看见这个人。"],
     ["Yaphnó mlnk belat est.", "我们的书是美丽的。"],
     ["Ya poemagàlo daphgenaiom.", "我不读诗。"],
     ["Ya poemagàlo daphgeia?", "我读诗吗？"],
     ["Tokinia poemagàlo daphge?", "谁读诗？"],
     ["Poemagàlo daphta.", "读诗吧！"],
     ["Ya poemagàlo dæs daphtutçeom.", "我读完了那首诗。"],
     ["Ya poemagàlo dæs daphtutçenaiom.", "我没有读完那首诗。"],
     ["Tokin ve ya vidge, dormirge.", "我看见的那个人在睡觉。"],
     ["Ya sci ve lot venge.", "我知道你来了。"],
     ["Daia ya venge, lot vidgeom.", "当我回来时，我看见你。"],
     ["Sær nokt est, yaph dormir.", "因为夜已深，我们睡觉。"],
     ["Lot limse, ya vidge.", "如果你吃，我就看。"],
     ["Abo ya vol, ya povnai.", "尽管我想要，但是我不能。"],
     ["Lot mlnkgàlo daphgedemia?", "您读书吗？（敬体）"],
     ["Lotgàlo ya vidge.", "你，我看见。（OSV 强调）"]],
    widths=[9.0, 7.0])

# ================= 附录 E =================
doc.add_page_break()
H1("附录 E　综合对话")
P("一段综合运用全教程语法点的对话（含从句、体态、敬体、方向与格、宾格复数等）：")
DIALOG("A", "**Salút, kamaradi! Daia lot venge, yaph kune parlaroma.**（你好，朋友！当你回来时，我们一起说话。）")
DIALOG("B", "**Salút! Ya yester andarçeom makonton. Toki makont hárat æ belat est.**（你好！我昨天向山里去了。那座山又高又美。——与格表方向）")
DIALOG("A", "**Daia lot andarçe, lot vøia vidçe?**（你去的时候，看见了什么？）")
DIALOG("B", "**Ya flóragòle æ birdgòle vidçeom.**（我看见了花和鸟。——宾格复数）")
DIALOG("A", "**Bela! Abo nun nokt est, yaph kænæt revenoma.**（真美！但现在天黑了，我们回家吧。）")
DIALOG("B", "**Wa. Yaph kænæt revenoma, ve yaph kune félat estoma.**（好的。我们回家——我们在一起很开心。）")
DIALOG("A", "**Tial ya esperom!**（所以我期待！）")

# ================= 结语 =================
doc.add_page_break()
H1("结语")
P("至此，你已系统学完维古登语的核心语法：从字母与音系，到黏着式的名词格与动词词缀链，再到 SOV 句法与各类从句，以及诗歌体方言变体。")
P("下一步建议：① 熟记附录 A 的词缀速查表；② 对照《词典第七版》扩充词汇；③ 尝试把《在信里写给你》逐句解码，再动笔写一封自己的维古登语书信。")
p = _par(spacing=1.5, before=12, after=0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("祝学习愉快！")
_set_font(r, 11, color=GRAY)
r = p.add_run(" Salút, æ græses!")
_set_font(r, 11, bold=True, color=INK, latin=LATIN, east=CN)

OUT = os.path.join(HERE, "维古登语教程（重编版）.docx")
doc.save(OUT)
print("已保存 →", OUT)
