# 维古登语语料库（规范统一版迁移基线）

> **状态：迁移复核中。** 原文冻结在 [`../archive/corpus-v7-pre-unification/`](../archive/corpus-v7-pre-unification/)；
> 现行文件的逐行变更和状态见 [`../migration/corpus-review.csv`](../migration/corpus-review.csv)。
> 语料是实际作品，不是规则的替代来源；规范冲突时以 [`../docs/00-unified-grammar.md`](../docs/00-unified-grammar.md) 为准。

## 篇目

| 体裁 | 文件 | 规范统一版处理状态 |
| --- | --- | --- |
| 诗歌（古 Ueguden） | `poems/the-internationale.md` | 原样保留；焦点／人称／格位逐行复核工作表见 `poetry/review/`，未做追溯判错 |
| 诗歌（古 Ueguden） | `poems/dithyramb.md` | 同上 |
| 书信（常规体） | `letters/letter-to-the-beloved.md` | 原文保留；逐句语义回译待作者复核；已检出旧形另表登记 |
| 书信（常规体） | `letters/written-in-a-letter.md` | 原文保留；逐句语义回译待作者复核 |
| 书信（常规体） | `letters/to-dear-you.md` | 已按 §2.1 把 3 处旧短复数补为完整 `-té+格`；未做语义擅改 |
| 小说（双语对照） | `novel/threshold-endless-night-vol2.md` | 已按 §2.1 把 42 行、58 处旧短复数补全；其余词汇／句法迁移与逐句原意核对待作者复核 |

## 新增语用实例

[《阈界》 · Ufufa](scripts/ufufa.md)　剧本 v4.0，74 段中维对照。观察许诺、祈愿和告别如何随对白情境变化。文学试译，待复核，单独收录于旧版迁移统计之外。

## 本版实际完成的迁移

`tools/migrate_corpus.py` 只执行可从提案直接裁决、且不改变词汇语义的**短复数补全**：
`名词词干+复数格尾` → `名词词干+té+同格尾`。共修改 **45 行、61 处**（小说 42 行 58 处；书信 3 行 3 处）；
全部 1,396 行（含标题、元数据行）均在迁移台账中逐行登记原句、新句、规则与状态。

**没有完成的不能写成完成**：

- “中文原意回译逐句核对”尚待作者／译者复核，本次只证明替换限于形态层，没有改动词汇或语义。
- 提案指出的其他旧形（如语料中仍见的 `mal-` 家族、`kŭ` 等）不按字符串盲改；已登记为未改／待裁定，见 `migration/legacy-wording.csv`。
- 两首古 Ueguden 诗保留原貌，逐行焦点标注是待办工作表，不是伪造的已完成分析；本版不追溯判它们错格。

## 重新生成迁移台账

```powershell
python tools/migrate_corpus.py
```

脚本从 `archive/corpus-v7-pre-unification/` 重新读取基线，幂等覆盖本目录六个 Markdown；
不会读取已经改过的现行文件，因此可回滚、可复查差异。
