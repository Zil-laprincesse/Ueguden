# 贡献指南 · Ueguden 规范统一版（复核稿）

维古登语是为文学创作而设的黏着语。规范统一版坚持：**保留黏着词法、常规体 SOV、十二体态与独立古 Ueguden 诗歌体**；不引入任何其他自然语或人造语的规则。贡献先读 [`spec/REVIEW.md`](spec/REVIEW.md) 与 [`spec/decisions.csv`](spec/decisions.csv)。

## 一、修改入口

| 类型 | 入口 | 禁止 |
| --- | --- | --- |
| 规则修改／裁定 | `spec/ueguden-v1.json` → 在 `spec/decisions.csv` 增改记录 → 回填 docs → 跑测试 | 只改 docs 让规则源与正文漂移 |
| 词典数据 | `tools/apply_unified_lexicon.py`（可判定项）→ `tools/export_unified_dict.py` | 手改 JSON 后不重建 CSV/MD/HTML；伪造义项、配价、词源 |
| 新词／新义 | Issue 先讨论并给证据；作者批准后入统一版规则源，再发新 `uid` | 把世界语等外部词形或规则当维古登语现役形 |
| 读音 | 先读 01/02/03；例外须登记类别、词源/理由与试听状态 | `g→j` 全局替换；把候选音当成已录音定稿 |
| 语料 | 从 `archive/corpus-v7-pre-unification/` 基线通过 `migration/` 可回滚迁移 | 全局批量替换、未逐句核对原意就写“已回译通过” |
| 古体诗 | 只在 `09/10` 与 `poetry/` 试写；旧诗原貌不追溯判错 | 把古体 42/21 位混入常规体六格/常体人称 |

## 二、硬性规则

1. **权威顺序**：`spec/ueguden-v1.json` → `docs/00-unified-grammar.md` → 主规范 02/04/06 → 明细附表 01/03/05/07 → 独立 09/10 → 说明教程派生层。旧 `archive/` 只作历史，不是现行标准。
2. **旧 docs 不再自动生成**。`archive/docx/`、旧 `docx2md.py`/`build_dict.py` 只保留历史链，不能运行后覆盖现行 `docs/` 或 `dictionary/`。
3. **否定与音值**：`g` 一律 `/ɡ/`，`j /d͡ʒ/`，旧 ĝ 只历史；`ph` 词素内 `/f/`；音标内不混入 `à/ò`，词头只用正字法字母。旧功形只可放历史/反例/输入提示语境。
4. **诗歌体不得与常规体混用**；混用按常规体。古 Ueguden 为独立试写规范，当前两首旧诗尚未逐行审定，不能把未标注写成已通过。
5. **证据边界**：没有证据的配价、词义、搭配、词源、重音只能标“待复核”。现有 `dictionary-review.csv` 4,344 条即权威待办表；不得把结构校验 0 错误宣传成全部语义审查完成。

## 三、提交前自检

```powershell
cd ueguden
$env:PYTHONIOENCODING="utf-8"
python tools/validate.py
python tools/validate.py --corpus
python -m unittest discover -s tests -v
node tests/test_ipa.js
```

0 错误是最低门槛，人工规则复核仍必须。改语料/词典后先重生成对应派生文件，并看 `git diff ddebe3e --stat` 与逐行审核台账。当前复核分支不自动推送远端。

## 四、提案模板

```yaml
提案编号: Dxx（由维护者在 decisions.csv 登记）
原位置: docs/xx §y 或 corpus/file:line
现状与证据: （只引库内材料，不用其他语言规则凑论据）
拟改: （唯一默认答案＋例外范围）
影响: 词典 / 规则源 / docs / 语料 / 工具 / 测试
验证: （新增/更新的测试与实跑结果）
状态: 待作者裁定 / 已采纳 / 驳回
```

## 五、提交信息与许可

用带前缀的祈使句，如 `spec: 统一完整复数形并登记 D02`、`tools: 拆分纯读音函数`、`corpus: 迁移 61 处旧短复数`。代码按 [MIT](LICENSE-MIT)，文档、词典、语料按 [CC BY-SA 4.0](LICENSE) 授权。遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
