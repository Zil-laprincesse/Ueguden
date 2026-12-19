# 古 Ueguden 诗歌体 · 独立试验工作区

本目录只服务工作表中的古 Ueguden 诗歌体，**不得把其中任何形态用于常规体**。
规则正文是 [`../docs/09-poetic-register.md`](../docs/09-poetic-register.md) 与
[`../docs/10-poetic-tables.md`](../docs/10-poetic-tables.md)。

| 文件 | 状态 |
| --- | --- |
| `old-ueguden-77-samples.csv` | 已生成：名词 42＋动词 21＋形容词 7＋副词 7＝77 个逐格样例行，全部来自 10 号表 |
| `review/dithyramb.csv` | 工作表的文本行与列已建；人称、格、焦点、音节数、省略、异读 **待逐行标注** |
| `review/the-internationale.csv` | 同上；旧诗原貌原样保存在语料归档与 `corpus/poems/` |

## 诚实边界

- 77 行是**语法形态试写样例**，不是新创作的诗句，也不补造词义。
- 两首现存诗目前只列逐行工作表；本版没有冒充已经完成逐行焦点恢复。
- 提案规定：焦点不能恢复先修规则／标注，不强行解释；旧诗、规范读本、白话释义分栏保存。
- 古体 `ö/ä/è` 与尾 `y/w` 的试读会改变音节数，所有读法均标“试读／待试听”，不是音频实测结果。
- 古体与常规体不得混用；混用以常规体为准。

重生成样例与工作表：

```powershell
python tools/build_poetry_samples.py
python tools/build_poetry_review.py
```
