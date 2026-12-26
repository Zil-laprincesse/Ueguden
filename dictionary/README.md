# Ueguden 词典 · 规范统一版复核稿

## 动词扩充提案

[动词表](verbs.csv) 按有动词义项的词头去重，收录 767 个纯动词、兼类词 bedaur、词根 ven 和 1231 个新增拟词。现有词条的主题留空。离线词典可单独筛选新增拟词，输入主题名可查该类词。

U7-4345 至 U7-5575 为 AI 拟造的双音节原生词根，按音节模板随机组合，第一音节重读。汉语义项按生活、交流、教育、自然等主题选取。配价仅指所列用法的建议句型。拟词未经作者审定，尚待检查近义重叠、搭配、听感及例句。编号沿用基线格式，原始第七版归档保持不变。

## 第七版基线的编辑复核

本轮由 AI 辅助编辑。线上词典展开义项可查编辑推定和拟例。六条作者明示配价保留在词头，其他句型依第七版汉译拟定，普通及物义默认主宾结构。名词按首义清单给出计量建议。兼类按词类拆分，未穷尽同一词类的多义现象。原 IPA 只转录已有分音和重音，未试听。词源等级 U 表示本轮未独立核实，原始词源照录。

[复核表](../spec/dictionary-review.csv) 的 editorial_frames 是编辑建议，form_refs 为不分大小写的同形词定位，最多三行，不能证明词义。unresolved 列出各义项尚无结论的字段。生成规则见 [sense_review.py](../tools/sense_review.py)。部分审定仅指已做字段级检查。

基线数据为 **Ueguden 规范统一版 1.0.0-review.2** 的复核稿，基于词典第七版，**4344 条，未增删任何词条**。
词典版次 `dict_rev=7` 保留为词表基线；JSON 顶层 `standard="ueguden-unified-v1"`、
`standard_version="1.0.0-review.2"`、`dictionary_revision="unified-v1-verbs-2000"` 标记本次复核。

## 文件

| 文件 | 用途 |
| --- | --- |
| [`ueguden_dict.json`](ueguden_dict.json) | **现行机器数据源**（导出 CSV/MD/HTML 的唯一来源） |
| [`ueguden_dict.csv`](ueguden_dict.csv) | UTF-8 BOM；字段 `n,uid,word,ipa,pos,gloss,etym` |
| [`ueguden_dict.md`](ueguden_dict.md) | 供阅读与检索的 Markdown 表，含 `uid` |
| `archive/` | 历代词典历史快照，保持旧貌，不追改、不作现行标准 |
| [`../spec/dictionary-review.csv`](../spec/dictionary-review.csv) | 全部 5575 条的逐条审核与待复核标记 |

## 本次复核实际做了什么

- 给全部条目发放稳定引用号 `uid=U7-0001…U7-4344`；`n` 保留原排序，以后可重排，`uid` 不随排序漂移。
- 保留原有 `word / ipa / pos / gloss / etym` 内容；**没有证据的义项拆分、配价、搭配、语源改写一律不编造**。
- 对提案明确给出的可直接判定错误：`doktrino`、`projekciilo` 补记 `kʰ`；详见 `spec/dictionary-review.csv`。
- 作者第二轮撤销 `làng` 历史例外：六词 `#2102–2107` 的 IPA 已按规则重化（`/laŋɡ/、/ˈlaŋ.ɡa/、/ˈlaŋ.ɡən/、/ˈlaŋ.ɡif/、/ˈlaŋɡ.d͡ʒi/、/ˈlaŋɡ.li/`），JSON 不留 `pronunciation_exception`。`oe` 八条登记为借词／词素／分读例外，仍待试听；`-rw`、`-der`、`-lai` 等试听候选按作者“等先听听再说”暂缓，不当成已确认。`spec/ipa-candidates.csv` 现有 20 条候选，不自动覆写正式 IPA。
- `iter-` #1605–1614 的旧读音与现行前缀 `/i.tʰəɹ/` 冲突：已在审核表明确标“待试听重定”，生成候选单独存放，不偷偷覆写正式 IPA。
- 作者第二轮明示 `dormir` 一价、`vid` 二价、`daph` 二价、`ven` 一价可附目标、`sci` 二价、`est` 按义项（系词／存在）分别规定，已写入 `valency`；其余动词及所有词的逐义项人工审定字段标“待审定”。
- 每条新增 `senses`（schema `ueguden-sense-v1`），含词形、义项编号、词类、可数性、配价、格支配、搭配限制、构词分析、音节划分、重音位置、词源、证据等级、语体、例句、出处、审定状态；未知值写“待审定”，不编造。

## 如何重生成

```powershell
python tools/apply_unified_lexicon.py   # 幂等写回规则允许的修改 + 全量审核表
python tools/export_unified_dict.py     # JSON → CSV / Markdown / HTML
python tools/validate.py                # 四格式一致性
```

旧说明“不要手改词典，只改 docx 再 build_dict.py”仅适用于历史归档；统一版现行维护入口是 JSON 与 `apply_unified_lexicon.py`。旧生成脚本在 `archive/tools-v7-pre-unification/`，不会自动覆盖本目录。

## 尚未完成，不能冒充

提案 §5.1 的完整词典治理目标（逐义项词义/配价/搭配/词源/例句/语体/发音例外单列）是持续审校工程。
本版完成的是**全量结构复核、稳定引用、可直接裁决项和问题清单**；其余 765 条动词（除提案点名的两条）
及大量名词的语义细目仍标注待复核。请按 `spec/dictionary-review.csv` 的 `flags` 与 `status` 阅读，不能把“通过结构校验”理解为“义项已全部学术审定”。
