# 更新日志 · Changelog

## [Ueguden 仓库修订版 · 1.0.1] 2026-12-26 — PATCH

- 修正主页规范裁定台账数量，由 34 条更新为 35 条，与 `spec/decisions.csv` 实际记录一致。
- 仅修正文档显示错误，语言规范仍为 1.0.0，词典内容与规则未变。
- 增加验证器与回归测试，防止主页裁定数和台账行数再次不一致。

## [Ueguden 规范统一版 · 1.0.0] 2026-12-26 — 正式版

- 发布 `v1.0.0`，并在 [`VERSIONING.md`](VERSIONING.md) 建立 MAJOR.MINOR.PATCH 规则和发布标签格式。
- 为动词语气槽加入祈愿后缀 `-bé`。省略人称时按第三人称单数解释，作者例句为 `Åmíma yaphåt apud estbé.`，意为“愿爱与我们同在”。
- 将 `-bé` 收录为作者裁定的动词后缀，并将 `Åmíbé!` 收录为约定俗成的告别叹词。名词 `adiauo` 和动词 `konas` 保持各自词类和“告别”义。
- 词典定为 5,578 个词头、5,610 个义项，含动词义词头 2,000 个。全词典义项完成编辑或作者审定记录，1,231 个编辑拟造词采用 N 词源等级，U 保留给来源不明的项目。补入规范已列的 `inter-` 前缀词条，并修正旧词典中五个受事动作被误列为一价的配价。
- 统一 README、规范、词典导出、引用文件和主页版本信息。动词表显示最终审定状态并清除旧“待审定”误标，导出网页缓存号升至 `DICT_REV=43`，同时更新验证器与 GitHub Actions。
- IPA 仍有明确未试听标记；没有原始例句的词条不生成伪语料。
- 发布检查通过：严格校验 0 错误、0 提示；Python 22 项、Node 9 项测试通过。语料扫描 0 错误、1 条基线说明提示。

## [Ueguden 规范统一版 · 1.0.0-review.2] 2026-12-19 — 作者第二轮复核稿

- 作者同意取消旧短复数可接受变体；新写作只用完整 `-té+复数格尾`。作者不批准 `làng` 历史读音例外：六条 `#2102–2107` 按规则重化（`à=/a/、n+g=/ŋɡ/、g=/ɡ/、非重读e=/ə/`），撤销例外登记并加入测试。试听类候选按作者“等先听听再说”暂缓，仍标待试听。
- 作者第二轮《强制复数的适用范围》纳入正式规范：数量决定可数名词的数，句法决定格；仅整个数值恰为1用单数，0、2、3、10、21等其余用完整复数；形容词只标格不标数；零三义、特殊量词、度量集合、分数小数、序数不触发复数。规则源加 `quantity_system`，核心加 `number_agreement`、`quantified_noun` 及测试。具体量词/分数词形未有作者词项依据者不造，标待词典人工审定。
- 作者第二轮《词典人工证据不足的问题》《最终建议》纳入正式规范：逐义项配价（新增 daph、ven、sci、est 明示；dormir、vid 保留）、固定搭配六项、词源 A/B/C/D/U 证据等级、重音五级证据顺序、义项十六字段。每条词典新增 `senses`（`ueguden-sense-v1`），未知值一律“待审定”；仅六个作者明示动词有配价，其余不编造。
- 同步版本元数据、规则源、文档与 README；词典 JSON/CSV/MD/HTML 重建（网页 `DICT_REV=39`）；`spec/decisions.csv` 增 D24–D31；`spec/ipa-candidates.csv` 20 条；自动测试 Python 20＋Node 9。状态：复核稿，已按作者指示发布到 GitHub `main`。

## [Ueguden 规范统一版 · 1.0.0-review] 2026-12-19 — 作者复核稿

- 依《维古登语修订方案》建立唯一权威语法与机器规则源；旧 `docs/` 全量冻结到 `archive/docs-v7-pre-unification/`，不再由旧 docx 自动覆盖。
- 重写现行 16 份规范／说明：完整复数强制、唯一动词八槽公式（含 `-dai`）、十二体态同事件表、关系 `ve` 一个共指空位与配价、否定及情态辖域、七步读音流程、`de`／方位／话题规则、独立古体试写规范与 77 个逐格样例。
- 词典 4,344 条保留原序不增删，发稳定 `uid`；`doktrino/projekciilo` 补 `kʰ`；登记 làng 历史词族与 oe 例外；`iter-` 旧 IPA 单列为待试听重定；仅写入提案明示的 `vid`/`dormir` 配价，其余义项/配价/搭配明确标待复核。
- 离线词典、默写器从统一 JSON 重建（`DICT_REV=38`）；旧网页工具、旧教材、旧生成器归档。新增纯 `ipa.js`、显式导出 `gen_ipa.js`、规则内核、迁移工具、古体样例与 `tests/`。
- 语料只做可判定的短复数补全：45 行 61 处；全 1,396 行登记在 `migration/corpus-review.csv`，未宣称完成逐句人工回译或其他旧形迁移。
- 验证：`python tools/validate.py` 错误 0 提示 0；`--corpus` 错 0 提示 1；Python 15 项、Node 9 项测试通过。完整清单与作者裁定项见 `spec/REVIEW.md`。**当前仅本地分支复核稿，未推送远端。**

