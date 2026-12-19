# Ueguden 规范统一版 · 作者第二轮复核总览

**状态：作者第二轮复核稿 1.0.0-review.2，已按作者指示推送到 GitHub `main`。** 本地分支 `refactor/ueguden-unified-v1` 保留提交历史；基线提交 `ddebe3ef9f69b83164ef2402228e8105b26b2420`。第一轮提交 `7c5afb9` 的复核稿已按作者第二轮意见更新；规则只取库内修订方案与作者第二轮正式提案，不引入其他语言规则。

## 一、作者第二轮裁定已落实

| 裁定 | 实际变更 | 复核位置 |
| --- | --- | --- |
| 1 **同意取消旧短复数** | 旧短形彻底取消可接受变体资格，只留迁移／输入提示；`tokinmé` 不得作标准形；核心生成器只产出 `tokin+té+格` | `spec/ueguden-v1.json` noun、`docs/04`、`tests/test_language.py` |
| 2 **不批准 làng 例外，按规则重化音标** | 删除六条 `pronunciation_exception`；`à` 一律 `/a/`，n+g→`/ŋɡ/`，g→`/ɡ/`，非重读 e→`/ə/`；重化 `làng /laŋɡ/、lànga /ˈlaŋ.ɡa/、làngen /ˈlaŋ.ɡən/、làngif /ˈlaŋ.ɡif/、làngji /ˈlaŋɡ.d͡ʒi/、làngli /ˈlaŋɡ.li/`；删 `ipa.js` 相应例外表项，加回归测试 | `docs/01`、`02`、`03`、`dictionary/ueguden_dict.json`、`tests/test_ipa.js` |
| 3 **等先听听再说** | `-rw /ru/`、`-der` 短音、`-lai/-vai/-sai/-nai` 尾、`iter-` 族、`oe` 例外、`est/ve` 强弱读等读音试听候选**暂缓改定**，仍标待试听，不冒充作者已批准；`spec/ipa-candidates.csv` 由 26 条变为 20 条（làng 6 条已撤销；oe 8+iter10+doktrino/projekciilo2） | `docs/01` §4、`spec/ipa-candidates.csv` |
| 4 **数量与复数边界** | 作者《强制复数的适用范围》全节纳入正式规范：原则、基数表、数词/形容词共现、零三义、11 类特殊量词、度量集合中心、分数小数序数；机器规则源新增 `quantity_system`，核心新增 `number_agreement` / `quantified_noun` | `docs/16-quantity-and-lexicon.md`、`spec/ueguden-v1.json`、`docs/00`、`04`、`06`、`11`、`15` |
| 5 **词典人工审定标准** | 作者《词典人工证据不足的问题》《最终建议》全节纳入正式规范：逐义项配价、高频搭配六项、词源 A/B/C/D/U 证据等级、重音五级顺序、义项十六字段；每条词典加 `senses`（`ueguden-sense-v1`），未知写“待审定”，不编造 | `docs/16`、`spec/lexicon-schema-v1.json`、`dictionary/ueguden_dict.json`、`spec/dictionary-review.csv` |

裁定台账现有 **D01–D31**（D24–D31 为第二轮）。裁定状态：作者已批准 D24（取消）、D25（重化）；D26 是作者明确暂缓的试听事项；作者第二轮正式提案 D27–D31 已按文本执行。未获作者明示的历史语义与词典细目继续标待审定。

## 二、数量—复数系统（作者第二轮正式规范）

- 原则：**数量决定可数名词的数，句法决定格**。只有整个数值**恰好等于 1** 用单数；0、2、3、10、21 等其余数量用完整复数。判断看整个数值非末位。
- 标准例：`zána sovtémé`、`éno sovma`、`tvá sovtémé`、`tré sovtémé`、`tía sovtémé`、`tváti éno sovtémé`。
- 形容词只承担格一致，不承担数：`éno belat sovma`、`tré belat sovtémé`、`tré belam sovtégòle`、`tré belaĉ sovtéun`、`tré belas sovtéåt`；`tré belat sovma` 在正式常规体判数不一致。
- 零：数量零用复数（`zána sovtémé`）；数字零独立使用无须复数；存在否定用否定谓语如 `Mlnk estnai.`，不强制零数词。
- 特殊量词：逐一分配／任意一个／某一个单数；两者复数；一些／许多可数复数；所有全部可数复数、不可数单数；没有一个单数配否定结构；不止一个／一至三个复数；每三个人被计数的人用复数；每一个人≠所有人（逐一 vs 整体）。
- 度量集合：复数标直接受数词计量的中心名词（三杯水：杯复、水单；三千克黄金：千克复、黄金单；两群人：群复人复；一群人：群单人群复；三双鞋：双复鞋复；三本书：书复无额外量词）；物质名词种类/份数/制品才可数，三种水≠三杯水。
- 分数小数：`1.0`按一个单位用单数，`1.5`、`0.5`按非一；半所房子／三分之一座建筑整体仍单数表部分关系；序数不触发复数（第三所房子单数；第三批房子依集合结构）。
- **诚实边界**：规则与数一致已定；特殊量词、度量集合、分数小数的具体维古登语词形尚无作者词项依据，规范只写结构表并要求词典人工审定时给证据，没有生造新词。

