# Ueguden 规范统一版 · 工具链

全部现行工具只读 `spec/ueguden-v1.json`／`dictionary/ueguden_dict.json`。
旧版生成器（`docx2md.py`、旧 `build_dict.py`、旧 `build_dictation.py`、旧 `gen_ipa.js`、
`novel_ueguden_data.js` 等）原样冻结在 [`../archive/tools-v7-pre-unification/`](../archive/tools-v7-pre-unification/)，
**不能再自动覆盖现行 docs、词典或网页**。

| 文件 | 作用 |
| --- | --- |
| `ueguden_core.py` | 规则内核：名词六格×两数、形容词格一致、动词唯一八槽生成与右端全候选回解、数词序数、作者第二轮 `number_agreement`／`quantified_noun`（恰为1单数，其余复数） |
| `apply_unified_lexicon.py` | 幂等写回提案可直接裁决的词典修改；发稳定 `uid`；生成 4,344 行 `spec/dictionary-review.csv` |
| `export_unified_dict.py` | 从 JSON 重建 CSV、Markdown、离线 `dictionary.html`、`dictation.html`（缓存号 `DICT_REV=39`） |
| `ipa.js` | **纯读音函数**：词素内最长匹配、`ph=/f/`、`g=/ɡ/`、`j=/d͡ʒ/`、`r` 三值、成音节 `l`、重音试算、例外表；不读写文件 |
| `gen_ipa.js` | 显式导出 CLI：`--write` 只写 `spec/ipa-candidates.csv` 候选，**不自动写正式词典** |
| `validate.py` | 统一版结构门：元数据、4,344 条 JSON/CSV/MD/HTML 一致、uid、审核表、文档存在与旧形告警 |
| `migrate_corpus.py` | 从语料归档基线做保守短复数迁移；写逐行台账，不盲改旧词族 |
| `build_poetry_samples.py` | 生成古体 77 个逐格样例行 |
| `build_poetry_review.py` | 为两首旧诗生成待逐行标注工作表 |
| `requirements.txt` | 仍列 python-docx（历史转换用；统一版现行工具不依赖第三方库） |

## 常用命令

```powershell
$env:PYTHONIOENCODING = "utf-8"
python tools/validate.py
python tools/validate.py --corpus
python -m unittest discover -s tests -v
node tests/test_ipa.js
python tools/apply_unified_lexicon.py
python tools/export_unified_dict.py
node tools/gen_ipa.js --write
python tools/migrate_corpus.py
python tools/build_poetry_samples.py
python tools/build_poetry_review.py
```

## 不再沿用旧机制

- `docs/` 是维护中的新源；旧 `.docx` 是历史输入，不参与现行生成链。
- 网页词典不再用 `DICT_REV` 当词典版次：`dict_rev=7` 是词表版次；`DICT_REV=39` 只是离线网页缓存重建号。
- 读音生成结果中，词条标 `ipa_status` 或 `pronunciation_exception` 的必须人工试听；`gen_ipa.js` 不会偷偷覆盖旧音标。
- `validate.py --corpus` 只作扫描提示；是否迁移完成以 `migration/corpus-review.csv` 的逐行状态为准。