本文件记录维古登语项目的版本变更。
版本沿革按**语言**（词典版次 + 规范轮次）编排，仓库本身的整理过程另列一节。

---

## [未发布] 2026-12-12 — g 与 /d͡ʒ/ 的拼写统一

- **音值**：`g` 在所有位置统一读 /ɡ/；/d͡ʒ/ 统一写作 `j`。旧版 `ĝ` 退出现行字母表。
- **词形**：词典、教程、规范、现行语料和默写材料中的旧拼写均改为 `j`；音标保持不变。历史词典快照保留。
- **词典**：按新拼写重新分组和编号；两个收敛为同一词形、读音和释义的 `prejudiko` 词目合并，当前共 4344 条。
- **工具**：音标生成器、在线词典、默写器和字母校验同步更新；在线词典缓存号 36 → 37。
- **自检**：词典结构错误 0；语料保留未收录词形提示。

---

## [未发布] 2026-12-12 — 语法功能词换代（与 g/ĝ 拼写统一同日）

> GPT 工作区并入的**功能词重整**；上一则日志只记了拼写，这里补齐。版次不变：`dict_rev = 7`；词条 4344。

- **疑问语气**：`-nya` → **`-ia`**（/i.ja/）；`-nya` 只保留「亲昵小称」义，不再兼作疑问。
- **从句引导**：`ke` → **`ve`**（关系/名词性从句）；`kiam` → **`daia`**；`kár` → **`sær`**；
  `kvankam` → **`abo`**；`sed` 并入 `abo`；`do` / `ol` / `gis` / `tial` 删除。
- **代词**：`kiu` / `kio` → **`tokinia` / `vøia`**；`mem` → **`sina`**；`çi` / `kelka` 删除。
- **否定与构词**：`mal-` / `ne-` → **`va-` / `næ-`**，新增独立否定助词 **`næ`**；`re-` → **`iter-`**。
- **分词**：`-ant-` / `-int-` / `-ont-` → **`-get` / `-çet` / `-tet`**（后缀式形容词标记）。
- **介词**：`en` / `kun` / `pri` 删除（由格后缀承担）；`apud / de / inter / lau / post / sub / super / trans` 等保留。

**旧 → 新 迁移对照**

| 功能 | 旧 | 新 |
| --- | --- | --- |
| 疑问语气 | `-nya` | `-ia` |
| 关系/名词性从句 | `ke` | `ve` |
| 时间从句 | `kiam` | `daia` |
| 原因从句 | `kár` | `sær` |
| 让步从句 | `kvankam` | `abo` |
| 转折 | `sed` | `abo` |
| 疑问代词 | `kiu` / `kio` | `tokinia` / `vøia` |
| 「自己」 | `mem` | `sina` |
| 否定前缀 | `mal-` / `ne-` | `va-` / `næ-`（＋助词 `næ`） |
| 「再次、回」 | `re-` | `iter-` |
| 现在/过去/将来分词 | `-ant-` / `-int-` / `-ont-` | `-get` / `-çet` / `-tet` |
| 介词 | `en` / `kun` / `pri` | 删除（改由格后缀） |
| 其他删除 | `do` / `ol` / `gis` / `tial` / `çi` / `kelka` | — |

- **落地**：词典、规范、语料（小说已有 213 处 `-ia`）、`dictionary.html` / `dictation.html`、`validate.py` 同步。
- **本轮补漏**：`validate.py` 增加功能词白名单（`daia`/`tokinia`/`vøia`… 防与 `-ia` 同尾误判）、移除已删词缀 `en`；
  清理小说 3 处旧 `-nya` 疑问形（`eltenlaiia` / `ricevgeia` / `volgesaiia`）；
  修正《句法规范》§8.3「用 abo 或 abo」为「用 abo」。
- **自检**：`python tools/validate.py` 错误 0；`--corpus` 提示 1（存量未收录词形）。

---

## [未发布] — 下一轮

