# Sopbook Docs Optimizer

检查文档规范并一键优化：断链、占位符、代码围栏、索引计数与多语言一致性。

## 类型

Agent 型（单个 AI 专家）

## 功能

- **规范检查**：扫描所有语言目录的 Markdown 文件，检测断链、孤立文件、未配对代码围栏、索引计数异常和占位符登记。
- **一键优化**：对可自动修复的问题（断链修正、围栏补全、占位符清理）执行安全修改，并生成备份。
- **跨语种比对**：以指定语言为参考，检查其他语言的目录结构与内容覆盖是否一致。
- **术语矩阵验证**：确保跨语种术语表自洽，无缺失或冲突条目。

## 使用示例

- 检查当前仓库的文档规范并给出一键优化建议
- 列出所有语言目录的适配状态
- 读取硬规则并核对推送门禁

## 头像

头像已自动生成在 `avatars/` 目录下。如需替换为自定义头像，要求：
- 格式：PNG（推荐）或 JPG
- 尺寸：512×512 px
- 大小：单张不超过 500KB

## 安装

将专家包目录放到专家目录下：

```
/Users/ntars/.workbuddy/plugins/marketplaces/my-experts/plugins/sopbook-docs-optimizer/
```

然后运行注册命令使其可见：

```bash
python3 scripts/register_expert.py <expert-dir>
```

## 打包分享

```bash
zip -r sopbook-docs-optimizer.zip sopbook-docs-optimizer/
```
