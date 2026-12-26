# Ueguden 词典 · 编辑审定版

## 词典规模

现行词典共 **5575 个词头、5607 个义项**，其中有动词义的词头 **2000 个**。稳定 ID `U7-0001…U7-5575` 保持连续。第七版的 4344 个词头保留，新增 1231 个由编辑拟造的双音节原生动词词根。

[动词 CSV](verbs.csv) 列出 2000 个含动词义的词头及各动词义项、建议句型、来源和审定状态。兼类词按词头去重，独立义项仍分别列出。

## 本轮审定说明

按作者授权，本轮逐条补齐词类、释义、可数性、配价、格支配、搭配说明、构词分析、音节与重音标注、语体、例句状态和词源证据等级。动词论元结构由词义和现行语法映射，六条作者明示配价保留单独来源标记。并列释义拆分为独立义项。

历史词源描述照录第七版。等级 D 表示原词条含推测性来源说明，U 表示未作独立核验，不能当作语言学考证结论。新增 1231 词标为编辑拟词，形式、释义和句型均为提案，作者可继续裁定。

词典已有 IPA 保留原录。`iter-` 词族按现行前缀读法调整，`va-` 派生读音按现行反义前缀调整，旧音值见词条 `previous_ipa`。IPA 尚未真人试听。原 IPA 未标音节界的条目在对应字段注明。没有原例句的条目标为未配例，避免把自动生成例句当作语料证据。

## 文件

| 文件 | 用途 |
| --- | --- |
| [`ueguden_dict.json`](ueguden_dict.json) | 机器数据源 |
| [`ueguden_dict.csv`](ueguden_dict.csv) | 词典字段表 |
| [`ueguden_dict.md`](ueguden_dict.md) | 可读词典 |
| [`verbs.csv`](verbs.csv) | 2000 个含动词义词头 |
| [`../spec/dictionary-review.csv`](../spec/dictionary-review.csv) | 每个词头的审定摘要 |

## 重新导出

```powershell
python tools/export_unified_dict.py
python tools/validate.py --strict
python -m unittest discover -s tests
```

`apply_unified_lexicon.py` 保留初始复核稿迁移用途。本编辑审定版以 JSON 为主数据源，后续导出不运行旧迁移脚本。
