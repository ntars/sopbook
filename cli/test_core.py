#!/usr/bin/env python3
"""sopbook 核心解析函数单元测试：strip_code / analyze_fences / local_md_links。

零第三方依赖，可直接运行：
    python -m cli.test_core
"""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from parsing import (  # noqa: E402
    analyze_fences,
    has_related,
    local_md_links,
    strip_code,
)


class TestStripCode(unittest.TestCase):
    """测试 strip_code() 移除围栏代码块与行内代码的行为。"""

    def test_no_code_blocks(self):
        """无代码块时原文返回（行内反引号被移除）。"""
        text = "这是一段**普通**文本，没有代码。"
        self.assertEqual(strip_code(text), text)

    def test_single_fenced_block(self):
        """单个围栏代码块被完全移除。"""
        text = "开头\n```python\nprint('hello')\n```\n结尾"
        self.assertEqual(strip_code(text), "开头\n结尾")

    def test_nested_fences(self):
        """嵌套围栏：外层保留内层内容（避免漏检）。"""
        text = "```text\n```\n内层代码\n```"
        result = strip_code(text)
        self.assertIn("内层代码", result)

    def test_unclosed_fence(self):
        """未闭合的围栏：块内各行还原（避免漏检）。"""
        text = "开头\n```python\nprint('hello')\n结尾"
        result = strip_code(text)
        self.assertIn("print('hello')", result)

    def test_inline_code_removed(self):
        """行内反引号代码被移除。"""
        text = "使用 `git commit` 提交代码"
        self.assertEqual(strip_code(text), "使用  提交代码")

    def test_wavy_fence(self):
        """波浪线围栏与反引号一视同仁。"""
        text = "~~~python\nprint('hello')\n~~~"
        self.assertEqual(strip_code(text), "")


class TestAnalyzeFences(unittest.TestCase):
    """测试 analyze_fences() 检查代码围栏配对行为。"""

    def test_balanced_fences(self):
        """配对的围栏：无 bare_open，无 unclosed。"""
        text = "```python\nprint('hello')\n```"
        result = analyze_fences(text)
        self.assertEqual(result["bare_open"], [])
        self.assertEqual(result["unclosed"], [])

    def test_bare_open_fence(self):
        """无语言标识的开口：记录 bare_open 行号。"""
        text = "```\nprint('hello')\n```"
        result = analyze_fences(text)
        self.assertEqual(result["bare_open"], [1])

    def test_unclosed_fence(self):
        """未闭合的围栏：记录 unclosed 行号。"""
        text = "```python\nprint('hello')"
        result = analyze_fences(text)
        self.assertEqual(len(result["unclosed"]), 1)
        self.assertEqual(result["unclosed"][0]["line"], 1)

    def test_nested_fences(self):
        """嵌套围栏：外层保留，内层不记录。"""
        text = "```text\n```\n内层\n```"
        result = analyze_fences(text)
        self.assertEqual(len(result["unclosed"]), 1)

    def test_wavy_fence(self):
        """波浪线围栏同样识别。"""
        text = "~~~python\nprint('hello')\n~~~"
        result = analyze_fences(text)
        self.assertEqual(result["bare_open"], [])


class TestLocalMdLinks(unittest.TestCase):
    """测试 local_md_links() 提取站内 Markdown 链接目标。"""

    def test_no_links(self):
        """无链接时返回空列表。"""
        text = "这是一段普通文本，没有链接。"
        self.assertEqual(local_md_links(text), [])

    def test_local_md_link(self):
        """站内 .md 链接被提取。"""
        text = "[查看规范](./locales/zh-CN/check.md)"
        self.assertEqual(local_md_links(text), ["./locales/zh-CN/check.md"])

    def test_external_link_ignored(self):
        """外部链接被忽略。"""
        text = "[GitHub](https://github.com)"
        self.assertEqual(local_md_links(text), [])

    def test_anchor_link_ignored(self):
        """页内锚点被忽略。"""
        text = "[章节](#section)"
        self.assertEqual(local_md_links(text), [])

    def test_non_md_link_ignored(self):
        """非 .md 链接被忽略。"""
        text = "[文档](./docs/readme.txt)"
        self.assertEqual(local_md_links(text), [])

    def test_multiple_links(self):
        """多个链接全部提取。"""
        text = "[规范 1](./locales/zh-CN/check.md) 和 [规范 2](./locales/en-US/xcheck.md)"
        self.assertEqual(len(local_md_links(text)), 2)


class TestHasRelated(unittest.TestCase):
    """测试 has_related() 的语种无关判定。

    背景：旧实现只匹配「相关文件」与大小写敏感的「Related files」，
    使 en-US 的 `## Related Files` 与其余 10 种语言全部误报，
    全仓 759 个 false positive，CI 长期为红。
    """

    def test_chinese_literal(self):
        """中文「相关文件」字面量直接命中（向后兼容）。"""
        self.assertTrue(has_related("## 相关文件\n\n- [甲](./a.md)"))

    def test_english_title_case(self):
        """`## Related Files` 首字母大写也必须命中。"""
        text = "## Related Files\n\n- [A](./a.md)"
        self.assertTrue(has_related(text))

    def test_other_locale_titles(self):
        """其余语种的标题靠「末节含本地链接」命中。"""
        for title in (
            "## 相關檔案",
            "## 関連ファイル",
            "## 관련 파일",
            "## Fichiers associés",
            "## Verwandte Dateien",
            "## Archivos relacionados",
            "## Arquivos relacionados",
            "## Связанные файлы",
            "## ملفات ذات صلة",
            "## संबंधित फ़ाइलें",
        ):
            with self.subTest(title=title):
                self.assertTrue(has_related(f"{title}\n\n- [X](./x.md)"))

    def test_title_stem_without_links(self):
        """末节标题命中词根、但尚未填链接时也算通过（草稿场景）。"""
        self.assertTrue(has_related("正文\n\n## 関連ファイル\n\n待补。"))

    def test_missing_related_section(self):
        """末节既不是相关文件、也没有本地链接时判为缺失。"""
        text = "## 变更内容\n\n- 修改了 A\n\n## 影响范围\n\n- B"
        self.assertFalse(has_related(text))

    def test_links_elsewhere_do_not_count(self):
        """正文别处有本地链接，但末节不是相关文件，仍应判缺失。"""
        text = "见 [甲](./a.md)。\n\n## 影响范围\n\n- B"
        self.assertFalse(has_related(text))


if __name__ == "__main__":
    unittest.main()