- [ ] 清理语料中的世界语残留（`tools/validate.py --corpus` 报 68 处，集中在小说篇）
- [ ] 语料层的前置介词改写：规范与教程已统一为后置词（`sovæt en`），小说与书信正文尚未逐句过
- [ ] `tools/validate.py --corpus` 报 1321 个未收录词形（多为屈折形、专名音译与待收新词），逐个判定是否入典
- [ ] 语料其他篇目仍用省形词干（小说 `falçe`、`ridçe`），按本轮裁定统一为 `falaçe`、`ridaçe` 一类

---

## [语言 · 勘误轮] 2026-12-05 — 全面勘误：音标 / 拼写 / 词类 / 逻辑

> 版次不变：词典第七版（`dict_rev = 7`）；词条 **4365 → 4364**（删除与 `pagina` 重复的 `página`）。

- **音标**：`ĉini` `/ˈsi.ni/` → `/ˈtʃi.ni/`（ĉ = /tʃ/）；`swisuphas` `/swiˈsuphas/` → `/swiˈsufas/`（ph = /f/）；
  `matĉa`、`svitĉo` 补全 `ĉ` 的 /tʃ/（`/ˈmatʰtʃa/`、`/ˈsvitʰtʃo/`）。
- **拼写 / 词条**：`doktorina`（教义）→ **`doktrino`**（拉丁 `doctrina`，原词形误含 doktor）；删除重复条目 **`página`**；
  `w`、`x` 两条坏释义改为「半元音 /w/：浊圆唇软腭近音」「固定组合：读 /ks/」。
- **词类**：`çi`/`kio`/`ta`/`kelka` → 代词，`kial`/`kie`/`kiel` → 副词，`devai` → 动词，`prunt-`/`ven` → 词根，
  `hasta-avanc` → 动词，统一到《词法规范》十类；词类分布表重算。
- **词源**：`journalistino`、`tokinin` 的 `-ino/-in` 改注为「世界语借入的阴性标记」，不再与已废亲昵小称 `-ina/-ino` 混淆。
- **逻辑统一**：谓语形容词补主格 `-t`（`belat`/`grandat`/`félat`/`hárat`），落实《词法规范》§4.1「形容词必须与名词同格」；
  改 06 / 08 / 12 三份 docx 共 11 处，总纲与 8 份 md 同步；小说语料另修 1 处。
- **工具链**：`dictionary.html` 内嵌词库重建（`DICT_REV` 33）、`dictation.html`、默写卷、教程 docx/pdf；全仓词条数 4365 → 4364。
- **自检**：`python tools/validate.py` 错误 0 ｜ 提示 0；全仓 `/kʌ/`、`kŭ`（除 trekŭ）、`4365/4366` 残留均为 0。

---

## [语言 · 第十轮] 2026-12-05 — 词缀 -nya（疑问语气与亲昵小称并轨）

> 版次不变：词典第七版（`dict_rev = 7`）；词条 **4366 → 4365**（删 -ina/-ino 两条，增 -nya 一条）。

- **A · 疑问语气 -kŭ → -nya**：疑问语气词缀由 `-kŭ` 改为 `-nya`（读 /nja/），含义从「吗/呢」升级为软化的疑问。
  词缀链位置不变：词根+体态+时态+语态+极性+人称+**语气**+情态。例：`daphgekŭ?` → `daphgenya?`。
- **B · 亲昵小称 -ina/-ino → -nya**：小称统一为一个后缀 `-nya`（男女通用），`Kara-ina → Kara-nya`、`frata-ino → frata-nya`。
- **音系**：《音节结构与重音规则》双辅音首表补「鼻音+半元音 ny /nj/、my /mj/」一行，为 nya 合法化。
- **落地范围**：
  - 规范 6 份 docx（框架 / 词法 / 句法 / 高级语法 / 中文转译 / 自学教程）+ 总纲重建；`15-rewrite-spec-v2` 同步
  - 词典：`-ina`/`-ino` 两条词条并为 `-nya`；词库 4366 → **4365**，全表重排重编号、分部索引与计数重算
  - 语料：小说第二卷 57 处疑问后缀 `-kŭ → -nya`（`trekŭ`「角落」为词根，不动）；`novel_ueguden_data.js`、docx、md 三方同步
  - 工具：`validate.py` 词缀表、`dictionary.html`（内嵌词库 + 语法参考表）、`dictation.html`、`study/` 默写卷
  - 全仓库词条数声明 4366 → 4365

---

## [语言 · 补记] 2026-11-14 — 裁定：词干尾不省略

> 版次不变：词典第七版（`dict_rev = 7`），词条 4366 条。本轮只统一词形口径，不动词库。

