# 变更记录

本文件记录 sopbook 规范集与工具链的变更。

**本项目是持续维护的规范手册，版本号固定为 `1.0.0`：不发布版本、不打 tag、不维护 Release。** 变更按日期倒序记录，不使用语义化版本号；面向使用者的文档变更与工具行为变更均记于此。

## 2026-12-18

### 规范柔性化（规则随项目形态调整，而非定死单一做法）

- `版本管理规范`：新增版本模式选择——发布型项目用语义化版本，高频发布的在线服务可用日历版本（`YYYY.MM.PATCH`），持续维护且不发布版本的文档 / 规范 / 手册可锁定版本号（默认 `1.0.0`）且长期不变；原型探索项目允许从 `0.x` 起编并标注实验性。不发布版本的项目免除版本递增、tag、Release 与按版本迁移指南。
- `变更日志规范`：第 1 条区分发布型与不发布版本两类项目；新增第 10 条，允许不发布版本的项目使用按日期分节的变更记录，省略版本号、tag 与 compare 链接。
- `推送与发布规范`：明确不发布版本的项目可跳过 tag 与 Release Notes，但推送前检查与分支保护仍须执行。
- `README章节规范`：20 章改为「标准全量、可按 `README分类适配指南` 裁剪」，省略章节须在 README 说明原因；更新日志章节允许按日期记录。
- 话题标签不再要求「拉满 20 个、全小写」：改为以相关性为准、英文小写、上限 20 个（`项目命名规范`、`信息采集与模板`、`审核维度矩阵`、`存量项目对齐检查清单`、`README标准模板`、`README章节规范` 中英双版同步）。
- `项目命名规范`：清除残留的「全小写」硬性措辞，与「小写优先」规则保持一致。
- 语种范围收敛为简体中文与英文两套，删除 `locales/` 下十个其他语种目录；`cli/config.py` 默认语种回落值为 `zh-CN` / `en-US`，`TERM_STEMS` 置空（机制保留）。
- README 双语版统一为「主语言 `README.md` + 其他语言 `README.<BCP 47 语言码>.md`」；仓库描述顺序按主语言决定；仓库名大小写由「全小写」改为「小写优先」；`README标准模板` 占位符改为 `{{仓库描述主语言}}` / `{{仓库描述第二语言}}`。

### 工具补全

- 新增 `package` 子命令：确定性地把 `skill/` 打包为 `dist/sopbook-optimize.zip`（固定时间戳与顺序，重复构建字节一致）。
- `check` 新增 `--include-root`：追加检查仓库根级 `.md` 的本地断链与未闭合代码围栏（根文档允许裸围栏）。
- `filenames` 改为索引覆盖检查：按语种分别核对索引页与目录文件（`index-missing-file` / `index-unlisted-file`），不再把本地化文件名报为缺失；已纳入 CI。
- `optimize --fix` 幂等性断言加入 CI：二次执行后 `planned=0`、`changes=[]`。
- 新增 `cli/test_tools.py`（9 项测试，覆盖索引覆盖、根文档检查、打包与 optimize 修复/备份/幂等）；CI 的 CLI 测试改为发现 `cli/test_*.py` 全部测试（35 项）。
- 补齐 `CONTRIBUTING.md`、`SECURITY.md`、`CODE_OF_CONDUCT.md`（此前仅有模板）；`get_spec()` 路径穿越修复；`server/discover` 改用标准 `serverInfo`。

### 修正与同步

- 版本号锁定为 `1.0.0`：`VERSION`、`cli/config.py`、`expert/.codebuddy-plugin/plugin.json` 与根 README 同步。
- Skill 文档（`skill/SKILL.md`、`skill/references/optimization-rules.md`）的 JSON 示例与问题类型表对齐真实输出与判定；重建 `dist/sopbook-optimize.zip`。
- `expert/README.md`：移除不存在的注册脚本说明，补包结构与打包方式。
- 根 README（中英）：修正过期的文档行数、代码行数、文件数与模块行数统计；删除重复的 `en-US` 目录树行；重写已知问题、更新日志与路线图。

## 2026-12-10

- 版本管理规范引入「正式版 / 预发布」双通道模型（当时按语义化版本维护；现已改为按项目形态选择版本模式）。
- 全仓统一为单一 MIT 许可；第三方声明文件统一为 `THIRD-PARTY.md`。
- 全仓文档去除版本示例的 `v` 前缀。
- CLI 核心解析单元测试（`cli/test_core.py`）、MCP 单元测试（`mcp/test_server.py`）与四版本 Python CI 矩阵补齐。

## 2026-11-18

- 初始发布：中文（`zh-CN`）与英文（`en-US`）双语规范集。
- 零依赖 CLI（`check` / `optimize` / `list` / `spec` / `status` / `xcheck` / `termcheck` / `filenames`）。
- MCP 服务器（7 个工具）与 WorkBuddy Skill / Expert 包。
