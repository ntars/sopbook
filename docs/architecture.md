# 架构说明

> 本文件解决什么问题：说明 sopbook 仓库的分层与各交付物的边界——规范正文、命令行工具、MCP 服务、Skill 与 Expert 包如何共享同一份源数据。

## 1. 系统定位

sopbook 是一套工程 SOP 规范手册：68 篇规范讲清「项目如何做完」，以简体中文为基准语种、英文为镜像语种，并提供零第三方依赖的 CLI、MCP 服务与 Skill 包，把「检查—优化—打包」流程自动化。

## 2. 分层

```text
locales/zh-CN/  (基准语种，69 个 .md = 68 篇规范 + 1 个索引)
locales/en-US/  (镜像语种，结构一一对应)
      │  xcheck / termcheck 校验两语种结构一致与术语一致
      ▼
cli/            命令行：check / optimize / list / spec / status / xcheck / termcheck / package
      │  仅用 Python 标准库，无第三方依赖
      ├──► mcp/server.py   stdio JSON-RPC 2.0，暴露 7 个工具
      ├──► skill/          WorkBuddy Skill 源（SKILL.md + references/）
      └──► dist/           package 子命令生成的 Skill 包 zip
expert/           WorkBuddy Expert 包（agents / avatars / 插件清单）
```

## 3. 模块边界

| 路径 | 职责 | 边界 |
|---|---|---|
| `locales/` | 规范正文唯一来源 | 只放规范与索引，不放工具代码 |
| `cli/config.py` | 语种发现与术语矩阵配置 | 不读文件内容 |
| `cli/parsing.py` | 围栏、链接、责任声明、相关文件的纯解析函数 | 无 I/O，被 CLI 与 MCP 共用 |
| `cli/checkers.py` | `check` / `xcheck` / 文件名一致性 / 根文档检查 | 只报告，不改写 |
| `cli/optimize.py` | `optimize` 修复逻辑、`spec` / `list` / `status` | 无 `--fix` 只预览 |
| `cli/termcheck.py` | 术语表矩阵自洽 | 不跨文件改写 |
| `cli/packaging.py` | 确定性 Skill zip 打包 | 仅写 `dist/` |
| `cli/sopbook.py` | 命令行入口与退出码 | 只做参数分发 |
| `mcp/server.py` | MCP 协议层：`initialize` / `tools/list` / `tools/call` | 逻辑全部复用 `cli/` |
| `skill/` | Skill 源文件 | 引用规范路径，不复制规范正文 |
| `expert/` | Expert 包元数据与头像 | 只描述角色，不含规范正文 |

## 4. 关键约束

- **零第三方运行时依赖**：CLI 与 MCP 只用 Python 3.8+ 标准库。
- **基准语种为中文**：`locales/zh-CN/` 是 xcheck 的比对基线；英文必须与中文结构一一对应。
- **固定版本 1.0.0**：持续维护、不发布版本、不打 tag，详见 [`release.md`](./release.md)。
- **不可放宽判据**：为让 CI 变绿而放宽检查规则属不接受贡献，见 [`../CONTRIBUTING.md`](../CONTRIBUTING.md)。

## 相关文件

- API 与模块参考：[`api.md`](./api.md)
- 命名规范：[`naming.md`](./naming.md)
- 发布策略：[`release.md`](./release.md)
- 规范索引：[`../locales/zh-CN/README.md`](../locales/zh-CN/README.md)
- 项目入口：[`../README.zh-CN.md`](../README.zh-CN.md)