- **裁定**：词干尾一律不省略。
  - `-a` 结尾动词接缀时保留词干元音：`fala → falaçe`、`ganta → gantageom`、`rida → ridaçenai`
  - 借词一律保留不定式尾 `-ar/-ir/-er`（与第七轮裁定同）：`ignoser → ignoserta`
- **依据**：语料自身矛盾——小说里 `fala → falçe`、`rida → ridçe`（省 `-a`），却有 `ganta → gantaçe`（不省）；
  作者裁定取「不省略」一路。
- **落地**：`corpus/letters/to-dear-you.md` 与源文档各改 2 处（`ridaçenai`、`ignoserta`），
  翻译说明补记该口径；对应纯文字图与词表同步重生成。
- 词表口径随之修正：`Ignos-ta` 的连字符曾被当成独立词条 `ta`（那/远指），改正后词根 163 → **162**。

---

## [语言 · 第九轮] 2026-11-08 — A/B/C/D 四项落地

> **版次不变**：词典第七版（`dict_rev = 7`），词条 **4366** 条；共改 21 个词形、11 条音标，并全表重排重编号。

- **A（j/ĝ 读 /j/）**：14 词改词形 `j→y`（yaro、yoka、yokosa、yudiker、kayo、kray、loĝeyo、shayn、shayne、sinyoro、voyaĝo、voyo、voyodufur、gayn）；
  gojli、malgojen 保留词形，音标按 /d͡ʒ/ 修正。
- **B（c 读 /s/）**：6 词改用 `ç`：funçiar、mockproçesó、negoçiosa、oçiosa、preçisa、vivaçi。
- **C（笔误）**：nklmdo→nkimdo；shlor、daphabela、daphitá、disendo、ariva、besoinom、dziekiol、filosofii、projekciilo 的音标修正。
- **D（送气口径）**：确认「与位置无关」；02 号 §7 补一句成文说明，第八轮 138 条送气修订维持。
- 词库按 normKey 重排并重编号；A–Z 分部计数/区间重算；docs 与 corpus 引用同步（旧词形 0 残留）。
- 影响：词典三格式、dictionary.html（`DICT_REV` 29→30）、dictation.html、docs/02/08/12/13/14/15、corpus、汉维词典。
- `tools/validate.py` → 错误 0 ｜ 提示 0。

---

## [语言 · 第八轮] 2026-11-01 — 拼写与音标勘误（138 条）

> **版次不变**：仍为**词典第七版**（`dict_rev = 7`），词条 **4366** 条不变；只改音标，不改词形与义项。

- 按《正字法规范》§1 与音系规则修正 138 条音标：
  `k/t` 漏标送气 103 条、`c/p` 误标送气 5 条、ASCII `g`→`ɡ` 15 条、`n`+软腭未同化 9 条、重读音节 `ə`→`e` 2 条。
- 影响：`archive/docx/词典第七版.docx`、`dictionary/ueguden_dict.{json,csv,md}`、
  `tools/dictionary.html`（`DICT_REV` 28 → 29）、`tools/dictation.html`、
  `汉维词典（按中文检索）.docx`（重建）。
- 另有 23 个词的「拼写 ↔ 音标」冲突（17 个 `j/ĝ` 读 /j/、6 个 `c` 读 /s/）与 10 处独立笔误，
  已在 errata 第八轮 §28 列明，等作者确认后单独一轮处理。
- `tools/validate.py` → **错误 0 ｜ 提示 0**。

---

## [语言 · 第七轮] 2026-10-25 — 标准修订（删 1 词 + 统一 3 条规则）

> **版次不变**：仍为**词典第七版**（`dict_rev = 7`）；词条数 **4367 → 4366**。
> `tools/dictionary.html` / `tools/dictation.html` 的缓存重建号 `DICT_REV` 27 → 28。

- **删除词条 `tamen`（副词·然而）**：与 [`docs/15-rewrite-spec-v2.md`](docs/15-rewrite-spec-v2.md) 的禁用清单冲突，
  按作者裁定删词。`sertamen`（比赛）不受影响；全表按词形位置重新编号 1–4366。
  影响：`archive/docx/词典第七版.docx`、`dictionary/ueguden_dict.{json,csv,md}`、
  `README.md`、`dictionary/README.md`、`CONTRIBUTING.md`、`index.html`、`CITATION.cff`、
  `study/README.md`、`tools/dictionary.html`、`tools/dictation.html`、`study/维古登语默写卷（第七版）.docx`。
- **比较基准统一为 `ol`**：`pli + 形容词 + ol`（原 `pli … ke` 作废）。
  依据：词典 `ol` =「比（比较）」+ 语料 13 处 `pli … ol`。影响 `docs/08`、`docs/13`。
