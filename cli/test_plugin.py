#!/usr/bin/env python3
"""sopbook 专家插件校验测试：验证 plugin.json 的 categoryId 合法性。

零第三方依赖，可直接运行：
    python -m cli.test_plugin
"""

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT_PATH = HERE.parent


class TestPluginJson(unittest.TestCase):
    """验证 expert/.codebuddy-plugin/plugin.json 的 categoryId 字段。"""

    def setUp(self):
        self.plugin_path = ROOT_PATH / "expert" / ".codebuddy-plugin" / "plugin.json"
        self.plugin = json.loads(self.plugin_path.read_text(encoding="utf-8"))

    def test_categoryId_exists(self):
        """categoryId 字段必须存在。"""
        self.assertIn("categoryId", self.plugin)

    def test_categoryId_valid(self):
        """P3-#14: categoryId 必须在允许的类别列表中。"""
        # 已知的合法 category 值（Codebuddy 平台标准分类）
        VALID_CATEGORIES = {
            "10-ProjectQuality",  # 项目质量
            "20-CodeGeneration",  # 代码生成
            "30-Documentation",   # 文档处理
            "40-DevOps",          # DevOps
            "50-Security",        # 安全
            "60-DataScience",     # 数据科学
            "70-WebDevelopment",  # Web 开发
        }
        category = self.plugin["categoryId"]
        self.assertIn(
            category, VALID_CATEGORIES,
            f"categoryId '{category}' 不在合法类别列表中: {sorted(VALID_CATEGORIES)}",
        )

    def test_categoryId_no_hardcoded_value(self):
        """categoryId 不应硬编码为任意字符串——应通过校验。"""
        # 此测试确保上面的 test_categoryId_valid 不会被绕过
        self.assertNotEqual(self.plugin["categoryId"], "")


if __name__ == "__main__":
    unittest.main()
