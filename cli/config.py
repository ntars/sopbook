"""sopbook 全局配置：语种列表、术语矩阵、变格词干、版本号。

此模块被 cli/sopbook.py 和 mcp/server.py 共同导入，新增语种或术语只需
修改本文件，无需改动核心逻辑。

P3-#23: 动态术语表 — 新增术语只需在此追加，无需修改 check/xcheck/termcheck。
P2-#20: 自动语种发现 — SUPPORTED_LANGS 从 locales/ 目录动态扫描。
P2-#19: 版本同步 — CLI、MCP server、SKILL.md 共享同一版本号。
"""

import os
from pathlib import Path


def _discover_langs(root):
    """从 locales/ 目录动态扫描已存在的语种子目录。

    P2-#20: 新增语种只需在 locales/ 下创建目录并放入 .md 文件，
    无需修改代码。返回排序后的语言码列表。
    """
    locales_dir = Path(root) / "locales" if root else None
    if locales_dir and locales_dir.is_dir():
        return sorted(d.name for d in locales_dir.iterdir() if d.is_dir())
    # 回退到硬编码默认值（无 locales/ 目录时）
    return ["zh-CN", "en-US"]


# 默认语种列表（无 locales/ 目录时的回退值）。
_DEFAULT_LANGS = ("zh-CN", "en-US")

# 跨语种比对的计数轴。表格形状与占位符多重集单独比对，不在此列。
CROSS_AXES = ("heading", "fence", "link", "ordered", "unordered")

# 术语译名矩阵的列名。这 6 个术语在中英文正文中均有实际用例，
# 故纳入自动校验；SBOM / MVP / NLP / LLM 在正文出现 0 次，不参与校验。
TERM_MATRIX_TERMS = ("SemVer", "ADR", "CoC", "CI/CD", "MCP", "TBD")

# 变格语言的检索词干。中文与英文均无变格，保留空表以备将来扩展。
TERM_STEMS = {}

# P2-#19: 版本号 — CLI、MCP server、插件元数据共享此值。
# 本项目是持续维护的规范手册，版本号固定为 1.0.0，不对外发布版本；
# 变更按日期记录在 CHANGELOG.md，不随每次修改递增此处。
VERSION = "1.0.0"

# MCP 协议版本（与 server/discover 的 supportedVersions 一致）。
PROTOCOL_VERSION = "2026-07-28"
SUPPORTED_PROTOCOL_VERSIONS = ["2026-07-28", "2024-11-05"]


def get_supported_langs(root="."):
    """获取支持的语言码列表。

    优先从 locales/ 目录动态扫描（P2-#20），回退到硬编码默认值。
    """
    return _discover_langs(root)