- **借词动词变位保留不定式尾 `-ar/-ir/-er`**：`kantar + -çe → kantarçe`、`dormir + -ge → dormirge`；
  派生造词才用去尾词干（`kant- + -er`）。原「变位时脱落」作废。影响 `docs/04`、`docs/13`。
- **`-dai` 定为强调助词**：位于**体态之后、时态之前**，不占极性槽（极性只留零形式 / `-nai`）。
  影响 `docs/00/04/06/11/12/13`。
  `tools/docx2md.py` 全域重新生成，`tools/validate.py` → **错误 0 ｜ 提示 0**。

---

## [语言 · 第七版补录] 2026-09-26 — 新造词补录 17 条

> **版次不变**：仍为**词典第七版**（`dict_rev = 7`）。
> `tools/dictionary.html` 与 `tools/dictation.html` 里的 `DICT_REV` 是**缓存重建号**（与版次无关），26 → 27。

> **2026-09-30 补记：应用实例《告别信》已撤下。**
> 本轮原本连同应用实例《告别信》（`corpus/letters/farewell-letter.md` + 源文档 `archive/docx/告别信.docx`）
> 一起提交；应作者要求，该实例已从仓库移除——两处文件 `git rm`，`tools/manifest.json` 登记与
> `corpus/README.md` 目录表同步删行，`dictionary/README.md` 的来源表述改为「通用新造词」。
> 当时为它补录的 17 条词属通用词汇（头发、骨头、俄语、玉桂狗…），予以保留，词典仍为 **4367** 条。
> 语料扫描随之变化：未收录词形 1251 → **1199** 个（撤下的译文贡献了其中 52 个）。
> ⚠️ 本次只删最新版本，**提交历史里仍留有该实例的完整内容**。

**词典（第七版补录，DICT_REV 不变）**

- 新增 17 条词目，**4350 → 4367** 条（按词形局部字母序插入，插入点之后全表重新编号）：

  | # | 词形 | 音标 | 词类 | 释义 | 词源 |
  | ---: | --- | --- | --- | --- | --- |
  | 621 | demet | /dəˈmetʰ/ | 动词 | 摘下，取下 | 拉丁语「demittere」 |
  | 1311 | gorgo | /ˈɡoɹ.ɡo/ | 名词 | 喉咙 | 法语「gorge」 |
  | 1407 | haro | /ˈha.ʁo/ | 名词 | 头发 | 德语「Haar」 |
  | 1408 | harofalo | /ha.ˈʁo.fa.lo/ | 名词 | 脱发 | 「haro」+「falo」 |
  | 1552 | imbis | /imˈbis/ | 名词 | 零食，小吃 | 德语「Imbiss」 |
  | 1683 | kalcio | /ˈkal.ki.o/ | 名词 | 钙 | 拉丁语「calcium」 |
  | 2090 | kvalifiko | /kʰvaˈli.fi.kʰo/ | 名词 | 资格 | 拉丁语「qualificatio」 |
  | 2184 | ligno | /ˈliɡ.no/ | 名词 | 木头 | 拉丁语「lignum」 |
  | 2764 | omnidien | /omˈni.di.ən/ | 副词 | 每天 | 「omni」+「dien」 |
  | 2821 | osto | /ˈos.tʰo/ | 名词 | 骨头 | 希腊语「ὀστέον」 |
  | 3143 | proprat | /ˈprop.ratʰ/ | 形容词 | 自己的 | 拉丁语「proprius」 |
  | 3377 | Rusia | /ˈʁu.si.a/ | 名词 | 俄罗斯 | 拉丁语「Russia」 |
  | 3378 | Rusialingovo | /ʁu.si.aˈliŋ.ɡo.vo/ | 名词 | 俄语 | 「Rusia」+「lingovo」 |
  | 3534 | shampuo | /ˈʃam.pu.o/ | 名词 | 洗发水 | 英语「shampoo」 |
  | 3612 | Sinamorol | /siˈna.mo.ʁol/ | 名词 | 玉桂狗（三丽鸥角色） | 「Cinnamoroll」拉丁化转写 |
  | 3806 | suspenderil | /susˈpen.də.ʁil/ | 名词 | 挂件（悬挂之物） | 「suspender」+「-il」 |
  | 4351 | zinko | /ˈziŋ.kʰo/ | 名词 | 锌 | 德语「Zink」 |

- 音标按《音节结构与重音规则》2.1.1/2.1.2 重算：重音落倒数第二音节，该音节为轻音节则前移至倒数第三；
  非重读 `e` 写 /ə/，重读 `e` 写 /e/；词尾浊塞音清化属口语实现层，音位转写不标注
