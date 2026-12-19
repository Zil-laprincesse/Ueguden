# Ueguden 规范统一版 · 合订索引

> 本文件是索引，不另立规则。权威正文与四份明细附表已直接维护为独立 Markdown；
> 为防止两份长文漂移，本版不再复制一份旧式“总纲”。要通读完整规范按下列顺序合读。

| 部分 | 文件 | 说明 |
| --- | --- | --- |
| 统一总则 | [`00-unified-grammar.md`](00-unified-grammar.md) | 唯一权威语法正文；冲突最终口径 |
| 正字法 | [`02-orthography.md`](02-orthography.md) | 字母—音位、附标、NFC、旧形映射 |
| 音位与读音流程 | [`01-phonology.md`](01-phonology.md) | 七步可预测读音、词素边界、例外分层 |
| 音节与重音 | [`03-syllable-stress.md`](03-syllable-stress.md) | 音节首尾、重量敏感重音、句重音 |
| 词法 | [`04-morphology.md`](04-morphology.md) | 词类、六格两数、形容词、代词、数词、唯一动词公式、构词 |
| 体态表 | [`05-aspect.md`](05-aspect.md) | 十二体态：4 简单＋`dæs`4＋`dæ`4 |
| 句法 | [`06-syntax.md`](06-syntax.md) | SOV、格支配、NP、否定、疑问、敬体、省略 |
| 从句 | [`07-clauses.md`](07-clauses.md) | 关系 ve 空位、回指、补语顺序、配价 |
| 高级条目的处置 | [`08-advanced-grammar.md`](08-advanced-grammar.md) | 已采纳 vs 实验/不保留 |
| 古体诗歌规范 | [`09-poetic-register.md`](09-poetic-register.md)、[`10-poetic-tables.md`](10-poetic-tables.md) | 独立试验规范，禁混入常规体 |
| 转译方案 | [`11-translation-scheme.md`](11-translation-scheme.md) | 从右逆拆、中文重排、回译审校 |
| 学习路线 | [`12-tutorial.md`](12-tutorial.md) | 统一版精简教程；旧长教程只归档 |
| 数量与词典人工审定 | [`16-quantity-and-lexicon.md`](16-quantity-and-lexicon.md) | 作者第二轮正式规范：数量决定数、句法决定格；词典证据等级、配价与十六字段 |
| 历史／编辑 | [`14-errata-history.md`](14-errata-history.md)、[`15-rewrite-spec-v2.md`](15-rewrite-spec-v2.md) | 前者仅是历史索引；后者仅小说编辑指南 |

**机器可读数据源**：`spec/ueguden-v1.json`。任何冲突，先改规则源与 `spec/decisions.csv`，再回填本表所列文档并跑 `tools/validate.py`、`tests/`。旧 `archive/docs-v7-pre-unification/13-full-spec.md` 只供历史比对，不能拿它推翻现行表。
