# 贡献指南

> 本文件说明如何参与 sopbook 的贡献，适用于外部贡献者与首次参与者。

## 参与方式

| 方式 | 适用场景 | 入口 |
| --- | --- | --- |
| 议题讨论 | 某条规范字段有歧义、缺字段，或检查器判定有误 | <https://github.com/ntars/sopbook/issues> |
| 文档改进 | 规范正文、模板、示例的修正与补充 | 直接提交 PR |
| 新增语种 | 按基准语种补齐 69 篇并过 `xcheck` | 见下方流程，先开议题对齐 |
| 代码贡献 | CLI（`cli/`）与 MCP 服务（`mcp/`）的缺陷修复 | 见下方流程 |
| 问题反馈 | 门禁误报、CLI 报错、语言适配异常 | <https://github.com/ntars/sopbook/issues/new> |

不接受的贡献：只改错别字的单点 PR（除非批量）、未经 `xcheck` 验证的翻译、为「让 CI 变绿」而放宽判据、把某一篇规范改写成特定技术栈的专用指南、引入第三方运行时依赖。

## 开发环境搭建

前提：Python 3.8+（无第三方依赖，CLI 与 MCP 只用标准库）。仓库本身不含 `requirements.txt`，`pip install` 不需要执行。

```bash
# 克隆仓库
git clone https://github.com/ntars/sopbook.git
cd sopbook

# 确认标准库可用（不装任何包）
python3 -c "import argparse, json, os, re, shutil, sys, pathlib; print('标准库导入正常')"

# 本地跑全部门禁
python3 cli/sopbook.py check --path . --lang all --include-root
```

预期结果：`check` 末行输出问题计数为 0；若不为 0，先看它列出的文件与行号，不要直接改判据。

## 分支模型

- 从 `main` 切出个人分支，命名格式 `feat/简短描述`、`fix/简短描述`、`docs/简短描述`（例如 `docs/fix-xcheck-index-order`）。
- 每个 PR 只处理一件事：**改规范**与**改检查器**不要混在一个 PR 里，否则无法判断是规范错了还是判据错了。
- 禁止直接向 `main` 提交，须通过 PR 合并。`main` 受保护，CI 全绿才可合入。

## 提交规范

提交信息遵循 Conventional Commits，格式为 `type(scope): subject`。常用类型：`feat`、`fix`、`docs`、`refactor`、`test`、`chore`；`scope` 用 `spec`（`locales/`）、`cli`、`mcp`、`skill`、`expert` 之一。示例：

```text
docs(spec): 修正「文档矩阵」中 CONTRIBUTING 的职责边界表述
fix(cli): has_related 改为结构判定，消除 759 处误报
```

完整规则见 [`提交信息规范`](./locales/zh-CN/提交信息规范.md)。

## PR 要求

提交 PR 前请完成以下自查：

- [ ] 变更范围单一，且有对应议题或说明。
- [ ] 提交信息符合上述格式。
- [ ] 本地执行下方「测试要求」的全部七条命令且全部通过。
- [ ] 改规范时：先改 `locales/zh-CN/` 母版，再同步 `locales/en-US/` 英文版，`xcheck` 无差异。
- [ ] 改判据时：附一条能复现原误报的最小样例，并补回归测试。
- [ ] 文档随代码同步更新（`README.md` 与 `README.zh-CN.md` 两版章节标题须一一对应）。
- [ ] 未引入密钥、私钥或敏感信息。
- [ ] 描述中说明变更内容、原因与验证方式。

## 测试要求

| 检查项 | 命令 | 通过标准 |
| --- | --- | --- |
| 结构检查 | `python3 cli/sopbook.py check --path . --lang all --include-root` | 断链 0、孤岛 0、围栏 0 缺语言、索引计数一致、根级文档无断链 |
| 索引覆盖 | `python3 cli/sopbook.py filenames --path .` | 索引与目录文件互相覆盖，无缺失或未收录 |
| 跨语种结构一致性 | `python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all` | 无差异输出 |
| 术语矩阵自洽 | `python3 cli/sopbook.py termcheck --path . --lang all` | 无违规用词 |
| 修复预览 | `python3 cli/sopbook.py optimize --path . --lang all` | 末行「计划修复：0」 |
| CLI 单元测试 | `python3 -m unittest discover -s cli -p 'test_*.py' -v` | 全部 `ok`（34 项） |
| MCP 单元测试 | `python3 -m unittest discover -s mcp -p 'test_*.py' -v` | 全部 `ok` |

覆盖率门槛：本项目不设行覆盖率门槛（零依赖、纯标准库），但**每条检查判据必须有对应测试**，新增判据未附测试的 PR 不予合入。

## 行为准则

参与本项目即表示同意遵守 [行为准则](./CODE_OF_CONDUCT.md)。技术争论可以尖锐，人身攻击不行。

## Issue 规范

- 提问前先检索已有议题，避免重复。
- 缺陷报告须包含：Python 版本与操作系统、执行的完整命令、预期结果、实际结果、错误日志（`check` / `xcheck` 的原文输出）。
- 规范争议须指出具体篇目与章节号，并说明「现有表述会让人怎么误读」，不要只写「这条不对」。
- 功能建议须说明使用场景与不采用时的替代方案。

## 许可证声明

贡献内容默认遵循 MIT 许可证（`MIT`），全文见 [LICENSE](./LICENSE)。提交即表示你有权以该许可证授权你的贡献。

## 相关文件

- 本仓库对外说明：[`README.md`](./README.md)、[`README.zh-CN.md`](./README.zh-CN.md)
- 安全漏洞上报：[`SECURITY.md`](./SECURITY.md)
- 社区行为准则：[`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
- 第三方与素材声明：[`THIRD-PARTY.md`](./THIRD-PARTY.md)
- 贡献流程的规则依据：[`locales/zh-CN/贡献指南规范.md`](./locales/zh-CN/贡献指南规范.md)
- 分支与提交细节：[`locales/zh-CN/Git工作流与分支规范.md`](./locales/zh-CN/Git工作流与分支规范.md)、[`locales/zh-CN/提交信息规范.md`](./locales/zh-CN/提交信息规范.md)