- 词类分布随之变动：名词 2709 → 2723、动词 765 → 766、形容词 516 → 517、副词 226 → 227

**仓库声明同步**

- `README.md`（徽章 / 词汇量 / 词汇标准 / 统计口径 / English）、`index.html`、`CITATION.cff`、
  `CONTRIBUTING.md`、`dictionary/README.md`（含词类分布表）、`study/README.md` 全部改为 4367
- `dictionary/ueguden_dict.{md,csv,json}` 由 `tools/build_dict.py` 自 `archive/docx/词典第七版.docx` 重新生成
- `archive/docx/词典第七版.docx` 刷新为当前源文档（词形按 normKey 排序、`æ` 归入 A 段、26 个字母分段行
  的「N 词 · XXXX – YYYY」已同步重算）
- `tools/dictionary.html` 内嵌词库 4350 → 4367，`DICT_REV` 26 → 27；
  `tools/dictation.html` 与 `study/维古登语默写卷（第七版）.docx` 由 `tools/build_dictation.py --all` 重新生成
  （卷面 4367 题 + 答案 4367 条）

**工具**

- `tools/validate.py` 的语料分词字符集与《正字法规范》字母表（`WORD_CHARS`）对齐，补入钝音符 `à ò`——
  此前 `lotgàlo` 被切成 `lotg`+`lo`，凭空多报约 200 个假阳性「未收录词形」
- `tools/validate.py --corpus` 的结果：世界语残留 73 → 68 处；未收录词形 1378 → 1199 个
  （分词口径修正后为 1251，2026-09-30 撤下《告别信》译文再减 52）

**终验**

- `python tools/validate.py`：错误 **0** ｜ 提示 **0**
- `python tools/validate.py --corpus`：错误 **0** ｜ 提示 **2**（世界语残留 68 处 · 未收录词形 1199 个）
- `node --check` 内嵌 JS：`tools/dictionary.html` 通过 ｜ 两份 HTML 结构校验（`<html>`/`<script>` 各 1 份、
  RAW 4367 行、无坏行）通过

---

## [语言 · 第六轮] 2026-09-19 — 增补词目 + 规范层清尾

> 备份：改动前的 `.docx` 与生成物均在 git 历史中（本轮起以版本库为唯一回退手段）

**词典（DICT_REV 6 → 7，词典第七版）**

- 新增 3 条词目，**4347 → 4350** 条：
  | # | 词形 | 音标 | 词类 | 释义 |
  | ---: | --- | --- | --- | --- |
  | 47 | ajíwiquce | /a.d͡ʒiː.wi.ˈku.ke/ | 名词 | 相濡以沫的青梅竹马 |
  | 618 | didni | /ˈdid.ni/ | 名词 | 扭曲；《星空夜》 |
  | 1498 | jinpesilua | /d͡ʒin.pe.ˈsi.lu.a/ | 形容词 | 口误的，说错了的 |
- 两条新词按音系微调拼写（原稿 `ajíwyquce` / `jinpsilua`）：
  `wy` = /wj/ 不在允许首辅音丛表内 → 写作 `wí`；`ps` 属借词专用组合 → 插 `e` 断开（同 `pkela→pekela`、`pneuma→peneuma` 的旧例）
- **词类写法统一为全称**：`名`→`名词`、`动`→`动词`、`形`→`形容词`、`副`→`副词`、`介`→`介词`，
  以及 `代`/`连`/`数`/`前` 与全部复合标注（`名/形`→`名词/形容词` 等），共改 **3609 行**；
  `validate.py` 的 `POS_MIXED` 提示随之清零（检查保留为回归防线）
- 新词按词形局部字母序插入（非追加），插入点之后全表重新编号 1–4350
- 源文档另存为 `archive/docx/词典第七版.docx`；第六版保留为历史快照，并生成
  `dictionary/archive/dict-v6.md`（manifest 已登记）
- 源文档头部「以《词典第六版》为准 · 共 3963 词目」→「以《词典第七版》为准 · 共 4350 词目」
- `tools/build_dict.py` 的 `DICT_REV` 6 → 7，默认源文档改为《词典第七版》
- `tools/dictionary.html` 内嵌词库同步 4350 条与全称词类，`DICT_REV`（缓存重建号）24 → 26

**规范层修复（docx 源文档就地改 + 重新生成 md）**

- 清除残留世界语 `kaj` 3 处：`08-advanced-grammar`「Fíexen kaj kantar!」→「Fíexen **æ** kantar!」、
  `12-tutorial`「Salút, kaj græses!」→「Salút, **æ** græses!」、总纲随源文档同步
