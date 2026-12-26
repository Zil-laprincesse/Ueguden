# Ueguden 1.0.0 · 工具链

现行工具读取 `spec/ueguden-v1.json` 与 `dictionary/ueguden_dict.json`。归档中的旧工具不能用于覆盖正式规范或词典。

| 工具 | 作用 |
| --- | --- |
| `ueguden_core.py` | 名词、形容词、动词生成与解析、数词和数量一致规则 |
| `apply_unified_lexicon.py` | 依正式 JSON 重建逐词头审定索引，不改写正式词条 |
| `export_unified_dict.py` | 从 JSON 重建 CSV、Markdown、离线词典网页和默写器；缓存号 DICT_REV=43 |
| `ipa.js` | 纯读音规则函数，不读写文件 |
| `gen_ipa.js` | 将读音候选导出至 `spec/ipa-candidates.csv`，不覆盖正式词典 IPA |
| `validate.py` | 正式版本、词典计数与导出物、稳定 ID、审定状态和规范文档校验 |
| `migrate_corpus.py` | 生成可回滚语料迁移记录 |
| `build_poetry_samples.py` | 生成古 Ueguden 逐格样例 |
| `build_poetry_review.py` | 建立古诗逐行分析工作表 |

## 常用命令

```powershell
$env:PYTHONIOENCODING = "utf-8"
python tools/validate.py --strict
python tools/validate.py --corpus
python -m unittest discover -s tests -v
node tests/test_ipa.js
python tools/apply_unified_lexicon.py
python tools/export_unified_dict.py
node tools/gen_ipa.js --write
```

`dict_rev=7` 是词典的来源基线，`dictionary_revision=ueguden-1.0.0` 标记当前词典数据。网页缓存号 `DICT_REV=43` 独立于语言版本号。读音候选和未试听状态不会由导出工具覆盖。
