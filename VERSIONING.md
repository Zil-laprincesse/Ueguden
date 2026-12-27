# 版本号规则

本仓库从 Ueguden 1.0.0 起使用语义化版本号。正式版本采用 MAJOR.MINOR.PATCH，Git 标签采用 vMAJOR.MINOR.PATCH。首个正式版本为 1.0.0。

| 版本位 | 递增条件 | 示例 |
| --- | --- | --- |
| MAJOR | 正字法、词法或句法出现不兼容变更，既有合规文本需要迁移 | 1.0.0 → 2.0.0 |
| MINOR | 增加兼容的新语法能力、新词缀或正式词汇，既有合规文本继续有效 | 1.0.0 → 1.1.0 |
| PATCH | 修复拼写、词典数据、文档或工具问题，不改变规则和词义 | 1.0.0 → 1.0.1 |

尚未发布的候选版本可依次使用 alpha、beta 和 rc 预发布标识，例如 1.1.0-rc.1。正式发布时移除预发布标识。已经发布的版本号和 Git 标签不得复用或改写。

## 版本号的权威来源

Git 标签与 GitHub Release 表示仓库发布版本。`spec/ueguden-v1.json` 的 `version` 表示语言规范版本。纯文档、网站、工具或词典数据勘误可以递增仓库 PATCH 版本而不改语言规则版本；新增兼容语言能力时 MINOR 版本同步更新；不兼容规则变更时 MAJOR 版本同步更新。README 中明确标出的规范版本和 `spec` 字段保持一致，CITATION.cff 与 CHANGELOG 记录仓库 Release 版本。`spec` 中的 `id` 是稳定机器标识，版本迭代时不变。

词典字段 dict_rev=7 表示来源于第七版词典的历史基线，不表示本仓库当前发布版本。当前发布数据另以 dictionary_revision=ueguden-1.0.0 标识。网页的 DICT_REV 只用于离线缓存更新，不代替语言版本号或词典来源编号。

## 正式发布检查

每次发布须更新 CHANGELOG.md、CITATION.cff 与正式日期，检查版本号和词典规模一致，并通过以下命令：

```powershell
python tools/validate.py --strict
python -m unittest discover -s tests
node tests/test_ipa.js
```
