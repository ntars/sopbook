#!/usr/bin/env python3
"""sopbook 工具函数单元测试：索引覆盖、根文档检查、Skill 打包。

零第三方依赖，可直接运行：
    python -m unittest cli.test_tools
"""

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from checkers import check_filename_consistency, check_root_docs  # noqa: E402
from optimize import optimize  # noqa: E402
from packaging import build_skill_package  # noqa: E402


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class TestIndexCoverage(unittest.TestCase):
    """check_filename_consistency 按索引覆盖判断，不比较本地化文件名。"""

    def test_localized_names_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "locales/zh-CN/README.md", "- [甲](./甲.md)\n")
            write(root / "locales/zh-CN/甲.md", "# 甲\n")
            write(root / "locales/en-US/README.md", "- [A](./a.md)\n")
            write(root / "locales/en-US/a.md", "# A\n")
            self.assertEqual(check_filename_consistency(root), [])

    def test_unlisted_file_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "locales/zh-CN/README.md", "- [甲](./甲.md)\n")
            write(root / "locales/zh-CN/甲.md", "# 甲\n")
            write(root / "locales/zh-CN/乙.md", "# 乙\n")
            issues = check_filename_consistency(root)
            self.assertEqual([i["type"] for i in issues], ["index-unlisted-file"])
            self.assertIn("乙.md", issues[0]["detail"])

    def test_missing_index_target_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "locales/zh-CN/README.md", "- [甲](./甲.md)\n- [乙](./乙.md)\n")
            write(root / "locales/zh-CN/甲.md", "# 甲\n")
            issues = check_filename_consistency(root)
            self.assertEqual([i["type"] for i in issues], ["index-missing-file"])
            self.assertIn("乙.md", issues[0]["detail"])


class TestRootDocs(unittest.TestCase):
    """check_root_docs 只查根级 .md 的本地断链与未闭合围栏。"""

    def test_clean_root_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "README.md", "# A\n\n[中文](./README.zh-CN.md)\n")
            write(root / "README.zh-CN.md", "# 甲\n")
            self.assertEqual(check_root_docs(root), [])

    def test_broken_link_and_unclosed_fence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "README.md", "# A\n\n[缺失](./missing.md)\n\n```python\nprint(1)\n")
            types = sorted(i["type"] for i in check_root_docs(root))
            self.assertEqual(types, ["broken-link", "unclosed-code-fence"])

    def test_bare_fence_allowed_in_root_docs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "README.md", "# A\n\n```\ntree\n```\n")
            self.assertEqual(check_root_docs(root), [])


class TestOptimizeFix(unittest.TestCase):
    """optimize --fix 只补 text 标识，备份原文件，且重复执行幂等。"""

    def test_fix_backup_and_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "locales/zh-CN/规则.md"
            write(target, "# 规则\n\n```\necho hi\n```\n")
            first = optimize(root, "zh-CN", fix=True, backup=True)
            self.assertEqual(first["fixed"], 1)
            self.assertEqual(first["planned"], 1)
            self.assertIn("```text", target.read_text(encoding="utf-8"))
            self.assertEqual((root / "locales/zh-CN/规则.md.bak").read_text(encoding="utf-8"),
                             "# 规则\n\n```\necho hi\n```\n")
            second = optimize(root, "zh-CN", fix=True, backup=True)
            self.assertEqual(second["planned"], 0)
            self.assertEqual(second["fixed"], 0)
            self.assertEqual(second["changes"], [])


class TestSkillPackage(unittest.TestCase):
    """build_skill_package 输出内容完整且可重复构建。"""

    def test_package_contents_and_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "skill/SKILL.md", "# skill\n")
            write(root / "skill/references/rules.md", "# rules\n")
            first = build_skill_package(root)
            data1 = (root / first["out"]).read_bytes()
            second = build_skill_package(root)
            data2 = (root / second["out"]).read_bytes()
            self.assertEqual(first["files"], ["SKILL.md", "references/rules.md"])
            self.assertEqual(data1, data2)
            with zipfile.ZipFile(root / first["out"]) as zf:
                self.assertEqual(sorted(zf.namelist()), ["SKILL.md", "references/rules.md"])

    def test_missing_skill_dir_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                build_skill_package(tmp)


if __name__ == "__main__":
    unittest.main()
