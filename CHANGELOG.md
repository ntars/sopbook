# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.1.0] - 2026-12-10

### Changed
- `版本管理规范` / `version-management-specification` 引入**双通道模型**：正式版（release）版本号仍为纯数字 `主.次.修`；预发布版（prerelease）恢复 `-alpha.N` / `-beta.N` / `-rc.N`，用于内测、公测、候选发布。原「禁止预发布后缀」条款作废
- 正式版与预发布版分列形态、tag、用途三列对照表；明确「正式版一律去后缀」（`1.4.0-rc.3` → `1.4.0`）、预发布不进 CHANGELOG 主序列、破坏性变更须回到 `主+1.0.0`
- `推送与发布规范` / `push-and-release-specification` tag 格式改为纯数字 `MAJOR.MINOR.PATCH`，去掉 `v` 前缀；新增预发布 tag 条款（`1.1.0-beta.1` + GitHub prerelease 标记）
- `变更日志规范` / `changelog-specification` 新增三条：`1.0.0` 小节写功能介绍而非修复项；每次 release 正文即 CHANGELOG 对应小节原文；预发布条目单列
- 全仓中英双版 34 份文档统一去除版本示例的 `v` 前缀（tag、compare 链接、占位符 `{{vX.Y.Z}}`、字段示例表）

### Removed
- 「无后缀原则」「预发布单开仓库」等与双通道模型冲突的旧条款

## [2.0.0] - 2026-12-10

### Changed (breaking)
- 全仓统一为单一 MIT 许可。`LICENSE规范` / `license-specification` 第 3 节改为「单一许可的文件布局」
- 第三方声明文件统一为 `THIRD-PARTY.md`；对应规范在中英两版中分别更名为 `THIRD-PARTY规范` / `third-party-specification.md`，交叉引用同步更新
- `THIRD-PARTY规范` 第 3 节改为「单一许可下的声明方式」
- `开源合规规范` 第 4 节「许可证兼容性」：删除两条按许可层判定的条目，改为按根 `LICENSE` 统一判定
- `存量项目对齐检查清单` F2 判定方法改为「比对根 `LICENSE` 与 THIRD-PARTY.md 声明」

### Removed
- 目录级许可路由、逐层 SPDX 表达式与逐层许可依据说明
- 规范中对 `LICENSE-MIT`、`COPYING` 作为可选布局的推荐（仅保留为反例说明）

## [Unreleased]

### Changed
- 语种范围收敛为简体中文与英文两套。删除 `locales/` 下 `zh-TW`、`ja-JP`、`ko-KR`、`fr-FR`、`de-DE`、`es-ES`、`pt-BR`、`ru-RU`、`ar-SA`、`hi-IN` 十个目录（690 个文件）
- `cli/config.py`：默认语种回落值改为 `zh-CN` / `en-US`；`TERM_STEMS` 清空（中英均无变格），机制保留
- 删除 `references/rtl-devanagari-guide.md`（仅服务阿拉伯语与印地语，这两种语言已移除）
- 术语矩阵收敛为两行；README 双语版的语言表、目录树、文档计数（138 篇 / 15489 行）同步更新
- 仓库名大小写规则由「全小写」改为「小写优先」：默认全小写，品牌名或既有缩写确需大写时须在 README 说明并保持全仓库一致（`项目命名规范`、`信息采集与模板`、`存量项目对齐检查清单` 同步）
- 仓库描述不再定死「国家语言在前、英文在后」：按项目主语言决定先后（主语言在前），超限时优先压缩第二语言版本；`项目命名规范`、`信息采集与模板`、`README章节规范`、`审核维度矩阵`、`开源推广规范` 同步
- README 语言版本命名不再定死「中文 `README.md` + `README_EN.md`」：主语言用 `README.md`，其他语言用 `README.<BCP 47 语言码>.md`（如 `README.zh-CN.md`、`README.en.md`）；`存量项目对齐检查清单` B1–B3 改写，`多语言规范` 新增第 5 节，`推送与发布规范`、`开发手册模板规范` 示例同步
- `README标准模板` 的仓库描述占位符改为 `{{仓库描述主语言}}` / `{{仓库描述第二语言}}`，语言切换链接示例改为根目录文件名写法；全文中英两版同步（138 篇 / 15553 行）

### Added
- `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` at the repository root — previously the README's chapter 18 only pointed at the templates under `locales/`, so the set had no self-compliant instance of its own three community files
- Core parsing unit tests (`cli/test_core.py`) covering `strip_code()`, `analyze_fences()`, and `local_md_links()` (P1-#2)
- CI Python version matrix: 3.8, 3.10, 3.12, 3.13 (P3-#16)
- `get_spec()`: Path traversal fix using `os.path.realpath()` to resolve symlinks before path comparison (P0-#3)
- `server/discover`: Replaced non-standard `_meta.io.modelcontextprotocol/serverInfo` with standard `serverInfo` field (P3-#8)
- Expert README: Filled all `[TODO]` placeholders with actual content (P3-#13)
- Cleaned `.workbuddy/tools/` development artifacts (P0-#22)

## [1.1.0] - 2026-11-18

### Added
- Chinese and English locales (zh-CN, en-US)
- MCP server with 7 tools: check, optimize, list_specs, get_spec, language_status, xcheck, termcheck
- Expert plugin package with Codebuddy integration

### Changed
- Initial release of sopbook documentation quality assurance toolset
