# Ueguden 规范统一版 · 文档地图

> 版本 **1.0.0-review.2**（作者复核稿）。当前 `docs/` 是维护中的 Markdown 规范，
> 来源是 [`spec/ueguden-v1.json`](../spec/ueguden-v1.json) 与本目录正文；
> **不再**由 `archive/docx/` 自动生成，也不允许再被旧 `docx2md.py` 覆盖。
> 旧版全部文档原样冻结在 [`archive/docs-v7-pre-unification/`](../archive/docs-v7-pre-unification/)。

## 权威顺序

1. **规则数据源**：`spec/ueguden-v1.json`。
2. **唯一权威语法正文**：[`00-unified-grammar.md`](00-unified-grammar.md)。
3. **三份主规范**：[`02-orthography.md`](02-orthography.md)、[`04-morphology.md`](04-morphology.md)、[`06-syntax.md`](06-syntax.md)。
4. **四份明细附表**：[`01-phonology.md`](01-phonology.md) 音位与读音流程、[`03-syllable-stress.md`](03-syllable-stress.md) 音节与重音、[`05-aspect.md`](05-aspect.md) 十二体态、[`07-clauses.md`](07-clauses.md) 关系与名词性从句。
5. **独立古体**：[`09-poetic-register.md`](09-poetic-register.md)、[`10-poetic-tables.md`](10-poetic-tables.md) 仅用于古 Ueguden 诗歌、史诗，禁与常规体混用。其为复核中的试写版本，不追溯判旧诗。
6. **派生说明／教程／索引**：[`08-advanced-grammar.md`](08-advanced-grammar.md)、[`11-translation-scheme.md`](11-translation-scheme.md)、[`12-tutorial.md`](12-tutorial.md)、[`13-full-spec.md`](13-full-spec.md) 由主规范整理而来，冲突时以主规范为准。
7. **历史／编辑指南**：[`14-errata-history.md`](14-errata-history.md) 仅为历史索引；[`15-rewrite-spec-v2.md`](15-rewrite-spec-v2.md) 仅为小说编辑指南，不另设语法规则。
8. **作者第二轮正式规范**：[`16-quantity-and-lexicon.md`](16-quantity-and-lexicon.md) 定量—数一致边界与词典人工审定标准；规则数据在 `spec/ueguden-v1.json`、schema 在 `spec/lexicon-schema-v1.json`。

## 本次重新编排的要点

- 旧版 `docs/00-framework.md`、`12-tutorial.md` 等既有教学价值也有过时例子；现已整体归档，不再和统一版争夺权威。
- 音系、正字法、重音必须合读：先看 `00` 第 1 节，再查 `01` 七步流程和 `02` 字母表，最后用 `03` 核重音。
- 词形与句法必须合读：`04` 的数格、数词和动词唯一生成顺序，`05` 的体态语义表，`07` 的从句空位、回指和配价，`06` 的格支配与否定辖域。
- 具体冲突怎样裁定见 [`../spec/decisions.csv`](../spec/decisions.csv)，词典逐条状态见 [`../spec/dictionary-review.csv`](../spec/dictionary-review.csv)，总复核入口见 [`../spec/REVIEW.md`](../spec/REVIEW.md)。

## 阅读顺序

| 目的 | 顺序 |
| --- | --- |
| 先看改了什么、需要自己决定什么 | `spec/REVIEW.md` → `spec/decisions.csv` |
| 系统掌握现行规则 | `00-unified-grammar.md` → `02` → `01` → `03` → `04` → `05` → `06` → `07` → `16` |
| 写诗（古 Ueguden） | `09-poetic-register.md` → `10-poetic-tables.md` → `poetry/old-ueguden-77-samples.csv` |
| 查词与复核 | `spec/dictionary-review.csv` → `spec/ipa-candidates.csv` → `dictionary/ueguden_dict.md` |
| 改小说／语料 | `15-rewrite-spec-v2.md` → `migration/README.md` → `migration/corpus-review.csv` |
| 改规则 | `spec/ueguden-v1.json` → `spec/decisions.csv` → 回填派生文件 → `python tools/validate.py` → 自动测试 |

## 文档生成与冻结

- 旧 Word 文档仍在 `archive/docx/`，只作为历史来源和比对证据。需要读旧历史时看 `archive/docs-v7-pre-unification/`。
- 旧转换脚本、旧 manifest、旧网页工具都在 `archive/tools-v7-pre-unification/`，不再自动写入现行 `docs/` 或 `tools/`。
- 当前规则正文是人工审定的 Markdown；规则表在 `spec/ueguden-v1.json`。两者不同步时由 `tools/validate.py` 和测试报错。
