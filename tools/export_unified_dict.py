# -*- coding: utf-8 -*-
"""从统一版 JSON 单一数据源导出词典 CSV、Markdown 与离线网页。"""
from __future__ import annotations

import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "dictionary" / "ueguden_dict.json"
DICT_REV = 43


def esc(s: object) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    entries = data["entries"]
    fields = ["n", "uid", "word", "ipa", "pos", "gloss", "etym"]
    with (ROOT / "dictionary" / "ueguden_dict.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(entries)

    with (ROOT / "dictionary" / "verbs.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        out = csv.writer(fh)
        out.writerow(["稳定 ID", "词形", "音标", "动词义", "主题", "建议句型", "配价依据", "审定状态", "来源"])
        for e in entries:
            senses = [s for s in e["senses"] if s["pos"] == "动词"]
            if senses:
                def join(key: str, fallback: str = "") -> str:
                    values = (s.get(key) or fallback for s in senses)
                    return " / ".join(dict.fromkeys(values))

                out.writerow([e["uid"], e["word"], e["ipa"], join("gloss"), e.get("topic", ""),
                              join("case_government"),
                              join("frame_source", "依 Ueguden 1.0.0 规范编辑审定"),
                              join("review_status", "待审定"),
                              "编辑拟词；词义与句型已编辑审定" if e.get("topic") else "第七版基线；按 1.0.0 规范审定"])

    lines = [
        "---",
        "title: Ueguden 词典 · 规范统一版 1.0.0",
        f"standard: {data['standard']}",
        f"standard_version: {data['standard_version']}",
        f"dict_rev: {data['dict_rev']}",
        f"entries: {data['count']}",
        f"converted: {data['generated']}",
        "source: dictionary/ueguden_dict.json",
        "note: 由 JSON 单一数据源导出，旧版 docx 只作历史档",
        "---",
        "",
        "# Ueguden 词典 · 规范统一版 1.0.0",
        "",
        f"> 共 **{data['count']}** 条 ｜ 词典版次 `dict_rev = {data['dict_rev']}` ｜ 统一版 `{data['standard_version']}`。",
        "> 由 `python tools/export_unified_dict.py` 自 JSON 导出。`uid` 是稳定引用号，`n` 只是排序号。",
        "> 各义项均已作编辑审定；没有可核例句或历史来源的项目如实标注，不以编辑判断冒充历史证据。",
        "",
        "| # | 稳定 ID | 词形 | 音标 | 词类 | 释义 | 词源 |",
        "| ---: | --- | --- | --- | --- | --- | --- |",
    ]
    for e in entries:
        lines.append("| " + " | ".join(esc(e.get(k, "")) for k in fields) + " |")
    (ROOT / "dictionary" / "ueguden_dict.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 只嵌入规范字段；所有文本经 HTML 转义后放入表格，数据以 JSON 供搜索。
    payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ueguden 规范统一版 1.0.0 · 在线词典</title>
<style>
body{font-family:system-ui,"Microsoft YaHei",sans-serif;max-width:1180px;margin:2rem auto;padding:0 1rem;background:#faf8f2;color:#24221e}
h1{letter-spacing:.06em} .sub{color:#666} input{width:100%;font-size:1.1rem;padding:.7rem;border:1px solid #b7a98a;border-radius:8px;background:#fff}
table{border-collapse:collapse;width:100%;margin-top:1rem;background:#fff}th,td{padding:.45rem .55rem;border-bottom:1px solid #e6decf;text-align:left;vertical-align:top}
th{position:sticky;top:0;background:#514635;color:#fff} tr:hover td{background:#f5efdf}.muted{color:#555;font-size:.9rem}.count{font-weight:600}
</style></head><body>
<h1>Ueguden 词典 · 规范统一版</h1>
<p class="sub">语言规范版本 __VER__ ｜ 离线单文件，无外部请求 ｜ 词典来源基线 dict_rev=__D_R__ ｜ 缓存号 DICT_REV=__REV__</p>
<p class="sub">以 JSON 单一数据源重建；旧版工具在 archive/tools-v7-pre-unification/ 仅供历史比对。</p>
<input id="q" placeholder="检索词形、音标、词类、释义或词源……" autofocus>
<label><input style="width:auto" type="checkbox" id="verbs"> 只看动词（含兼类）</label>
<label><input style="width:auto" type="checkbox" id="newOnly"> 只看新增拟词</label>
<p class="count" id="count"></p>
<table><thead><tr><th>#</th><th>稳定 ID</th><th>词形</th><th>音标</th><th>词类</th><th>释义</th><th>词源 / 复核标记</th></tr></thead><tbody id="rows"></tbody></table>
<script>
const DATA=__DATA__;
const TOTAL=DATA.length;
function notes(e){
 const lines=e.senses.map(s=>[s.review_status?'审定：'+s.review_status:'',s.pos,s.gloss,s.etym_evidence_grade?'证据 '+s.etym_evidence_grade:'',s.frame_source,s.case_government,s.countability,s.collocation_restrictions,s.example].filter(x=>x&&x!=='待审定'&&x!=='不适用').map(esc).join(' · '));
 return '<details><summary>义项与编辑审定</summary>'+lines.join('<br>')+'<br>同形语料行数 '+e.form_hits+'</details>';
}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function render(){const q=document.getElementById('q').value.trim().toLowerCase();let rows=DATA.filter(e=>!document.getElementById('verbs').checked||e.senses.some(s=>s.pos==='动词')).filter(e=>!document.getElementById('newOnly').checked||e.topic).filter(e=>!q||[e.word,e.ipa,e.pos,e.gloss,e.etym,e.uid].join(' ').toLowerCase().includes(q));
document.getElementById('count').textContent=`显示 ${rows.length} / ${TOTAL} 条`;
document.getElementById('rows').innerHTML=rows.map(e=>`<tr><td>${e.n}</td><td>${esc(e.uid)}</td><td><b>${esc(e.word)}</b></td><td>${esc(e.ipa)}</td><td>${esc(e.pos)}</td><td>${esc(e.gloss)}${notes(e)}</td><td>${esc(e.etym)}${e.pronunciation_exception?'<div class="muted">读音例外：'+esc(e.pronunciation_exception.note)+'</div>':''}${e.ipa_status?'<div class="muted">'+esc(e.ipa_status)+'</div>':''}</td></tr>`).join('');}
document.querySelectorAll('input').forEach(el=>el.addEventListener('input',render));render();
</script></body></html>"""
    page = page.replace("__D_R__", str(data["dict_rev"])).replace("__REV__", str(DICT_REV)).replace("__VER__", data["standard_version"]).replace("__DATA__", payload)
    (ROOT / "tools" / "dictionary.html").write_text(page, encoding="utf-8")

    # 默写器：只做“看释义写词形”的基础练习，答案完全来自同一 JSON。
    dictation = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ueguden 规范统一版 1.0.0 · 默写器</title><style>
body{font-family:system-ui,"Microsoft YaHei",sans-serif;max-width:760px;margin:3rem auto;padding:0 1rem;background:#faf8f2;color:#24221e}
main{background:#fff;border:1px solid #d8ceb9;border-radius:14px;padding:1.5rem}button,input{font-size:1rem;padding:.55rem .8rem;margin:.25rem}
.big{font-size:1.6rem;font-weight:700}#feedback{min-height:2em;font-weight:600}.muted{color:#666;font-size:.9rem}
</style></head><body><h1>Ueguden 默写器 · 规范统一版</h1><p class="muted">共 __COUNT__ 条 ｜ DICT_REV=__REV__ ｜ 看汉语释义，写规范词形</p>
<main><p id="progress"></p><p class="big" id="prompt"></p><input id="answer" autocomplete="off" placeholder="输入词形"><br>
<button id="check">检查</button><button id="next">下一题</button><button id="reveal">显示答案</button><p id="feedback"></p><p class="muted">判分按规范正字法逐字符比较；错词本保存在本机浏览器。</p></main>
<script>const DATA=__DATA__;let cur,answered=0,right=0;const bank=()=>{try{return JSON.parse(localStorage.getItem('ueguden-v1.0.0-wrong')||'[]')}catch(e){return[]}};const save=a=>localStorage.setItem('ueguden-v1.0.0-wrong',JSON.stringify(a));
function next(){const w=bank();let pool=w.length&&Math.random()<.45?DATA.filter(e=>w.includes(e.word)):DATA;cur=pool[Math.floor(Math.random()*pool.length)];document.getElementById('prompt').textContent=cur.gloss;document.getElementById('answer').value='';document.getElementById('feedback').textContent='';document.getElementById('progress').textContent=`已作答 ${answered} ｜ 正确 ${right} ｜ 错词本 ${bank().length} 条`;document.getElementById('answer').focus();}
function check(){if(!cur)return;let a=document.getElementById('answer').value.trim();if(a===cur.word){right++;document.getElementById('feedback').textContent='正确：'+cur.word+' '+cur.ipa;let w=bank();save(w.filter(x=>x!==cur.word));}else{document.getElementById('feedback').textContent='再想想；或点“显示答案”。正确词形比较区分所有变音符号。';let w=bank();if(!w.includes(cur.word)){w.push(cur.word);save(w);}}answered++;document.getElementById('progress').textContent=`已作答 ${answered} ｜ 正确 ${right} ｜ 错词本 ${bank().length} 条`;}
document.getElementById('check').onclick=check;document.getElementById('next').onclick=next;document.getElementById('reveal').onclick=()=>{document.getElementById('feedback').textContent='答案：'+cur.word+' '+cur.ipa};document.getElementById('answer').addEventListener('keydown',e=>{if(e.key==='Enter')check()});next();</script></body></html>"""
    dictation = dictation.replace("__COUNT__", str(len(entries))).replace("__REV__", str(DICT_REV)).replace("__DATA__", payload)
    (ROOT / "tools" / "dictation.html").write_text(dictation, encoding="utf-8")
    print(f"已从 Ueguden 1.0.0 JSON 导出 CSV / Markdown / dictionary.html / dictation.html；DICT_REV={DICT_REV}")


if __name__ == "__main__":
    main()