- 废止表述「c 只出现在非音节首」清尾：《框架》《自学教程》的字母表/条件变体表 → 「c /k/（任何位置）」，
  与第四轮裁决、《核心音素》《高级语法》一致（教程表内 `ç` 与 `c` 两行按新规则重写）
- 后置词体例清尾：《高级语法》2.5 / 3.4 与《自学教程》两处 `en tabloæt` → `tabloæt en`
- 《高级语法》2.5 例句主语 `Makanan`（非词典词）→ `liman`（食物）
- 词表引用统一：《词法规范》《句法规范》《高级语法》《自学教程》共 4 处「第五版词典」→「第七版」

**仓库声明同步**

- `README.md`（徽章 / 词汇量 / 词汇标准 / 版本沿革 / 勘误状态 / English）、`index.html`、
  `CITATION.cff`、`CONTRIBUTING.md`、`tools/README.md`、`.github/workflows/validate.yml` 全部改为 4350 / 第七版
- README 中「3963 词目」的已知不一致条目改为「统计口径已统一」（源文档头部已改写）
- `tools/README.md` 补充说明：`dict_rev`（词典版次）与 `DICT_REV`（缓存重建号）是两套编号

**终验**

- `python tools/validate.py --corpus`：错误 **0** ｜ 提示 **2**（语料世界语残留 73 处 · 未收录词形 1378 个）——
  词类两套写法的提示已随本轮统一清零
- CI 一致性复算：由源文档重新生成的词典与提交的 `ueguden_dict.json` 词形、词类序列完全一致
- 文档一致性：`docx2md` 与 `build_master` 重新生成的 md 与源文档逐行一致（仅 `converted` 日期变化）
- 在线词典：`node --check` 校验内嵌脚本通过

---

## [学习工具] 2026-09-19 — 默写版（网页默写器 + 可打印默写卷）

- **`tools/dictation.html`**：单文件离线默写器——看汉语释义默写词形，支持首字母/词类筛选、
  题量（10–全部）与顺序（随机/顺序）、三档提示（不给 / 音标 / 首字母与词长）、
  变音符号一键键盘、即时判分（只有符号写错会单独提示）、错词本（本机存储、答对自动移出）、
  重做错词、打印本卷。与 `dictionary.html` 同为单文件、无网络请求
- **`tools/build_dictation.py`**：默写材料生成器（`--html` / `--docx` / `--all`，
  另支持 `--limit --seed --letters --pos --hint --no-answers`）
- **`study/维古登语默写卷（第七版）.docx`**：4350 题卷面（按 27 个字母分节，
  列为 `# ｜ 汉语释义 ｜ 词类 ｜ 默写`）+ 卷末 4350 条答案册，A4 约 210 页；用法见 `study/README.md`
- **实机验证**（Edge，file:// 打开）：抽题 → 答错显示 ✗ 与正解 → 看答案记入错词本 →
  回车推进 → 答对显示 ✓ → 结算页 100% 且错词本清零；错词本跨刷新保留
- 自测中修掉两个 bug：① 作答后输入框被设为 `disabled`，回车无法进下一题 → 改 `readOnly`；
  ② 输入框回车与文档级回车双触发，答对时反馈被跳过 → 输入框处理器加 `stopPropagation`
- 词典数据未变动（仍 4350 条 / `DICT_REV = 7`）；两份材料都由 JSON 生成，改词后重跑即可

---

## [仓库整理] 2026-09-12

把散落在 Word 文档中的语言材料整理为可协作、可版本化的仓库。
同日稍后完成首次上线与结构修复，见下一节。

**新增**

- `README.md` 中英双语门面；`CONTRIBUTING.md` / `CHANGELOG.md` / `CITATION.cff` / `CODE_OF_CONDUCT.md`
- `LICENSE`（CC BY-SA 4.0，文档/词典/语料）+ `LICENSE-MIT`（代码）
- `.gitignore`、`.github/workflows/validate.yml`（CI 自检）

**文档**

- 24 份 `.docx` + 2 份既有 Markdown 全部转为 Markdown，落位 `docs/`（16 份）与 `corpus/`（5 份）
- 每份文件带 YAML front matter，记录源文档与转换日期
- 原 Word 文档完整保留于 `archive/docx/`，供 Release 附件与逐字比对

**词典**

- `dictionary/ueguden_dict.md` / `.csv` / `.json` 三格式同源生成
- **第六版确定 4347 条词目**（含音标、词类、释义、词源四字段齐全，无重复词条）
- 初版至第五版（修订）全部转为 Markdown 存档于 `dictionary/archive/`

**工具**

- `tools/docx2md.py` 通用 docx→Markdown 转换器（标题层级 / 表格 / 合并单元格 / 加粗）
- `tools/build_dict.py` 词典三格式生成器
- `tools/validate.py` 仓库自检（结构、重复词、音标、词形、表格、README 声明一致性）
- `tools/assemble.py` 归置脚本；`tools/manifest.json` 转换清单

