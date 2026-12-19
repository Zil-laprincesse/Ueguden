# 规范统一版 · 语料迁移台账

## 基线

- 原语料：`archive/corpus-v7-pre-unification/`（由基线提交 `ddebe3e` 的 `corpus/` 冻结，原样不改）。
- 迁移后现行语料：`corpus/`。
- 逐行台账：[`corpus-review.csv`](corpus-review.csv)，共 **1,396 行**，每行有 `original/new/changed/rule/review_status`。
- 统计：[`corpus-review-summary.json`](corpus-review-summary.json)。
- 旧形待裁定：[`legacy-wording.csv`](legacy-wording.csv)，目前 **76 行**含 `mal-`／`kŭ`／`ĝ` 等候选，**只登记不擅改**。

## 已执行的修改

仅执行《维古登语修订方案》§2.1 中可确定、无语义变化的**短复数补全**：
确认词干在词典中具名词词类 → 在原有复数格尾前补 `té`。例如 `tokintémé` 已是完整形不再加；
`tokinmé` → `tokintémé`。字符串处理限于完整单词，区分大小写保留。

| 文件 | 行数 | 改动行 | 替换处 | 状态 |
| --- | ---: | ---: | ---: | --- |
| letters/letter-to-the-beloved.md | 53 | 0 | 0 | 原文保留；语义复核待作 |
| letters/to-dear-you.md | 101 | 3 | 3 | 已形态替换；回译待核 |
| letters/written-in-a-letter.md | 49 | 0 | 0 | 原文保留；语义复核待作 |
| novel/threshold-endless-night-vol2.md | 1019 | 42 | 58 | 已形态替换；其余迁移与回译待核 |
| poems/dithyramb.md | 125 | 0 | 0 | 古体旧诗原貌保留；工作表待标注 |
| poems/the-internationale.md | 49 | 0 | 0 | 古体旧诗原貌保留；工作表待标注 |
| **合计** | **1396** | **45** | **61** | |

逐行文件已由 `tools/migrate_corpus.py` 从归档基线幂等生成。

## 尚未完成的迁移（必须复核）

1. **原意回译**：本版只做了形态替换，不能以“字符串改了”代替逐句人工翻译审校。`corpus-review.csv` 的
   `review_status` 因此不是“已回译通过”；需要作者或译者逐句核对谁做什么、时间、体态、否定、语气、情态与结果。
2. **旧词族 `mal-` 等**：提案 §5.1 明言词汇化反义词不能靠删前缀反推。语料里的 `malgranda` 等应逐词判：
   是现行 `va-` 派生形、独立已词汇化词、还是须回译改写；本版不盲改。
3. **`kŭ`／`ĝ` 等旧形**：不能只用查找替换（`g→j` 会让现行 `/ɡ/` 全错）；逐行登记在 `legacy-wording.csv`。
4. **其他句法迁移**：`-sa`、零主语、关系从句空位、体态语义等提案迁移项尚未获得逐句裁定证据，
   不因本次“统一版”命名而自动宣称合规。
5. **古体诗**：不追溯判旧诗错格；逐行标注表见 `poetry/review/`，目前为空待填。

## 复核方式

```powershell
python tools/migrate_corpus.py          # 从归档基线重生成，不会叠加修改
python tools/validate.py --corpus       # 输出提示级扫描
```

查看 diff：`git diff ddebe3e..HEAD -- corpus`；查看原句：打开 `corpus-review.csv` 过滤 `changed=yes`。
对自动修改有异议时，只需把对应行标 `author_decision=reject` 并说明，重新运行脚本即可回到基线该行。
