---
title: Ueguden 维古登语 · 规范统一版（复核稿）
standard: ueguden-unified-v1
version: 1.0.0-review.2
status: 作者第二轮复核稿；已推送 GitHub main
---

# Ueguden · 维古登语

> **维古登语（Ueguden）** 是为诗歌、小说、书信等文学创作而设的黏着语人造语（artlang）。
> 本仓库现为 **Ueguden 规范统一版 · 1.0.0-review.2**：依《维古登语修订方案》重构，
> 已按作者指示推送到 GitHub `main`，提交历史保留在 `refactor/ueguden-unified-v1` 的本地分支；仍欢迎作者复核裁定项。
> 基线提交：`ddebe3ef9f69b83164ef2402228e8105b26b2420`。

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)
[![Dictionary](https://img.shields.io/badge/dictionary-5575%20entries-blue.svg)](#现行标准)
[![Standard](https://img.shields.io/badge/standard-unified%20v1%20review-orange.svg)](#这是规范统一版)

## 这是规范统一版

本版保留并统一以下语言特色：**黏着词法、常规体 SOV、十二种有标体态、独立古 Ueguden 诗歌体**。
所有现行规则只取自库内《维古登语修订方案》及既有维古登语材料，不引入其他自然语或人造语的规则。

**复核入口：**

| 文件 | 用途 |
| --- | --- |
| [`spec/REVIEW.md`](spec/REVIEW.md) | 复核总览：改了什么、哪些已落实、哪些必须由作者拍板 |
| [`spec/decisions.csv`](spec/decisions.csv) | 31 条冲突／提案裁定台账（D01–D31；D24–D31 为作者第二轮裁定） |
| [`docs/00-unified-grammar.md`](docs/00-unified-grammar.md) | **唯一权威语法正文** |
| [`spec/ueguden-v1.json`](spec/ueguden-v1.json) | 机器可读单一规则数据源 |
| [`spec/dictionary-review.csv`](spec/dictionary-review.csv) | 全部 5,575 条的逐条复核清单 |
| [`migration/README.md`](migration/README.md) | 语料迁移记录与逐句状态 |
| [`tests/`](tests/) | 自动语言回归测试 |

## 现行标准与权威层级

1. **规则源**：[`spec/ueguden-v1.json`](spec/ueguden-v1.json)。
2. **权威正文**：[`docs/00-unified-grammar.md`](docs/00-unified-grammar.md)。
3. **主规范**：[`docs/02-orthography.md`](docs/02-orthography.md) 正字法、[`docs/04-morphology.md`](docs/04-morphology.md) 词法、[`docs/06-syntax.md`](docs/06-syntax.md) 句法。
4. **明细附表**：[`docs/01-phonology.md`](docs/01-phonology.md)、[`docs/03-syllable-stress.md`](docs/03-syllable-stress.md)、[`docs/05-aspect.md`](docs/05-aspect.md)、[`docs/07-clauses.md`](docs/07-clauses.md)。
5. **独立诗歌体**：[`docs/09-poetic-register.md`](docs/09-poetic-register.md)、[`docs/10-poetic-tables.md`](docs/10-poetic-tables.md) 只用于古 Ueguden 诗歌，不得混入常规体。
6. **派生层**：说明、教程、网页、词典展示如有出入，以主规范为准。
7. **历史档**：旧版全部 `docs/` 原样冻结在 [`archive/docs-v7-pre-unification/`](archive/docs-v7-pre-unification/)；旧 `archive/docx/` 与旧网页工具也不再是现行源，不再自动回写 `docs/`。

> ⚠️ 本版正在复核，旧版文档、旧词典版次说明与旧网页中残留的过时规则**只属于历史档**。
> 不要把归档或备份目录的旧形当现行标准。

## 统一版改了什么

- **消除规则冲突**：一份主语法 + 四份明细附表；旧 `00–15` 不再同时充当互相矛盾的“规范”。31 条裁定见台账。
- **可预测读音**：统一七步流程；`g` 一律 `/ɡ/`、`j /d͡ʒ/`；`ph=/f/`、`-pha=/fa/`、`-ia=/i.ja/`；同元音、分音符、成音节 `l`、重音与弱化的先后固定。带“待试听”的候选不冒充已录音定稿。
- **形态句法可生成、可回解**：完整复数 `-té+复数格`；`-dai` 位于体态后、时态前；十二体态固定语义；`ve` 关系从句一个共指空位；动词配价决定“完整句”；零主语与对话残句分开。
- **词典逐条复核**：4,344 条全部保留原序号并发放稳定 ID `U7-0001…U7-4344`；每条新增 `senses` 十六项人工审定字段，未知写“待审定”不编造。作者第二轮撤销 `làng` 历史例外并重化六音标；`oe` 8 条及 10 条 `iter-` 族等共 20 条读音候选单列待试听。`dormir/vid/daph/ven/sci/est` 六个配价按作者第二轮写入，其余待审。
- **诗歌体独立**：发布可试写的五条古体规则和 **77 个逐格样例行**；不追溯判旧诗错格。
- **文学迁移**：语料按规则白名单逐句迁移；未裁定的句子留在待复核清单，不冒充已审。
- **自动测试**：结构验证器 + 语言生成／解析回归 + 读音函数测试。

## 目录

| 目录 | 内容 |
| --- | --- |
| `spec/` | 单一规则源、schema、31 条裁定台账、词典逐条审核表、20 条读音候选、复核报告 |
| `docs/` | 现行统一版规范（Markdown 直接维护，不再由旧 docx 自动覆盖） |
| `dictionary/` | 现行 JSON / CSV / Markdown；`archive/` 只存历代快照 |
| `corpus/` | 现行语料迁移基线（状态以 `migration/corpus-review.csv` 为准） |
| `poetry/` | 古 Ueguden 77 个逐格样例与两诗复核工作表 |
| `migration/` | 原句、拟改、理由、回译核对与待复核清单 |
| `tests/` | `unittest` 语言测试与 Node 读音测试 |
| `tools/` | 规则内核、词典导出、纯读音函数、诗歌样例生成、验证器 |
| `archive/` | 旧规范、旧词典源、旧网页工具与历史材料；只读历史，不作现行规范 |
| `index.html` | 统一版入口；旧教程／默写成品已整体冻结到 `archive/textbook-v7-pre-unification/`、`archive/study-v7-pre-unification/` |

## 快速自检

```powershell
cd ueguden
$env:PYTHONIOENCODING = "utf-8"       # Windows GBK 控制台避免打印 Unicode 时报错
python tools/validate.py                # 结构、版本、词典三格式、审核台账
python tools/validate.py --corpus       # 另扫语料（提示级）
python -m unittest discover -s tests -v
node tests/test_ipa.js
```

重建派生数据（只写生成物，不改规则源）：

```powershell
python tools/apply_unified_lexicon.py  # 幂等：规则允许的词典修改 + 全量审核表
python tools/export_unified_dict.py    # JSON → CSV / Markdown / 离线词典网页 / 默写器
node tools/gen_ipa.js --write          # 只导出读音候选 CSV，不自动写词典
python tools/build_poetry_samples.py   # 77 个古体样例
```

## 现行规则速览

| 项目 | 统一版标准 |
| --- | --- |
| 类型／语序 | 黏着语；常规体 **SOV**；OSV 只作宾语焦点且保留宾格 |
| 字母 | 26 拉丁＋7 扩展 `ã æ å ø ŭ ç ĉ`；尖音符表长音，`à ò` 只标重音 |
| 名词 | 完整复数 `-té` 加复数格尾，如 `tokintémé / tokintégòle`；作者第二轮批准取消旧短复数变体；六格见 docs/04 |
| 数量一致 | **数量决定可数名词的数，句法决定格**：只有整个数量恰为1用单数；0、2、21等用复数；形容词仅格一致；详见 docs/16 |
| 形容词 | 只标格 `-t / -m / -ĉ / -f / -c / -s`，不标复数 |
| 动词公式 | `(助词) 词干 (体)(-dai)(时)(态)(-nai)(人称)(语气)(情态)` |
| 体态 | 简单四体 `-mis/-tut/-pha/-shŭ`；`dæs` 四复合体＋`dæ` 四复合体，共十二有标体 |
| 否定 | 动词 `-nai`；`næra` 只指没有人；同句 `næra+-nai` 只算一次否定；`næ/sen/sen-` 分开；数量零复数、数字零独立、存在否定用否定谓语 |
| 从句 | `ve` 关系后置且默认一个共指空位；名词性 `ve` 宾语从句在谓语后、主语从句在首；`daia/sær/abo/enta` |
| 词汇 | 5575 条，含第七版 4344 条及新增拟词 1231 条，见 [2000 个动词](dictionary/verbs.csv)；`dict_rev=7`；统一版状态见 JSON 元数据 |
| 古体 | 42 名词位＋21 动词位＋形副各 7 位；独立试验，不与常规体混用 |

## 复核状态

- ✅ **已落实**：权威层级、规则裁定台账、主规范与附表重写、规则内核、词典导出与审核清单、纯读音函数、77 个古体样例、自动测试、旧档隔离。
- 🟡 **请你拍板**：本稿是复核候选，不自动推送；见 [`spec/REVIEW.md`](spec/REVIEW.md) 的“作者裁定项”。
- ⛔ **不冒充完成**：逐条语义、除作者明示六个外的动词配价、全部读音试听、两首旧诗的逐行焦点标注、全部小说的逐句人工回译均标待审定/待复核，详见审核表与迁移表。人工审定标准见 [`docs/16-quantity-and-lexicon.md`](docs/16-quantity-and-lexicon.md) 与 [`spec/lexicon-schema-v1.json`](spec/lexicon-schema-v1.json)。

## 许可证

代码（`tools/`、`tests/`、`.js`）为 [MIT](LICENSE-MIT)；语法规范、教程、词典、语料与文档为 [CC BY-SA 4.0](LICENSE)。语言规范允许并鼓励用于创作衍生作品，请保留署名与相同方式共享。