**修正**

- `勘误记录 20260905.md` 第十二节表格中的裸 `|` 已转义（修复 Markdown 表格错行）
- `12-tutorial.md` 数词表表头补齐至 17 列（修复转换期列数跳变）

---

## [首次上线与结构修复] 2026-09-12

仓库 `Zil-laprincesse/Ueguden` 建立。首次上传时各子目录被**逐个压平上传**，
并各自生成同名分支（`archive`、`corpus`、`dictionary`、`docs`、`docx`、`github`、
`letters`、`notes`、`novel`、`poems`、`tools`、`workflows` 等 13 条），
`main` 只剩一堆散文件，所有嵌套路径（如 `docs/12-tutorial.md`）返回 404。

**修复**

- 完整目录树一次性推送到 `main`：85 个文件，`docs/` `dictionary/` `corpus/` `tools/` `archive/` `.github/` 各归其位
- 删除 13 条临时分支。删除前逐条比对 blob 哈希，确认内容均已含于 `main`；
  仅两份**只存在于分支**的文件抽出保留至 `archive/github-init/`，无内容丢失
- 许可证关系留痕：建仓时选择的 CC0 1.0 原件存入 `archive/github-init/LICENSE-CC0-1.0.txt`；
  仓库维持双许可（文档/词典/语料 CC BY-SA 4.0，代码 MIT），CC0 不再作为仓库许可证生效
- `fix(ci)`：`tools/validate.py` 原先在「仅有提示」时返回退出码 `2`，
  被 GitHub Actions 判为失败（工作流 `validate` 显示 failing）。
  现改为只有**错误**才返回非零，严格模式改用 `--strict`
- 修复后：`validate` 工作流 passing；`docs/12-tutorial.md`、`dictionary/archive/dict-v4-revised.md`
  等此前 404 的链接全部 200

**教训（写进 CONTRIBUTING 之外的备忘）**

用 GitHub 网页端上传**整个仓库**时，不要一个文件夹一个文件夹地拖——
浏览器上传会拍平目录，并且默认往新分支提交。
正确做法是本地 `git clone` → 放入目录 → `git add/commit/push`，
或者把文件夹**自身**（而不是它的内容）拖进去并确认提交到 `main`。

---

## [语言 · 第五轮] 2026-09-05 — 全量勘误

要点如下：

- 清除旧拼写：`khav → hav/havi`、`skribar → kribar`、`stranga → tranga`、`fenestr → fenester`、`ŝuo → shuo`
- `ʌ` 字母废弃，统一写作 `ŭ`（音值仍为 `/ʌ/`）
- 音标内的钝音符 `à / ò` 全部改为标准 IPA 重音符 `ˈ`
- 扩展辅音 `ç ĉ ĝ` 纳入正式字母表
- 词典：`ueguden_dict.docx`（后改名 `dict_ueguden.docx`）同步修正
- `Dictionary.html`：合并早期双份副本、补回 `</html>`、`DICT_REV` 15 → 18

## [语言 · 第四轮] 2026-08-30 — 小说重写

- 确立《小说重写规范 v2.0》：SOV 语序、无冠词、格后缀、形容词变格、动词词缀链
- 《阈界·永夜之狂澜》第二卷第一、二章重写

## [语言 · 第三轮] 2026-08-29 — 词典与诗歌体

- 词典第五版（修订）：拼写与音标系统更新，补充词源
- 诗歌体（古 Ueguden）42 位变格表 + 21 位变位表确定

## [语言 · 第二轮] 2026-08

- 词典第四版（修订）：基于第一版词汇、第二版拼写与音标系统
- 句法规范、词法规范、体态表成型

## [语言 · 初版] 2026-07

- 词典初版、第二版、第三版
- 框架、核心音素与字母系统、正字法规范、音节结构与重音规则

---

## 当前版本号规则

自 Ueguden 1.0.0 起，语言规范与仓库正式版本使用 `MAJOR.MINOR.PATCH`，Git 标签使用 `vMAJOR.MINOR.PATCH`。递增条件、预发布标识和发布检查见 [`VERSIONING.md`](VERSIONING.md)。本文件前文的历史版本记录保留当时口径，不覆盖当前规则。

`dict_rev = 7` 是词典来源基线，网页 `DICT_REV = 43` 是缓存重建号；二者都不代替正式版本号。GitHub Release 以仓库标签为准，并列出词头数、义项数、含动词义词头数和本版变更摘要。只有从当前正式源重新生成并校验的文件才作为附件发布。
