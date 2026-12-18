# 发布策略

> 本文件解决什么问题：说明 sopbook 的版本口径与交付物构建方式。本项目持续维护、不发布版本，因此没有 tag 与 Release 流程。

## 1. 版本口径

- 版本号固定为 `1.0.0`（`VERSION` 文件），不随提交递增。
- 不打 tag、不创建 Release、不发布包到任何包仓库。
- 变更按日期记录在 [`../CHANGELOG.md`](../CHANGELOG.md)，不使用语义化版本号。
- 对应规范正文：《版本管理规范》中「锁定版本号」模式与《变更日志规范》中按日期记录条款。

## 2. 每次变更的检查

1. `python3 cli/sopbook.py check --path . --lang all --include-root` 通过。
2. `python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all` 通过（两语种结构一致）。
3. `python3 cli/sopbook.py termcheck --path . --lang all` 通过。
4. 单元测试通过：`python3 -m unittest discover -s cli -p 'test_*.py'` 与 `python3 mcp/test_server.py`。
5. 变更条目写入 `CHANGELOG.md` 当日小节。
6. 提交信息符合 Conventional Commits。

CI 见 `.github/workflows/ci.yml`（Python 多版本矩阵 + MCP 冒烟测试），以上检查全绿才合入 `main`。

## 3. 工具类交付物构建

| 交付物 | 构建方式 | 产物 |
|---|---|---|
| CLI | 仓库内直接运行，无需构建 | `cli/sopbook.py` |
| MCP 服务 | 仓库内直接运行，无需构建 | `mcp/server.py` |
| Skill 包 | `python3 cli/sopbook.py package --path .` | `dist/sopbook-optimize.zip` |
| Expert 包 | 源文件在 `expert/`，随仓库分发 | `expert/` |

`dist/sopbook-optimize.zip` 为随仓库提交的构建产物，仅由 `package` 子命令确定性生成，不手工编辑。

## 4. 回退

- 规范或工具改动引入回归：`git revert` 对应提交并补充 `CHANGELOG.md` 说明；不通过改写历史或强行改判据解决。

## 相关文件

- 命名规范：[`naming.md`](./naming.md)
- 架构说明：[`architecture.md`](./architecture.md)
- 变更记录：[`../CHANGELOG.md`](../CHANGELOG.md)
- 参与贡献：[`../CONTRIBUTING.md`](../CONTRIBUTING.md)
- 推送与发布规范（规范正文）：[`../locales/zh-CN/推送与发布规范.md`](../locales/zh-CN/推送与发布规范.md)
