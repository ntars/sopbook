# sopbook（工程 SOP 手册）

[English](./README.md) | **简体中文**

**一套与技术栈无关的工程 SOP 手册：从立项、需求、架构、开发、测试、部署到运维迭代，68 篇 SOP 分门别类、按需查阅，提供简体中文与英文两套。附带零依赖 CLI、MCP 服务器、Skill 与专家包四种程序化接入方式。它是一份可裁剪的作业手册，不是唯一标准——每个团队可以按自己的情况取舍、改写。**

> **仓库描述 / Description**
>
> `An engineering SOP handbook: 68 lifecycle SOPs in Chinese and English, with a zero-dependency CLI, MCP server and Skill. | 工程 SOP 手册：68 篇 SOP 讲清「项目如何做完」，中英双语，附零依赖 CLI、MCP 服务器与 Skill。`
>
> **话题标签 / Topics**（20 个，仅英文）
>
> `ai-agents`、`ai-coding`、`cli`、`code-review`、`documentation`、`engineering-standards`、`github`、`markdown`、`mcp`、`mcp-server`、`multilingual`、`open-source`、`project-management`、`python`、`readme`、`sdlc`、`software-development`、`sop`、`specification`、`templates`

![CI](https://github.com/ntars/sopbook/actions/workflows/ci.yml/badge.svg)
![状态](https://img.shields.io/badge/status-中英双语已交付-brightgreen?style=flat-square)
![许可证](https://img.shields.io/badge/许可证-MIT-blue?style=flat-square)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

> **当前状态（必须读）**：版本固定 `1.0.0`（持续维护手册，不发版、不打 tag；变更按日期记录）。
>
> | 项 | 实测值 |
> |---|---|
> | 语言版本 | **2**（简体中文、英文），每种 68 篇规范 + 1 个索引页 = 69 个 `.md` |
> | 规范文档总量 | **138** 个 `.md`（2 × 69），**15563** 行 |
> | 代码 | `cli/` + `mcp/` 共 **2128** 行 Python，**零第三方依赖** |
> | 结构校验 | `check --lang all --include-root` → **145 文档 / 0 问题**（138 规范 + 7 根级文档） |
> | 索引覆盖 | `filenames` → **0 问题** |
> | 测试 | `cli` 35 项 + `mcp` 10 项，共 **45 项通过** |
> | 跨语种一致性 | `xcheck` → **69 篇目 / 0 问题** |
> | 术语矩阵 | `termcheck` → **0 问题** |
> | 自动修复余量 | `optimize` → **计划修复 0** |
> | CI | 4 个 Python 版本（3.8 / 3.10 / 3.12 / 3.13）全绿 |
>
> **本仓库是这套规范集的第一个实现案例**：本 README 与 `locales/`、`cli/`、`mcp/`、`skill/`、`expert/` 下的全部文档均按本规范集编写，并通过其结构校验。

---

## 一、项目名称与定位

**是什么**：一套**关于「项目如何做完」的书面规范**，不是一个框架，不是一组代码模板，也不是一个代码检查器。它把软件项目的全生命周期切成 68 个可独立查阅的规范条目，每条讲清「这一环要产出什么、字段有哪些、填错的典型样子是什么」。

| 维度 | 定位 |
|---|---|
| **对象** | 软件项目的工程过程本身：立项、需求、架构、开发、测试、部署、运维、迭代 |
| **形态** | 68 篇独立 Markdown，按七大域导航，按需取用，不要求通读 |
| **技术栈** | **无关**。不假设任何语言、框架、部署形态 |
| **不产出** | 不生成代码，不替代团队决策，不构成法律意见 |
| **附加** | 零依赖 CLI + MCP 服务器 + Skill + 专家包，四种程序化接入方式 |

**一句话定位**：一份可以直接拿来当「团队作业指导书」用的规范集，同时自己就是这套规范的合格样本。

**当前版本**：`1.0.0`（固定不发版，变更按日期记入 [`CHANGELOG.md`](./CHANGELOG.md)）｜**维护状态**：活跃，中英双语｜**默认分支**：`main`｜**许可**：MIT

### 1.1 名字

`sopbook` = SOP（Standard Operating Procedure，标准作业程序）+ book，指「一套作业手册」。

之所以叫 SOP 而不叫「规范」：每个团队的规范不一样，这里收录的是一套可参考、可裁剪的作业手册，不是唯一正确答案；团队应按自己的规模、技术栈和流程取舍、改写。

同一个词也是命令行入口（`cli/sopbook.py`）、MCP 服务器（`sopbook-mcp`）、Skill（`sopbook-optimize`）与专家包（`sopbook-docs-optimizer`）的共同前缀。

### 1.2 语言版本

| 语言 | 代码 | 状态 | 入口 |
|---|---|---|---|
| 简体中文 | zh-CN | 完整（69 篇，母版） | [打开](./locales/zh-CN/README.md) |
| English | en-US | 完整（69 篇） | [打开](./locales/en-US/README.md) |

新增一种语言只需新建语言目录并按同一套规范翻译，**不改任何现有语言的文件**——这也是 `xcheck` 能把两套正文当作结构指纹逐一比对的前提。

---

## 二、项目简介

### 2.1 背景

一个项目「做不完」很少是因为写不出代码。更常见的原因在过程里：

- 立项时没人写清「不做什么」，做到一半范围失控
- README 写了三大段技术亮点，却没有一行「怎么装、怎么跑」
- 提交信息是 `update`、`fix bug`，三个月后没人知道改了什么
- LICENSE 与 THIRD-PARTY.md 缺失或矛盾，开源合规审查卡住发布
- 出事故时没有回滚步骤，只能现场判断

这些问题有共同点：**它们都不是技术难题，而是「有没有一份写清楚的规范」的问题。** 而现成的答案通常是「去看某个大厂的开源规范」——那是一份针对特定组织、特定技术栈、特定规模的文档，直接套用会水土不服。

### 2.2 要解决的问题

| 问题 | 常见现状 | 本规范集的做法 |
|---|---|---|
| 规范散落各处 | 一部分在 wiki，一部分在某人的笔记里 | 68 篇独立文件，统一命名、统一结构、统一索引 |
| 规范太长读不完 | 一份几百页的手册 | 一文件一职责，按需查阅，单篇一般 100 行内 |
| 规范与技术栈耦合 | 「用 Maven 时这样做」 | 与语言、框架无关，只谈过程与产出物 |
| 规范无法被程序读取 | 只有自然语言段落 | 稳定文件名 + 语言码路径 + 机器可读元数据规范 |
| 规范自己不合规 | 写规范却不遵守规范 | **本仓库自身通过全部结构校验**（0 问题） |

### 2.3 与相近事物的区别

| 不是 | 区别 |
|---|---|
| 不是 awesome-list | 每篇有字段定义、填写说明与完整示例，不是链接清单 |
| 不是脚手架 / 模板仓库 | 只有少数可复制模板，主体是规范文本 |
| 不是 linter | CLI 检查的是**文档结构**（断链、孤岛、围栏、索引计数），不是代码风格 |
| 不是合规认证 | 参考开源合规要求，但不构成法律意见 |

---

## 三、核心功能

### 3.1 规范集本体

| 域 | 篇数 | 覆盖内容 |
|---|---|---|
| 一、总纲与治理 | 10 | 生命周期映射、规范选用指南、角色职责、执行流程、硬规则、禁止事项、术语表、贡献指南、行为准则、免责声明 |
| 二、规划与立项 | 3 | 立项与需求、路线图、信息采集与模板 |
| 三、命名与文档 | 21 | 项目命名、文档矩阵、README 七篇（章节 / 模板 / 调研 / 视觉 / 徽章 / 分类适配 / 元数据）、写作规范、多语言、特性写法、变更日志、API 文档、Issue 与 PR 模板，以及四类可复制模板 |
| 四、开发与工程 | 12 | 代码风格、Git 工作流、提交信息、代码审查、测试、依赖管理、架构设计、API 设计、数据库设计、CI 工作流、代码所有权、可访问性 |
| 五、质量与合规 | 9 | 审核维度、质量门禁、质量度量、开源合规、THIRD-PARTY.md、LICENSE、安全与隐私、审核报告格式、需求追踪矩阵 |
| 六、发布与运维 | 10 | 推送与发布、版本管理、部署与回滚、可观测性、事故响应、开源推广、迁移指南、故障排查、迭代回顾、存量项目对齐检查 |
| 七、AI 与机器适配 | 4 | 机器可读元数据、Skill 编写、MCP 工具、Agent 调用与提示词 |
| **合计** | **68**（另加 `README.md` 索引页，共 69 个文件） | |

### 3.2 四种程序化接入

| 接入方式 | 位置 | 能力 |
|---|---|---|
| **命令行** | [`cli/sopbook.py`](./cli/sopbook.py) | `check` / `optimize` / `list` / `spec` / `status` / `xcheck` / `termcheck` / `filenames` / `package` 九个子命令 |
| **MCP 服务器** | [`mcp/server.py`](./mcp/server.py) | stdio JSON-RPC 2.0，七个工具，可直接注册到任意 MCP 客户端 |
| **WorkBuddy Skill** | [`skill/SKILL.md`](./skill/SKILL.md) | 一键优化文档规范，已打包为 [`dist/sopbook-optimize.zip`](./dist/sopbook-optimize.zip) |
| **WorkBuddy 专家包** | [`expert/`](./expert/) | 对话式检查与修复，含头像与快速提示词 |

### 3.3 可复制模板（9 份）

| 模板 | 用途 | 配套规范 |
|---|---|---|
| [README标准模板](./locales/zh-CN/README标准模板.md) | 覆盖 20 章的项目首页 | README章节规范 |
| [免责声明模板](./locales/zh-CN/免责声明模板.md) | 界定责任边界与不担保条款 | 免责声明 |
| [贡献指南模板](./locales/zh-CN/贡献指南模板.md) | 外部贡献者的参与流程 | 贡献指南规范 |
| [行为准则模板](./locales/zh-CN/行为准则模板.md) | 社区行为准则与处置机制 | 行为准则规范 |
| [SECURITY模板](./locales/zh-CN/SECURITY模板.md) | 漏洞上报渠道与响应时限 | 安全与隐私规范 |
| [信息采集与模板](./locales/zh-CN/信息采集与模板.md) | 立项前一次性采集字段与待确认事项 | 项目立项与需求规范 |
| [审核报告格式](./locales/zh-CN/审核报告格式.md) | 推送前逐维度证据与放行结论 | 质量门禁 |
| [迁移指南规范](./locales/zh-CN/迁移指南规范.md) | 破坏性变更的分版本迁移步骤 | 变更日志规范 |
| [Issue与PR模板规范](./locales/zh-CN/Issue与PR模板规范.md) | 结构化 Issue 表单与 PR 自查清单 | 贡献指南规范 |

---

## 四、核心特性

### 4.1 一文件一职责

**价值**：需要哪条规范就去读那一篇，不必为一句话翻三百页。

**实现方式**：`locales/<lang>/` 下每个 `.md` 独立对应一条规范，文件名即规范名（如 `提交信息规范.md`）。每篇开头有一段 `>` 引出的「本文件解决什么问题」，声明唯一职责；末尾有「相关文件」列出上下游。`check` 子命令校验这两项是否齐备。

**差异化**：对比《Google 工程实践文档》（单页长文，靠锚点跳转）与各类「开发手册」（按章节线性组织，必须顺读）。本仓库把粒度切到「一条规范 = 一个文件」，代价是文件数多（68 篇 × 2 语言 = 136 个），收益是任何一条都能被单独引用、单独翻译、单独校验。

**证据**：`python3 cli/sopbook.py check --path . --lang all` → `文档数：138，问题数：0`。

### 4.2 结构可机器校验，CI 阻断

**价值**：规范集自己会不会腐化，不靠人盯，靠 CI。

**实现方式**：`cli/checkers.py` 对每个语言目录做六类检查——断链（本地 `.md` 链接指向不存在的文件）、孤岛（非 `README.md` 且无任何入链）、职责句缺失、代码围栏不配对、索引计数不符、占位符未登记；`--include-root` 额外检查根级 `.md` 的断链与未闭合围栏。`.github/workflows/ci.yml` 在 4 个 Python 版本上跑全部检查，任一失败即阻断合入。

**差异化**：多数文档仓库只跑 markdownlint（检查空白、标题层级等排版问题），不检查**语义结构**（这个文件有没有被任何地方引用？索引里写的篇数与实际是否一致？）。本仓库的检查器是自己写的，只依赖标准库，且检查项直接对应「规范集腐化的六种方式」。

**证据**：`cli/checkers.py` 323 行；CI 的 4 个 Python 版本矩阵（3.8 / 3.10 / 3.12 / 3.13）全部通过。

### 4.3 跨语种结构一致性

**价值**：中英两版不会因为翻译而悄悄变形（少一节、多一个代码块、数字不一致）。

**实现方式**：`cli/sopbook.py xcheck --reference zh-CN` 以简体中文为基准，提取每篇的**结构指标**——章号形态（`## 一、` 与 `## 1.` 先归一化）、标题数、代码围栏数、表格数、占位符与数字集合——逐篇比对全部译语种。

**差异化**：翻译项目的常见做法是「靠译者自觉保持结构」，或用 `diff` 比原文（但不同语言的正文必然全不相同，diff 无意义）。本仓库比的是**结构指纹**而非文本，才能在中英两版时仍然可自动校验。

**证据**：`python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all` → `检查篇目：69，问题数：0`。

### 4.4 术语矩阵自洽

**价值**：同一概念在中英两版里不会出现两种译名，也不会在正文里用与矩阵不一致的词。

**实现方式**：`cli/termcheck.py` 校验六类跨语言保留术语（`SemVer`、`ADR`、`CoC`、`CI/CD`、`MCP`、`TBD`）在术语矩阵中的译名是否见于正文，以及登记过词干的变格语言（当前中英双语均无变格，该机制保留以备扩展）词干是否自洽。

**差异化**：常见做法是维护一份「术语对照表」但无人校验它是否被遵循。本仓库把术语表变成**断言**：矩阵里写了什么，正文就必须出现什么。

**证据**：`python3 cli/sopbook.py termcheck --path . --lang all` → `问题数：0`。

### 4.5 零第三方依赖

**价值**：CI 不装任何包，无供应链风险，且 Python 3.8 到 3.13 都能跑。

**实现方式**：`cli/` 与 `mcp/server.py` 只用标准库（`argparse`、`json`、`os`、`re`、`shutil`、`sys`、`pathlib`）。MCP 服务器手写 stdio JSON-RPC 2.0，不引入官方 SDK。CI 里没有 `pip install` 步骤，只有一行 `python -c "import argparse, json, os, re, shutil, sys, pathlib"` 确认标准库可用。

**差异化**：绝大多数 MCP 服务器依赖 `@modelcontextprotocol/sdk`（Node）或 `mcp`（Python），带来依赖树与版本冲突。本仓库的服务器只有 400 行，协议部分手写，换来「clone 下来就能跑」。

**证据**：`find cli mcp -name "*.py" | xargs wc -l` → 2128 行；CI 无 pip install 步骤。

### 4.6 安全边界：路径穿越拦截

**价值**：MCP 工具接受文件名参数，必须有边界，否则一个 `../../etc/passwd` 就能读任意文件。

**实现方式**：`mcp/server.py` 的 `get_spec()` 先用 `os.path.realpath()` 解析符号链接，再与允许的语言目录做前缀比对；非法文件名返回「非法文件名」而非文件内容。CI 里有一条专门的路径穿越测试，断言输出不含 `root:` 且含拒绝信息。

**差异化**：很多本地 MCP 服务器把「参数是文件名」当作可信输入。本仓库把它当不可信输入处理，并在 CI 里持续验证。

**证据**：`.github/workflows/ci.yml` 的「路径穿越应被拒绝」步骤；`CHANGELOG.md` 记为 `P0-#3`。

---

## 五、设计细节与工程取舍

### 5.1 为什么用独立文件而不是一篇长文档

**场景**：68 条规范，若合成一篇会是数千行。

**处理方式**：一文件一职责，`locales/<lang>/` 下平铺。

**原因**：长文档的问题不是长，是**引用不稳定**——`#section-12` 这类锚点会随章节调整失效，而文件名不会。程序化接入（MCP 的 `get_spec`）需要一个稳定标识，文件名恰好就是。代价是文件数膨胀到 138 个，但这类膨胀对 git 与文件系统都不是负担。

### 5.2 为什么翻译不改文件名结构，但要改文件名词干

**场景**：`提交信息规范.md` 译成英文后该叫什么？

**处理方式**：中文版用中文文件名（`提交信息规范.md`），英文版用英文文件名（`commit-message-specification.md`），但**在索引页中的出现顺序必须一一对应**。

**原因**：文件名用本语言，是因为中文文件名对英文读者没有意义；顺序必须对应，是因为 `xcheck` 靠索引页的链接顺序建立跨语言映射。

### 5.3 为什么基准语言是简体中文而不是英语

**场景**：`xcheck --reference zh-CN` 硬编码了中文为基准。

**处理方式**：可以改成任意语言，但默认且唯一维护的基准是 `zh-CN`。

**原因**：这套规范的中文版是**母版**——所有条目先写中文，再翻译。把基准设成英文会让「英文版漏了一节」与「中文版多了一节」无法区分。**基准应该是最先写出来的那一版，不是最国际化的那一版。**

### 5.4 为什么 `has_related` 用结构判定而不是字面量匹配

**场景**：这项检查原本只匹配两个字符串：`相关文件` 和 `Related files`。

**处理方式**：改为「文档末节标题之后含本地 `.md` 链接」的**结构判定**，辅以中英双语的「文件 / 文档」词根兜底。

**原因**：旧实现导致 759 个误报——英文版标题是 `## Related Files`（大写 F），不匹配小写 `files`；其余十种语言用 `相關檔案`、`関連ファイル`、`관련 파일`、`Fichiers associés` 等，一个都不匹配。**CI 从 2026-11-29 起一直是红的，而问题不在文档，在检查器自己。** 教训：任何「按字面量判断自然语言」的检查，本质上都是把翻译当成 bug 来源。此修复已补 6 条回归测试（`cli/test_core.py::TestHasRelated`）。

### 5.5 为什么 MCP 服务器手写协议而不引 SDK

**场景**：官方有 `mcp` Python 包，用它能省掉协议实现。

**处理方式**：手写 stdio JSON-RPC 2.0，400 行。

**原因**：MCP 的 stdio 传输本质是「逐行读 JSON、逐行写 JSON」，协议面很窄（`initialize` / `tools/list` / `tools/call` / 错误码）。引入 SDK 会带来依赖树、版本兼容问题，以及在 Python 3.8 上可能需要降级依赖。手写 400 行换来「任何 Python 3.8+ 都能直接 `python3 mcp/server.py`」，对「clone 下来就能用」这个目标更划算。

### 5.6 为什么 CI 矩阵包含已停止维护的 Python 3.8

**场景**：Python 3.8 已于 2024-10 停止维护。

**处理方式**：保留 3.8，并显式钉住 `ubuntu-24.04`（因为 `ubuntu-latest` 已滚动到 26.04，装不上 3.8）。

**原因**：README 声明的**最低支持版本是 3.8**。如果 CI 不跑 3.8，这个声明就只是文字——某次提交用了 3.9 的语法（如 `dict | dict`），声明立刻变成假话而无人察觉。**声明了最低版本就必须在最低版本上跑。**

### 5.7 为什么检查编号（`P0-#3`、`P1-#15`）出现在提交信息与代码注释里

**场景**：`CHANGELOG.md` 与 `ci.yml` 里出现 `P3-#18`、`P0-#3` 这类编号。

**处理方式**：保留编号，并在 `CHANGELOG.md` 中与具体改动对应。

**原因**：这些编号来自一次系统性自查（按优先级 P0–P3 分组的问题清单）。保留编号是为了让「这条测试为什么要存在」可追溯——`ci.yml` 里的「optimize --json 合法性验证」标注 `P3-#18`，未来有人想删掉它时能看到它对应一个曾经漏掉的检查项。**测试的价值不只在断言本身，还在「它为什么被写出来」。**

### 5.8 为什么 `THIRD-PARTY.md` 在无第三方依赖时也要存在

**场景**：本仓库零第三方运行时依赖，按理不需要 THIRD-PARTY.md。

**处理方式**：仍然提供完整 `THIRD-PARTY.md`，含七部分（项目声明、第三方清单、素材来源、免责、修改声明、待确认事项）。

**原因**：这是本仓库自己的 [`THIRD-PARTY规范`](./locales/zh-CN/THIRD-PARTY规范.md) 第 1 节的要求——「THIRD-PARTY.md 独立成文件，不得与 README 合并」。**规范集自己不遵守自己的规范，是最致命的失效模式**：读者会发现「你说的和你做的不是一回事」，然后整套规范的可信度归零。

### 5.9 为什么 `dist/` 里存了一个 zip

**场景**：`skill/` 目录已经是可读的源文件，为什么还要 `dist/sopbook-optimize.zip`？

**处理方式**：保留 zip（2 个文件，约 7 KB），内容为 `SKILL.md` + `references/optimization-rules.md`；由 `python3 cli/sopbook.py package --path .` 确定性生成（固定时间戳与顺序，重复构建字节一致）。

**原因**：WorkBuddy Skill 的分发形态是 zip 包，用户需要下载后导入，而不是 clone 整个仓库。源文件与打包产物并存，因此改完 `skill/SKILL.md` 后运行一次 `package` 子命令重建即可，不再是手工步骤。

### 5.10 为什么 `optimize` 的自动修复范围刻意保守

**场景**：`optimize --fix` 能自动修什么？

**处理方式**：只修**结构安全且语义无歧义**的问题——为裸代码围栏补 `text` 语言标识。断链、职责句、索引计数、占位符等其余问题只报告、不自动改写，由人工按规范修正。

**原因**：文档的语义正确性无法自动判断。一个保守的自动修复器，最坏结果是「没修好」；一个激进的自动修复器，最坏结果是「改坏了而你以为修好了」。CI 里专门有一条「修复预览应为空」的检查，反向验证 `check` 没有漏报。

### 5.11 为什么本 README 也用这套 20 章结构

**场景**：规范集自身的 README 是否需要遵守自己的 [README章节规范](./locales/zh-CN/README章节规范.md)？

**处理方式**：是。本文档即 20 章结构，末尾加一章「相关文件」（规范要求）。

**原因**：这是 §5.8 同一条原则的延伸——**唯一的说服力来自自身合格**。规范集最容易犯的错是「写得很好，但自己不合规」。本仓库的 CI 会检查每个 `locales/<lang>/*.md` 的结构（职责句、相关文件、围栏、索引计数），并通过 `check --include-root` 额外检查根级 `.md` 的断链与未闭合围栏。

---

## 六、技术栈与依赖清单

### 6.1 技术栈

| 层 | 技术 | 说明 |
|---|---|---|
| 文档 | **纯 Markdown** | 无静态站点生成器，无自定义语法扩展 |
| CLI | **Python 3.8+**，标准库 | `argparse` / `json` / `os` / `re` / `shutil` / `sys` / `pathlib` |
| MCP 服务器 | **Python 3.8+**，标准库 | 手写 stdio JSON-RPC 2.0，不引 SDK |
| 测试 | **unittest** | 标准库，`cli/test_core.py` + `mcp/test_server.py` |
| CI | **GitHub Actions** | 4 个 Python 版本矩阵 |

### 6.2 依赖清单

| 类别 | 依赖 | 说明 |
|---|---|---|
| 运行时第三方依赖 | **无** | 全仓无 `requirements.txt`、无 `package.json`、无 `pyproject.toml` |
| Python 标准库 | `argparse`、`json`、`os`、`re`、`shutil`、`sys`、`pathlib` | CLI 与 MCP 全部逻辑 |
| CI Action | `actions/checkout@v4`、`actions/setup-python@v5` | 均为官方 Action，MIT 许可，不写入仓库 |

### 6.3 外部服务（仅徽章引用，不影响使用）

| 服务 | 用途 | 是否必需 |
|---|---|---|
| GitHub Actions | CI 徽章 | 否 |
| shields.io | 状态与许可证徽章 | 否 |

**三个徽章都是外部图片链接，clone 后完全离线可用。**

### 6.4 版本支持矩阵（CI 实测）

| Python | 状态 |
|---|---|
| 3.8 | ✅ 通过（`ubuntu-24.04`） |
| 3.10 | ✅ 通过（`ubuntu-24.04`） |
| 3.12 | ✅ 通过（`ubuntu-24.04`） |
| 3.13 | ✅ 通过（`ubuntu-latest`） |

---

## 七、安装与部署

### 7.1 前置条件

- **Python 3.8+**（仅标准库，无需 pip install）
- **Git**（仅使用规范文本时不需要）
- 无需 Node、无需 Docker、无需数据库

### 7.2 安装

```bash
git clone https://github.com/ntars/sopbook.git
cd sopbook
```

**没有安装步骤。** 不装包、不编译、不初始化。

### 7.3 验证安装

```bash
# 结构检查（中英双语，138 文档）
python3 cli/sopbook.py check --path . --lang all

# 单元测试
python3 -m unittest cli.test_core -v
python3 -m unittest discover -s mcp -p 'test_*.py' -v
```

期望：`文档数：138，问题数：0`；`Ran 23 tests ... OK`；`Ran 10 tests ... OK`。

### 7.4 部署（作为 CI 门禁接入你自己的仓库）

把 `cli/` 复制进你的仓库，或在 CI 里 checkout 本仓库后调用：

```yaml
- name: 文档规范结构检查
  run: python3 path/to/cli/sopbook.py check --path . --lang all
```

**说明**：`--path` 指向**你自己的仓库根目录**，它会在该目录下找 `locales/<lang>/`。若你的仓库不是多语言结构，只用单语言时去掉 `--lang all` 改为具体语言码，或按 [`多语言规范`](./locales/zh-CN/多语言规范.md) 建立目录。

### 7.5 作为 MCP 服务器接入

写入 MCP 客户端的 `mcpServers`：

```json
{
  "sopbook": {
    "command": "python3",
    "args": ["/绝对路径/sopbook/mcp/server.py"]
  }
}
```

**注意**：路径必须是**绝对路径**；服务器通过 stdio 通信，不要加 `--port` 之类的参数。

### 7.6 作为 WorkBuddy Skill 接入

下载 [`dist/sopbook-optimize.zip`](./dist/sopbook-optimize.zip) 并导入 WorkBuddy（Skill 管理 → 导入 zip）。

---

## 八、快速开始

### 8.1 只想查一条规范

```bash
ls locales/zh-CN/                        # 68 篇规范 + README 索引
python3 cli/sopbook.py list --lang zh-CN --path .   # 列出全部文件名
python3 cli/sopbook.py spec --lang zh-CN --path . --name 提交信息规范.md
```

### 8.2 从零开始一个项目

1. 读 [`规范选用指南`](./locales/zh-CN/规范选用指南.md)，按项目类型与团队规模选组合方案。最小可用组合 10 篇，标准公开组合 26 篇，完整合规组合 68 篇。
2. 按 [`生命周期映射表`](./locales/zh-CN/生命周期映射表.md) 定位当前阶段需要的规范。阶段之间无强制前后依赖，但**退出门禁不可跳过**。
3. 复制 [`README标准模板`](./locales/zh-CN/README标准模板.md)，逐章替换 `{{占位符}}`。
4. 提交前按 [`推送与发布规范`](./locales/zh-CN/推送与发布规范.md) 走一遍自检。

### 8.3 给已有项目做体检

```bash
# 结构问题（断链、孤岛、围栏、索引、占位符）
python3 cli/sopbook.py check --path . --lang all --json

# 跨语种结构一致性
python3 cli/sopbook.py xcheck --path . --reference zh-CN

# 术语矩阵
python3 cli/sopbook.py termcheck --path .

# 自动修复预览（不加 --fix 只预览）
python3 cli/sopbook.py optimize --path . --lang all

# 确认无误后修复（带备份）
python3 cli/sopbook.py optimize --path . --lang all --fix --backup
```

**`optimize` 不加 `--fix` 是只读预览**，可安全执行。加 `--backup` 会在原文件旁生成 `.bak`。

### 8.4 新增一种语言

```bash
mkdir locales/xx-XX
# 按 locales/zh-CN/ 的 69 个文件逐个翻译，文件名用该语言书写
# 索引页 README.md 中的链接顺序必须与基准语言一一对应
python3 cli/sopbook.py xcheck --path . --reference zh-CN
```

**关键**：`xcheck` 靠索引页链接顺序建立跨语言映射。顺序错了会被报为「结构不一致」，而不是「漏译」。

### 8.5 检查退出码

| 退出码 | 含义 |
|---|---|
| `0` | OK |
| `64` | 用法错误（参数不对） |
| `65` | 发现问题 |

CI 用 `65` 阻断合入。脚本里判断时不要只判非零——`64` 是配置错误，需要人工看；`65` 是文档问题，可以自动修。

---

## 九、配置说明

### 9.1 无配置文件

本仓库**没有配置文件**。语言列表由 `locales/` 下的目录自动发现（`cli/config.py` 的 `get_supported_langs()`），术语矩阵硬编码在 `cli/config.py` 的 `TERM_MATRIX_TERMS`。

### 9.2 CLI 参数

| 参数 | 适用子命令 | 说明 |
|---|---|---|
| `--path` | 全部 | 仓库根目录，默认当前目录 |
| `--lang` | `check` / `optimize` / `list` / `spec` / `xcheck` / `termcheck` | 语言码，或 `all` |
| `--reference` | `xcheck` | 基准语言，默认 `zh-CN` |
| `--name` | `spec` | 规范文件名（含 `.md`） |
| `--json` | 全部 | 输出结构化 JSON 而非人类可读文本 |
| `--fix` | `optimize` | 实际执行修复（不带则只预览） |
| `--backup` | `optimize` | 修复前生成 `.bak` 备份 |

### 9.3 术语矩阵（`cli/config.py`）

```python
TERM_MATRIX_TERMS = ["SemVer", "ADR", "CoC", "CI/CD", "MCP", "TBD"]
```

这六个术语**在所有语言中保留原文**，不翻译。`termcheck` 校验它们在正文中的出现形式是否与矩阵一致。

**为什么是这六个**：它们是跨语言的行业缩写，翻译后反而不可检索。例如 `ADR`（Architecture Decision Record）若译成「架构决策记录」，英文读者搜 `ADR` 会搜不到。

### 9.4 退出码

见 §8.5。定义在 `cli/sopbook.py`：`EXIT_OK = 0`、`EXIT_USAGE = 64`、`EXIT_ISSUES = 65`。

### 9.5 CI 环境变量

**无自定义环境变量。** CI 只依赖 `GITHUB_TOKEN`（由 Actions 自动注入，权限 `contents: read`）。

---

## 十、API 与模块说明

### 10.1 CLI 子命令

| 子命令 | 作用 | 关键实现 |
|---|---|---|
| `check` | 六类结构检查（断链、孤岛、职责句、围栏、索引计数、占位符）；`--include-root` 追加根级 `.md` 检查 | `checkers.check_language` + `checkers.check_root_docs` |
| `optimize` | 安全自动修复；不带 `--fix` 只预览 | `optimize.optimize` |
| `list` | 列出某语言目录内的全部规范文件 | `optimize.list_specs` |
| `spec` | 输出单篇规范全文 | `optimize.get_spec` |
| `status` | 各语言的完成状态 | `optimize.language_status` |
| `xcheck` | 跨语种结构一致性 | `checkers.cross_check_language` |
| `termcheck` | 术语矩阵自洽 | `termcheck.term_check_language` |
| `filenames` | 各语种索引页与目录文件的覆盖一致性（文件名可按语言本地化） | `checkers.check_filename_consistency` |
| `package` | 构建 Skill 分发包 `dist/sopbook-optimize.zip` | `packaging.build_skill_package` |

### 10.2 MCP 工具（7 个）

| 工具名 | 对应 CLI | 参数 |
|---|---|---|
| `sopbook_check` | `check` | `lang`（默认 `all`）、`path` |
| `sopbook_optimize` | `optimize` | `lang`、`path`、`fix`、`backup` |
| `sopbook_list_specs` | `list` | `lang`、`path` |
| `sopbook_get_spec` | `spec` | `lang`、`name`、`path` |
| `sopbook_language_status` | `status` | `path` |
| `sopbook_xcheck` | `xcheck` | `reference`、`lang`、`path` |
| `sopbook_termcheck` | `termcheck` | `lang`、`path` |

**协议**：stdio JSON-RPC 2.0，支持 `initialize`、`tools/list`、`tools/call`。非法消息返回 `-32600`，不抛异常退出。

### 10.3 核心模块（`cli/`）

| 模块 | 行数 | 职责 |
|---|---|---|
| `checkers.py` | 323 | `check_language` / `check_root_docs` / `cross_check_language` / `check_filename_consistency` / `index_links` |
| `sopbook.py` | 252 | 命令行入口，argparse 子命令分发，退出码 |
| `optimize.py` | 205 | 修复逻辑、报告输出、`get_spec` / `list_specs` / `language_status` |
| `packaging.py` | 55 | `build_skill_package`：确定性构建 Skill zip |
| `parsing.py` | 174 | `strip_code` / `analyze_fences` / `local_md_links` / `has_purpose` / `has_related` |
| `termcheck.py` | 134 | 术语矩阵校验 |
| `config.py` | 56 | `TERM_MATRIX_TERMS` / `get_supported_langs` |

### 10.4 核心解析函数（`cli/parsing.py`，被 CLI 与 MCP 共用）

| 函数 | 作用 |
|---|---|
| `strip_code(text)` | 移除围栏代码块与行内代码，只留可扫描正文 |
| `analyze_fences(text)` | 返回 `{"bare_open": [...], "unclosed": [...]}`，检测围栏配对 |
| `local_md_links(text)` | 提取本地 `.md` 链接目标，过滤外部链接与锚点 |
| `has_purpose(text)` | 判断是否有职责说明块（首个二级标题前的 `>` 引出段落） |
| `has_related(text)` | 判断是否有「相关文件」末节（结构判定，语种无关） |

### 10.5 MCP 服务器（`mcp/server.py`，400 行）

| 组成 | 说明 |
|---|---|
| 传输 | stdio，逐行读 JSON、逐行写 JSON |
| 方法 | `initialize` / `tools/list` / `tools/call` |
| 安全 | `get_spec()` 用 `os.path.realpath()` 解析符号链接后再做前缀比对，拦截 `../` 穿越 |
| 错误 | 非对象消息 → `-32600`；未知方法 → `-32601`；未知工具 → 错误响应，均不退出进程 |

---

## 十一、目录结构

```
sopbook/
├── README.md                    # 英文入口
├── README.zh-CN.md              # 简体中文入口（本文档）
├── CHANGELOG.md                 # 按日期记录的变更日志（无版本号，47 行）
├── LICENSE                      # MIT
├── THIRD-PARTY.md               # 第三方声明与素材来源
│
├── locales/                     # 2 种语言 × 69 个 .md = 138 个文件
│   ├── zh-CN/                   # 简体中文（母版，xcheck 基准）
│   │   ├── README.md            #   索引页，69 条链接
│   │   ├── 硬规则.md             #   以下 68 篇规范
│   │   ├── 提交信息规范.md
│   │   ├── README标准模板.md
│   │   ├── 免责声明.md
│   │   └── …（共 69 个）
│   └── en-US/                   # English（同 69 篇）
│
├── cli/                         # 命令行工具，1558 行（含测试），零依赖
│   ├── sopbook.py               #   252  入口与子命令分发
│   ├── checkers.py              #   323  check / xcheck / filenames / 根级文档
│   ├── optimize.py              #   205  optimize / spec / list / status
│   ├── packaging.py             #    55  Skill 确定性打包
│   ├── parsing.py               #   174  围栏、链接、职责句、相关文件
│   ├── termcheck.py             #   134  术语矩阵
│   ├── config.py                #    56  术语表与语言发现
│   ├── test_core.py             #   179  23 项单元测试
│   ├── test_plugin.py           #    53  3 项插件测试
│   └── test_tools.py            #   127  9 项工具函数测试
│
├── mcp/                         # MCP 服务器，570 行（含测试），零依赖
│   ├── server.py                #   400  stdio JSON-RPC 2.0，7 个工具
│   └── test_server.py           #   170  10 项单元测试
│
├── skill/                       # WorkBuddy Skill 源文件
│   ├── SKILL.md                 #   193
│   └── references/
│       └── optimization-rules.md  # 106
│
├── expert/                      # WorkBuddy 专家包
│   ├── README.md                #    47
│   ├── agents/sopbook-docs-optimizer.md   # 46
│   ├── avatars/expert.png
│   └── .codebuddy-plugin/plugin.json
│
├── dist/                        # Skill 打包产物（由 package 子命令生成）
│   └── sopbook-optimize.zip     #    约 7 KB，2 个文件
│
└── .github/workflows/
    └── ci.yml                   # 4 版本矩阵 + MCP 冒烟
```

### 11.1 数量核对

| 项 | 数量 |
|---|---|
| 全仓文件（git 跟踪） | **168** |
| 规范文档（`locales/**/*.md`） | **138**（2 × 69） |
| 单语言文件数 | **69**（68 篇规范 + 1 索引页） |
| Python 代码 | **2128** 行（`cli` 1558 + `mcp` 570），其中测试 **529** 行（`test_core` 179 + `test_plugin` 53 + `test_tools` 127 + `test_server` 170） |
| 文档行数 | **15563** 行 |

---

## 十二、性能表现

### 12.1 检查耗时（实测，Apple M5 Max）

| 命令 | 规模 | 耗时 |
|---|---|---|
| `check --lang zh-CN` | 69 文档 | < 0.2 s |
| `check --lang all` | 138 文档 | < 1 s |
| `xcheck --reference zh-CN` | 69 篇 × 1 个其他语种比对 | < 1 s |
| `termcheck --lang all` | 2 语种 × 6 术语 | < 0.5 s |
| `optimize --lang all`（预览） | 138 文档 | < 1 s |
| `unittest discover -s cli` | 35 项 | < 0.1 s |
| `unittest mcp.test_server` | 10 项 | 0.10 s |

**全部门禁在 3 秒内跑完**，可以作为 pre-commit hook 使用。

### 12.2 CI 耗时

| 作业 | 耗时 |
|---|---|
| `spec-check`（单 Python 版本） | 约 25–30 s |
| `mcp-smoke` | 约 15 s |
| **全流程（4 版本并行）** | **约 30 s** |

### 12.3 规模上限

| 维度 | 当前 | 观察到的瓶颈 |
|---|---|---|
| 语言数 | 2 | 无。加语言只加目录，不改代码 |
| 单语言文件数 | 69 | 无 |
| 文档总量 | 138 | 线性扫描，`check --lang all` 仍在 1 s 内 |
| 单文件体积 | 多数 < 15 KB | 无特殊处理 |

### 12.4 无基准对比

**没有与其他文档检查工具的吞吐对比。** 理由：`markdownlint`、`vale` 等工具检查的是**排版与文风**，本仓库检查的是**跨文件结构一致性**（孤岛、索引计数、跨语种映射），任务不同，比较无意义。

---

## 十三、安全与隐私

### 13.1 数据

| 项 | 状态 |
|---|---|
| 用户数据收集 | **无** |
| 遥测 / 上报 | **无** |
| 网络请求 | **无**。CLI 与 MCP 服务器全部离线运行，`grep -rn "urllib\|requests\|socket\|http" cli mcp` 为空 |
| 读取范围 | 仅 `--path` 指定目录下的 `locales/**/*.md` |
| 写入范围 | 仅在 `optimize --fix` 时写 `locales/` 内文件，且 `--backup` 会先写 `.bak` |

### 13.2 路径穿越防护

`mcp/server.py` 的 `get_spec(lang, name)`：

1. 用 `os.path.realpath()` 解析符号链接（防 `symlink → /etc/passwd`）
2. 与 `locales/<lang>/` 的真实路径做前缀比对
3. 不符则返回「非法文件名」，不读文件

**CI 有专门测试**：传入 `../../etc/passwd`，断言输出不含 `root:` 且含拒绝信息。

### 13.3 供应链

| 项 | 状态 |
|---|---|
| 运行时第三方包 | 无 |
| CI Action | 2 个官方 Action（`checkout@v4`、`setup-python@v5`） |
| `pip install` | **CI 中不存在** |
| 锁文件 | 不需要（无依赖） |

### 13.4 隐私

规范文本不含任何个人信息。`expert/avatars/expert.png` 为本仓库自制素材。唯一的个人信息是 `LICENSE` 与 `THIRD-PARTY.md` 中的著作权人署名 `ntars`，属必要署名。

### 13.5 局限

| 项 | 说明 |
|---|---|
| 无签名验证 | `optimize --fix` 写入的文件无校验和，依赖 `.bak` 与 git |
| CI Action 未钉 SHA | 用 `@v4` / `@v5` 标签而非 commit SHA，理论上存在标签被改写的风险 |
| 术语检查是字面量 | `termcheck` 靠字符串匹配，无法识别同义替换 |

---

## 十四、兼容性说明

### 14.1 平台

| 平台 | 状态 |
|---|---|
| macOS（Apple Silicon / Intel） | ✅ 实测 |
| Linux x86_64 | ✅ CI 实测（ubuntu-24.04 / ubuntu-latest） |
| Windows | 🟡 理论可用（纯标准库、`pathlib` 处理路径），未实测 |
| 任意平台 + Python 3.8+ | 🟡 应可用 |

### 14.2 Python 版本

见 §6.4。**最低 3.8，已在 CI 验证。**

### 14.3 文档格式

| 格式 | 支持 |
|---|---|
| Markdown（CommonMark） | ✅ |
| GFM 表格与任务列表 | ✅（`xcheck` 统计表格数） |
| 围栏代码块（反引号 / 波浪线） | ✅ 两种都识别 |
| MDX / 自定义语法扩展 | ❌ 不支持，会干扰围栏解析 |
| HTML 块 | 🟡 可读但不参与结构统计 |

### 14.4 目录约定（硬要求）

`check` 与 `xcheck` 假定以下结构：

```
<path>/
└── locales/
    └── <lang-code>/          # 如 zh-CN、en-US
        ├── README.md         # 索引页（xcheck 靠它的链接顺序建立映射）
        └── *.md              # 规范文件
```

**不符合此结构的仓库无法直接使用**。若你的仓库是单语言且无 `locales/`，需先按 [`多语言规范`](./locales/zh-CN/多语言规范.md) 建立目录（哪怕只有一种语言）。

### 14.5 与其他工具的共存

| 工具 | 共存 |
|---|---|
| `markdownlint` | ✅ 互补，检查排版而非结构 |
| `vale` / `textlint` | ✅ 互补，检查文风 |
| 静态站点生成器（Hugo / VitePress） | ✅ 纯 Markdown，可作内容源 |
| pre-commit | ✅ 全部检查 3 秒内完成 |

---

## 十五、已知问题与限制

### 15.1 已知问题

| # | 问题 | 影响 | 状态 |
|---|---|---|---|
| 1 | **`has_related` 曾长期误报 759 处** | CI 从 2026-11-29 起为红。根因是只匹配中文「相关文件」与英文小写 `Related files`，而实际标题是 `Related Files` / `相關檔案` / `関連ファイル` 等 | ✅ **已修复**（结构判定），补 6 条回归测试 |
| 2 | **`filenames` 子命令输出误导** | 旧实现把各语言的本地化文件名当作「缺失」，中英文目录互相报缺 68 个文件 | ✅ **已修复**：改为索引覆盖检查（`index-missing-file` / `index-unlisted-file`），按语种各自核对索引与目录；已纳入 CI |
| 3 | **`dist/` 打包是手工步骤** | 改 `skill/SKILL.md` 后需手动重打 zip，容易忘 | ✅ **已修复**：新增 `package` 子命令（固定时间戳、可重复构建），并据此重建分发包 |
| 4 | **根目录 README 不被自身检查覆盖** | `check` 只扫 `locales/`，根 `README.md` / `README.zh-CN.md` 不走结构校验 | ✅ **已修复**：新增 `check --include-root`，检查根级 `.md` 的断链与未闭合围栏；已纳入 CI |
| 5 | **`CHANGELOG.md` 版本日期是占位符** | 旧日志按语义化版本记录，`[1.1.0] - 2024-XX-XX` 为占位日期 | ✅ **已处理**：项目改为持续维护手册，版本号固定 `1.0.0`、不发版，变更按日期记录，不再保留占位版本 |
| 6 | **`THIRD-PARTY.md` 为前轮补齐** | 此前仓库无 THIRD-PARTY.md，与本仓库自己的 `THIRD-PARTY规范` 第 1 节冲突 | ✅ **已修复** |
| 7 | **`optimize --fix` 无幂等性断言** | CI 只验「修复预览为 0」，未验「重复执行 fix 结果不变」 | ✅ **已修复**：CI 增加二次执行断言（第二次 `planned=0`、`changes=[]`） |
| 8 | **部分规范定死单一做法** | 版本起点、发布流程、README 章节数量与话题数量只给一种答案，项目形态不同时被迫套用 | ✅ **已修复（本轮）**：版本模式按项目形态选择；不发布版本的项目可锁定版本号并按日期记日志；README 章节可按类型裁剪；话题以相关性为准、上限 20 个 |

### 15.2 内容性局限

| 项 | 说明 |
|---|---|
| 不含可执行校验脚本 | 规范是方法论模板，不提供业务逻辑的检查工具 |
| 示例参数需替换 | 所有示例中的项目名、版本号、路径均为占位，须按实际替换 |
| 法律文本仅供参考 | LICENSE / THIRD-PARTY.md / 免责声明的中译仅供参考，以英文原文为准 |
| 无 `manifest.json` | 机器可读清单以规范与示例形式提供，程序化接入时需按示例生成 |
| 语义级校对仍靠人工 | 自动检查只覆盖结构，措辞质量、逻辑一致性无法自动判断 |
| 英文译文漂移 | 结构校验通过，但英文表达的自然度未经母语者逐篇审校 |

### 15.3 未实现功能

| 功能 | 说明 |
|---|---|
| `manifest.json` 生成器 | 从 `locales/` 自动产出机器可读清单 |
| 语义级检查 | 检测「同一概念用了两种说法」 |
| 单语言模式 | 无 `locales/` 结构的扁平仓库直接检查 |
| 增量检查 | 只检查 git diff 涉及的文件（当前全量扫描，但已够快） |

### 15.4 不做什么

| 不做 | 原因 |
|---|---|
| 代码风格检查 | 那是 linter 的职责，本仓库只谈「团队约定写在哪」 |
| 自动翻译 | 译文质量要求高，机器翻译会破坏结构指纹 |
| 生成项目脚手架 | 只有 9 份可复制模板，不做代码生成器 |
| 合规认证 | 参考开源合规要求，但不构成法律意见 |
| 静态站点 | 纯 Markdown 保持可被任何渲染器读取 |

---

## 十六、更新日志

完整记录见 [CHANGELOG.md](./CHANGELOG.md)。**本项目是持续维护的规范手册，版本号固定为 `1.0.0`，不对外发版、不打 tag**；变更按日期记录，不使用语义化版本号。

### 2026-12-18（本轮）

**规范柔性化**

- 版本管理规范引入版本模式选择：发布型项目用语义化版本，高频在线服务可用日历版本，持续维护的文档 / 规范 / 手册可锁定 `1.0.0` 且不发版；原型项目允许从 `0.x` 起编并标注实验性
- 不发布版本的项目免除版本递增、tag、Release 与按版本迁移指南；变更日志可用按日期分节的记录（`变更日志规范` 第 10 条）
- `推送与发布规范` 明确：无发布计划的项目可跳过 tag 与 Release Notes，但推送前检查与分支保护仍须执行
- `README章节规范` 改为标准全量 20 章、可按 `README分类适配指南` 裁剪（省略的章节须写明原因）
- 话题标签不再强制拉满 20 个：以相关性为准、上限 20 个；全小写改为英文小写说明（`项目命名规范`、`信息采集与模板`、`审核维度矩阵`、`存量项目对齐检查清单`、`README标准模板`、`README章节规范` 中英同步）

**工具补全**

- 新增 `package` 子命令，确定性重建 `dist/sopbook-optimize.zip`
- `check` 新增 `--include-root`，检查根级 `.md` 的断链与未闭合围栏
- `filenames` 改为索引覆盖检查，不再把本地化文件名误报为缺失
- CI 增加索引覆盖、根文档、`optimize --fix` 幂等性断言；新增 `cli/test_tools.py`（9 项测试）
- Skill 文档示例与实际 JSON 输出对齐；重建 Skill 分发包

**修正**

- 版本号锁定 `1.0.0`：`VERSION`、`cli/config.py`、`expert/.codebuddy-plugin/plugin.json` 与根 README 同步
- Expert README 移除不存在的注册脚本说明，补包结构
- 修正根 README 中过期的行数、文件数与模块行数统计，删去重复的 `en-US` 目录树行

---

## 十七、后续路线图

**所有条目均为非承诺计划，按实际需要调整，不设交付日期，也不对应版本号（版本号固定 `1.0.0`，不发版）。**

| 优先级 | 事项 | 判据 |
|---|---|---|
| 中 | `manifest.json` 生成器 | `python3 cli/sopbook.py manifest --out manifest.json` 产出可被 MCP 直接消费的清单 |
| 低 | 语义级重复检测 | 识别「同一概念两种说法」，误报率需人工抽样可接受 |
| 低 | 单语言扁平仓库支持 | 无 `locales/` 结构的仓库可直接检查 |
| 低 | 英文母语审校 | 结构校验通过之外，表达自然度经母语者逐篇确认 |

**不做的事**

- 不做代码 linter（职责冲突）
- 不做自动翻译（破坏结构指纹）
- 不做静态站点（保持纯 Markdown 可移植性）
- 不承诺具体语言新增时间表
- 不发布版本、不打 tag（本仓库是持续维护手册，版本号固定 `1.0.0`）


---

## 十八、参与贡献

### 18.1 欢迎什么

| 欢迎 | 不欢迎 |
|---|---|
| 指出某条规范的字段定义有歧义或缺字段 | 只改错别字的 PR（除非批量） |
| 新增语言翻译（须通过 `xcheck`） | 未经 `xcheck` 验证的翻译 |
| 指出检查器的逻辑错误（如这次的 `has_related`） | 为「让 CI 变绿」而放宽判据 |
| 补充真实项目中的反例 | 把规范改写成某个特定技术栈的专用指南 |
| 结构校验规则的改进建议 | 引入第三方依赖 |

### 18.2 贡献流程

1. 读 [`贡献指南规范`](./locales/zh-CN/贡献指南规范.md) 与 [`硬规则`](./locales/zh-CN/硬规则.md)。
2. 改规范：在 `locales/zh-CN/` 下修改母版，然后同步 `locales/en-US/` 英文版。
3. 改代码：跑全部门禁。

```bash
python3 cli/sopbook.py check --path . --lang all
python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all
python3 cli/sopbook.py termcheck --path . --lang all
python3 cli/sopbook.py optimize --path . --lang all      # 期望「计划修复：0」
python3 -m unittest cli.test_core -v
python3 -m unittest discover -s mcp -p 'test_*.py' -v
```

4. 提交信息按 [`提交信息规范`](./locales/zh-CN/提交信息规范.md)（Conventional Commits）。

### 18.3 新增语言的硬要求

| 要求 | 检查方式 |
|---|---|
| 69 个文件齐备 | `ls locales/xx-XX/*.md \| wc -l` → 69 |
| 索引页链接顺序与基准一致 | `xcheck` |
| 术语矩阵术语保留原文 | `termcheck` |
| 每篇有职责句 | `check` |
| 每篇有「相关文件」末节 | `check` |

### 18.4 行为准则与投稿入口

遵循 [`行为准则规范`](./locales/zh-CN/行为准则规范.md)。技术争论可以尖锐，人身攻击不行。

| 文件 | 作用 |
|---|---|
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | 参与方式、分支模型、提交格式、七条门禁命令与 PR 自查表 |
| [`SECURITY.md`](./SECURITY.md) | 支持版本、私有上报入口、**攻击面界定**（哪些属于、哪些不属于安全问题） |
| [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) | 承诺、期望行为、四级处置与举报渠道 |

---

## 十九、版权与许可

Copyright © 2026 ntars. Licensed under MIT.

| 范围 | 许可 |
|---|---|
| 全部内容（`locales/`、`cli/`、`mcp/`、`skill/`、`expert/`、文档） | **MIT** |
| 项目名称、图标、商标 | **不随代码授权** |

全文见 [LICENSE](./LICENSE)。各语言的规范内容同样适用 MIT。

**第三方组件**：无运行时依赖。详见 [THIRD-PARTY.md](./THIRD-PARTY.md)。

---

## 二十、THIRD-PARTY.md 合规声明

### 20.1 第三方组件

| 组件 | 状态 |
|---|---|
| 运行时第三方依赖 | **无** |
| 构建工具依赖 | **无**（无 `pip install`、无 `package.json`） |
| CI Action | `actions/checkout@v4`、`actions/setup-python@v5`（官方，MIT，不写入仓库） |
| 预编译二进制 | **无** |

完整声明见 [THIRD-PARTY.md](./THIRD-PARTY.md)。

### 20.2 素材与数据来源

| 素材 | 来源 |
|---|---|
| 中英双语规范正文 | 本仓库自行撰写，非翻译自第三方文档 |
| README 模板调研报告 | 引用的头部开源项目 README 仅作调研对象被描述与比较，未复制正文；链接指向原仓库 |
| `expert/avatars/expert.png` | 本仓库自制 |
| 徽章 | GitHub Actions、shields.io 生成的外部图片链接，不含在仓库内 |

### 20.3 商标声明

- `sopbook` 为项目名称
- 不使用任何第三方商标作为项目标识
- `GitHub`、`Python` 等名称的使用属描述性引用

### 20.4 免责

规范内容按「现状」提供参考，**不构成法律意见或专业咨询**。使用前应自行评估适用性并验证结果。中文免责声明见 [`locales/zh-CN/免责声明.md`](./locales/zh-CN/免责声明.md)，英文版见 [`locales/en-US/disclaimer.md`](./locales/en-US/disclaimer.md)。

### 20.5 一致性要求（自查）

依本仓库 [`THIRD-PARTY规范`](./locales/zh-CN/THIRD-PARTY规范.md) 第 2 节，THIRD-PARTY.md 与 README 第 6 章（技术栈与依赖）、第 19 章（版权与许可）、第 20 章（THIRD-PARTY.md 合规声明）的组件与许可证信息须完全一致：

| 项 | THIRD-PARTY.md | README §6 | README §19 | 一致 |
|---|---|---|---|---|
| 许可证 | MIT | — | MIT | ✅ |
| 著作权人 | ntars | — | ntars | ✅ |
| 第三方运行时依赖 | 无 | 无 | 无 | ✅ |

### 20.6 再分发要求

1. 保留 `LICENSE` 与 `THIRD-PARTY.md`
2. 若修改内容，在修改处注明
3. 不得暗示原作者为衍生作品背书
4. 引入第三方依赖时在 `THIRD-PARTY.md` 中逐项登记

---

## 相关文件

- 简体中文入口（68 篇规范索引）：[`locales/zh-CN/README.md`](./locales/zh-CN/README.md)
- 规范选用指南（先读这篇定裁剪范围）：[`locales/zh-CN/规范选用指南.md`](./locales/zh-CN/规范选用指南.md)
- 生命周期映射表（按阶段定位规范）：[`locales/zh-CN/生命周期映射表.md`](./locales/zh-CN/生命周期映射表.md)
- README 20 章标准模板：[`locales/zh-CN/README标准模板.md`](./locales/zh-CN/README标准模板.md)
- 参与贡献（分支、提交、七条门禁、PR 自查）：[`CONTRIBUTING.md`](./CONTRIBUTING.md)
- 安全漏洞私有上报与攻击面界定：[`SECURITY.md`](./SECURITY.md)
- 社区行为准则：[`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
- 变更记录：[`CHANGELOG.md`](./CHANGELOG.md)
- 架构说明：[`docs/architecture.md`](./docs/architecture.md) · API 与模块参考：[`docs/api.md`](./docs/api.md)
- 命名规范：[`docs/naming.md`](./docs/naming.md) · 发布策略：[`docs/release.md`](./docs/release.md)
- 第三方与素材声明：[`THIRD-PARTY.md`](./THIRD-PARTY.md)