## 三、词典人工审定标准与落地

作者第二轮明示六个配价，已写入 JSON `valency` 与 `senses[0]`：

| 动词 | 配价与结构 |
| --- | --- |
| `dormir` | 一价；主格＋动词 |
| `vid` | 二价；主格＋宾格＋动词 |
| `daph` | 二价；主格＋宾格＋动词；上下文可省受事但词典保留受事角色 |
| `ven` | 一价，可附目标；主格＋可选与格＋动词 |
| `sci` | 二价；主格＋宾格或命题从句＋动词 |
| `est` | 按义项分别规定；系词结构或存在结构；义项拆分与逐项证据待审 |

其余动词性词条的配价、全部词的逐义项可数性/格支配/搭配/构词分析/音节划分/重音位置/例句出处/审定状态均**标“待审定”**（`ven` 的词典词类仍标“词根”，但作者已明示按动词配价处理；词类标签本身列入人工复核）；原义、原有词源文本不改写、不冒充史实。`spec/dictionary-review.csv` 每行有状态与 flags。

证据标准：词源 A 作者确认、B 历史/造词记录/文献、C 现有词根与规则合理分析（标推定）、D 仅形似推测（标推定）、U 来源不明。重音裁定序：作者明示→固定词缀→已确认源语借词→常规重量规则→机生成待审。高频搭配须记词类语义、必需/可选格与介词、常用搭配、字面/引申/文学义、例句与反例、语料出处或作者审定记录。

每个义项字段：词形、义项编号、词类、可数性、配价、格支配、搭配限制、构词分析、音节划分、重音位置、词源、证据等级、语体、例句、出处、审定状态。JSON `senses` 每项含 `sense_id/sense_no/pos/gloss/countability/valency/case_government/collocation_restrictions/morphological_analysis/syllabification/stress_position/etymology/etym_evidence_grade/register/example/source/review_status`。原四级词条未做多义拆分者以 S1 记录整条并标待审定，不编造多个义项。

## 四、实际验证（2026-12-19 第二轮完成后）

```text
python tools/validate.py
→ 词典：4344 条 ｜ dict_rev=7 ｜ standard=1.0.0-review.2
→ 错误 0 ｜ 提示 0

python -m unittest discover -s tests -v
→ Ran 20 tests ... OK

node tests/test_ipa.js
→ 9 项读音测试通过

python tools/validate.py --corpus
→ 错误 0 ｜ 提示 1（语料为迁移基线快照；逐句状态见 migration/corpus-review.csv，不把未人工裁定写成已审）
```

新增测试：数量一致 0/1/2/3/10/21/101，1.0、1.5、0.5；`zána sovtémé` 至 `tré belaĉ sovtéun` 等作者表例；形容词不标数；`tré belat sovma` 数冲突；量词分类 11 类、分数与序数文本入规则源；全 4,344 条 `senses` 字段及 6 条配价检查；六条 làng 无旧例外且 IPA 无 æ；纯读音函数按新规则输出 `/ˈlaŋɡa/`。总自动测试 **29 项**（Python 20＋Node 9）。

仍未做／不能声称：录音听辨（作者要求等先听）；全词典逐义项语义审定；全部动词配价；旧诗逐行焦点标注；全文逐句原意回译；其他 `mal-/kŭ/ĝ` 旧形迁移。均保留为待审定/待复核，不冒充完成。

## 五、版本与回滚

- 规则源版本 `1.0.0-review.2`；词典仍 `dict_rev=7`，不增删 4,344 条；每条 `uid` 稳定；离线网页缓存号 `DICT_REV=39`（导出器重建）。
- 旧 docs/旧语料/旧工具/旧教程仍原样在 `archive/*-v7-pre-unification/`，不回写。
- 语料迁移仍是上一轮 45 行 61 处短复数补全；本轮作者批准取消旧短形，不改变迁移事实或把未回译句写成已审。
- 查看：`git -C ueguden diff 7c5afb9..HEAD --stat`（本轮相对第一轮）；全量 `git diff ddebe3e..HEAD --stat`。回滚本轮：`git revert 33a67a2`（之后补推 status 的文档提交不涉及规则）；规则回退须先改 `spec/ueguden-v1.json` 与 `spec/decisions.csv` 再重建，不能只手改生成物。
