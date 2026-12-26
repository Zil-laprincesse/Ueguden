# 贡献指南 · Ueguden 1.0.0

维古登语是为文学创作而设的黏着语。正式规范保留常规体 SOV、十二种有标体态和独立古 Ueguden 诗歌体。现行规范以 [`spec/ueguden-v1.json`](spec/ueguden-v1.json) 与 [`docs/00-unified-grammar.md`](docs/00-unified-grammar.md) 为准。版本号与正式发布规则见 [`VERSIONING.md`](VERSIONING.md)。

## 修改入口

| 内容 | 工作顺序 |
| --- | --- |
| 语法规则 | 修改 `spec/ueguden-v1.json`，在 `spec/decisions.csv` 追加裁定，回填规范文档并补测试 |
| 词典 | 修改 `dictionary/ueguden_dict.json`，重建审定索引和 CSV、Markdown、HTML 派生文件 |
| 新词或新义 | 记录作者依据或编辑造词来源、词类、义项、句法与证据等级，再分配稳定 UID |
| 读音 | 依据 01、02、03 规则；保留未试听标记，不把候选音写作录音确认结果 |
| 语料 | 从归档基线经 `migration/` 登记可回滚修改，并确认句意 |
| 古体诗 | 只在 09/10 与 `poetry/` 处理，不把古体词形与常规体混合 |

## 规范维护原则

1. 权威顺序为规则 JSON、00 权威正文、02/04/06 主规范、01/03/05/07 明细附表，再到说明与教程。归档内容仅作历史记录。
2. 正式词典义项均须有编辑审定或作者裁定状态，并记录来源、证据等级、配价与例句状态。
3. A/B/C/D/N/U 词源等级分别表示作者确认、文献支持、构词推定、来源相似推测、项目内编辑新造和来源不明。它们描述证据，不替代审定状态。
4. 未有原始例句时明确标注无示例句。未真人试听时在读音状态中说明。
5. 动词完整性依其逐义项配价记录判断；不得把词典中的单个例句扩展成全部义项的普遍规则。
6. 正式发布前同步规则源、词典数据、文档、导出物、更新日志和引用版本。

## 自检

```powershell
$env:PYTHONIOENCODING="utf-8"
python tools/validate.py --strict
python tools/validate.py --corpus
python -m unittest discover -s tests -v
node tests/test_ipa.js
```

词典派生文件由 `python tools/export_unified_dict.py` 生成。`python tools/apply_unified_lexicon.py` 在正式版中只重建逐词头审定索引，不改写 JSON 词条。

## 提交与许可

提交信息使用简短的范围前缀，例如 `spec: add prayer mood`、`dictionary: update reviewed entries` 或 `tests: cover -bé`。代码按 [MIT](LICENSE-MIT) 授权，规范、词典、语料和文档按 [CC BY-SA 4.0](LICENSE) 授权。遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
