# 命名规范

> 本文件解决什么问题：约定 sopbook 仓库名、规范文件、脚本与版本号的命名口径，保证 README、GitHub About 与本文件三处一致。

## 1. 项目名称

| 项 | 值 | 说明 |
|---|---|---|
| 英文名 | `sopbook` | 仓库 `ntars/sopbook`，全小写 |
| 中文名 | 无独立中文名 | 中文文档中直接写 sopbook（首字母小写） |
| CLI 入口 | `cli/sopbook.py` | `python3 cli/sopbook.py <subcommand>` |
| Skill 包 | `dist/sopbook-optimize.zip` | 由 `package` 子命令生成 |

## 2. 规范文件命名

- 基准语种目录 `locales/zh-CN/` 用中文文件名（如 `硬规则.md`、`提交信息规范.md`、`README标准模板.md`）。
- 镜像语种目录 `locales/en-US/` 用英文 kebab-case 文件名，与中文文件一一对应（如 `hard-rules.md`、`commit-message-spec.md`、`readme-standard-template.md`）。
- 规范正文中引用其他规范使用相对链接与中文标题，文件名不含序号。
- 文档文件名固定大写或小写按约定：根目录交付物用大写（`README.md`、`LICENSE`、`CHANGELOG.md`），`docs/` 下用小写（`api.md`、`architecture.md`、`naming.md`、`release.md`）。

## 3. 工具与目录命名

- 目录名小写：`locales/`、`cli/`、`mcp/`、`skill/`、`expert/`、`dist/`、`docs/`。
- Python 模块 snake_case：`sopbook.py`、`checkers.py`、`optimize.py`、`parsing.py`、`termcheck.py`、`packaging.py`、`config.py`。
- MCP 工具名以 `sopbook_` 前缀 + 下划线小写：`sopbook_check`、`sopbook_optimize`、`sopbook_list_specs`、`sopbook_get_spec`、`sopbook_language_status`、`sopbook_xcheck`、`sopbook_termcheck`。
- CLI 子命令为单小写单词：`check`、`optimize`、`list`、`spec`、`status`、`xcheck`、`termcheck`、`package`。

## 4. 版本与元数据

- 版本固定 `1.0.0`（`VERSION` 文件），不发布版本、不打 tag。
- 仓库描述（英文在前、中文在后，每语 ≤120 字符）：
  `An engineering SOP handbook: 68 lifecycle SOPs in Chinese and English, with a zero-dependency CLI, MCP server and Skill. | 工程 SOP 手册：68 篇 SOP 讲清「项目如何做完」，中英双语，附零依赖 CLI、MCP 服务器与 Skill。`
- Topics（20 个，英文小写）：见 README 首屏与 GitHub About。

## 相关文件

- 发布策略：[`release.md`](./release.md)
- 架构说明：[`architecture.md`](./architecture.md)
- API 参考：[`api.md`](./api.md)
- 项目命名规范（规范正文）：[`../locales/zh-CN/项目命名规范.md`](../locales/zh-CN/项目命名规范.md)
