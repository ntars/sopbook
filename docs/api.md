# API 与模块参考

> 本文件解决什么问题：给出 sopbook 命令行工具、MCP 服务与核心模块的完整对外接口。使用步骤与安装见 [`../README.md`](../README.md) 第 8 章。

## 1. 命令行

调用形式：`python3 cli/sopbook.py <subcommand> [options]`。

| 子命令 | 作用 | 关键参数 | 关键实现 |
|---|---|---|---|
| `check` | 六类结构检查（断链、孤儿文件、责任声明、代码围栏、索引计数、占位符）；`--include-root` 附加根目录 `.md` 检查 | `--path` `--lang` `--include-root` | `checkers.check_language` / `checkers.check_root_docs` |
| `optimize` | 安全自动修复；无 `--fix` 只预览 | `--path` `--lang` `--fix` `--backup` | `optimize.optimize` |
| `list` | 列出某语种目录下全部规范文件 | `--path` `--lang` | `optimize.list_specs` |
| `spec` | 输出某篇规范全文 | `--path` `--lang` `--name` | `optimize.get_spec` |
| `status` | 各语种完成度 | `--path` | `optimize.language_status` |
| `xcheck` | 跨语种结构一致性 | `--path` `--reference` `--lang` | `checkers.cross_check_language` |
| `termcheck` | 术语矩阵自洽 | `--path` `--lang` | `termcheck.term_check_language` |
| `package` | 构建 Skill 包 `dist/sopbook-optimize.zip` | `--path` | `packaging.build_skill_package` |

退出码：0 通过；非 0 表示存在未通过项，具体项见标准输出。

## 2. MCP 服务

传输：stdio，逐行读写 JSON；协议：JSON-RPC 2.0，支持 `initialize`、`tools/list`、`tools/call`。非法消息返回 `-32600` 而不退出进程。

| 工具名 | 映射子命令 | 参数 |
|---|---|---|
| `sopbook_check` | `check` | `lang`（默认 `all`）、`path` |
| `sopbook_optimize` | `optimize` | `lang`、`path`、`fix`、`backup` |
| `sopbook_list_specs` | `list` | `lang`、`path` |
| `sopbook_get_spec` | `spec` | `lang`、`name`、`path` |
| `sopbook_language_status` | `status` | `path` |
| `sopbook_xcheck` | `xcheck` | `reference`、`lang`、`path` |
| `sopbook_termcheck` | `termcheck` | `lang`、`path` |

错误码：非对象消息 `-32600`；未知方法 `-32601`；未知工具返回错误响应。`get_spec()` 在路径前缀比较前用 `os.path.realpath()` 解析符号链接，拦截 `../` 越界。

## 3. 核心模块（`cli/`）

| 模块 | 职责 |
|---|---|
| `checkers.py` | `check_language` / `check_root_docs` / `cross_check_language` / `check_filename_consistency` / `index_links` |
| `sopbook.py` | 命令行入口、argparse 子命令分发、退出码 |
| `optimize.py` | 修复逻辑、报告输出、`get_spec` / `list_specs` / `language_status` |
| `packaging.py` | `build_skill_package`：确定性 Skill zip 构建 |
| `parsing.py` | `strip_code` / `analyze_fences` / `local_md_links` / `has_purpose` / `has_related` |
| `termcheck.py` | 术语表矩阵校验 |
| `config.py` | `TERM_MATRIX_TERMS` / `get_supported_langs` |

### 3.1 共享解析函数（`cli/parsing.py`，CLI 与 MCP 共用）

| 函数 | 用途 |
|---|---|
| `strip_code(text)` | 去除围栏代码块与行内代码，只留可扫描正文 |
| `analyze_fences(text)` | 返回 `{"bare_open": [...], "unclosed": [...]}` 检测围栏配对 |
| `local_md_links(text)` | 提取本地 `.md` 链接目标，过滤外链与锚点 |
| `has_purpose(text)` | 检测责任声明块（首个二级标题前的 `>` 引用段） |
| `has_related(text)` | 检测末尾「相关文件」章节（结构化、语种无关） |

## 4. Skill 与 Expert

| 交付物 | 入口 | 说明 |
|---|---|---|
| Skill | `skill/SKILL.md`、`skill/references/optimization-rules.md` | 打包产物为 `dist/sopbook-optimize.zip` |
| Expert | `expert/README.md`、`expert/agents/sopbook-docs-optimizer.md`、`expert/.codebuddy-plugin/plugin.json` | WorkBuddy Expert 包 |

## 相关文件

- 架构说明：[`architecture.md`](./architecture.md)
- 命名规范：[`naming.md`](./naming.md)
- 发布策略：[`release.md`](./release.md)
- 项目入口：[`../README.md`](../README.md) · [`../README.zh-CN.md`](../README.zh-CN.md)
