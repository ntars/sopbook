#!/usr/bin/env python3
"""sopbook MCP 服务器单元测试：零第三方依赖，覆盖工具声明与全部七个工具。"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT_PATH = HERE.parent
ROOT = str(ROOT_PATH)
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT_PATH / "cli"))

import server  # noqa: E402

HINTS = ("readOnlyHint", "destructiveHint", "idempotentHint", "openWorldHint")
EXPECTED_ANNOTATIONS = {
    "sopbook_check": (True, False, True, False),
    "sopbook_optimize": (False, True, True, False),
    "sopbook_list_specs": (True, False, True, False),
    "sopbook_get_spec": (True, False, True, False),
    "sopbook_language_status": (True, False, True, False),
    "sopbook_xcheck": (True, False, True, False),
    "sopbook_termcheck": (True, False, True, False),
}


def rpc(method, params=None):
    """调用一次 JSON-RPC 处理器，返回解析后的单条响应。"""
    message = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        message["params"] = params
    output = io.StringIO()
    with redirect_stdout(output):
        server.handle(message)
    lines = [line for line in output.getvalue().splitlines() if line.strip()]
    if len(lines) != 1:
        raise AssertionError("期望单条 JSON-RPC 响应，实际：%r" % output.getvalue())
    return json.loads(lines[0])


def call_tool(name, arguments=None):
    """通过 tools/call 调用工具，返回文本结果并断言未报错。"""
    response = rpc("tools/call", {"name": name, "arguments": arguments or {}})
    if "result" not in response:
        raise AssertionError("工具调用失败：%r" % response)
    result = response["result"]
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise AssertionError("工具返回 isError：%s" % text)
    return text


def call_json(name, arguments=None):
    """调用返回 JSON 文本的工具，解析为字典。"""
    return json.loads(call_tool(name, arguments))


class ToolDeclarationTest(unittest.TestCase):
    """工具声明必须给宿主足够信息，以便调用前提示用户。"""

    def test_all_tools_declare_four_explicit_annotations(self):
        tools = rpc("tools/list")["result"]["tools"]
        self.assertEqual(len(tools), len(EXPECTED_ANNOTATIONS))

        for tool in tools:
            name = tool["name"]
            self.assertIn(name, EXPECTED_ANNOTATIONS)
            annotations = tool.get("annotations")
            self.assertIsInstance(annotations, dict, name)
            self.assertEqual(set(annotations), set(HINTS), name)
            for key in HINTS:
                self.assertIsInstance(annotations[key], bool, "%s.%s" % (name, key))
            self.assertEqual(
                tuple(annotations[key] for key in HINTS),
                EXPECTED_ANNOTATIONS[name],
                name,
            )


class ToolCallTest(unittest.TestCase):
    """每个声明的工具都必须能被真实调用，且返回结构化结果。"""

    def test_sopbook_check(self):
        payload = call_json("sopbook_check", {"path": ROOT, "lang": "zh-CN"})
        self.assertEqual(payload["kind"], "check")
        self.assertEqual(payload["issueCount"], 0)

    def test_sopbook_optimize_preview(self):
        payload = call_json("sopbook_optimize", {"path": ROOT, "lang": "zh-CN"})
        self.assertEqual(payload["kind"], "optimize")
        self.assertEqual(payload["fixed"], 0)

    def test_sopbook_list_specs(self):
        payload = call_json("sopbook_list_specs", {"path": ROOT, "lang": "zh-CN"})
        self.assertEqual(payload["kind"], "list")
        specs = payload["specs"]
        self.assertIn("README.md", specs)
        self.assertIn("硬规则.md", specs)
        self.assertGreaterEqual(len(specs), 68)

    def test_sopbook_get_spec(self):
        text = call_tool("sopbook_get_spec", {
            "path": ROOT, "lang": "zh-CN", "name": "硬规则.md",
        })
        self.assertIn("硬规则", text)
        self.assertGreater(len(text), 100)

    def test_sopbook_language_status(self):
        payload = call_json("sopbook_language_status", {"path": ROOT})
        self.assertEqual(payload["kind"], "status")
        self.assertEqual(len(payload["languages"]), 2)

    def test_sopbook_xcheck(self):
        payload = call_json("sopbook_xcheck", {
            "path": ROOT, "lang": "en-US", "reference": "zh-CN",
        })
        self.assertEqual(payload["kind"], "xcheck")
        self.assertEqual(payload["issueCount"], 0)

    def test_sopbook_termcheck(self):
        payload = call_json("sopbook_termcheck", {"path": ROOT, "lang": "zh-CN"})
        self.assertEqual(payload["kind"], "termcheck")
        self.assertEqual(payload["issueCount"], 0)


class OptimizeBehaviorTest(unittest.TestCase):
    """optimize 的 destructiveHint / idempotentHint 与真实行为一致。"""

    def test_fix_writes_once_and_repeat_is_noop(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "locales" / "zh-CN"
            directory.mkdir(parents=True)
            doc = directory / "demo.md"
            doc.write_text("```\ncode\n```\n", encoding="utf-8")
            arguments = {"path": tmp, "lang": "zh-CN", "fix": True}

            first = call_json("sopbook_optimize", arguments)
            self.assertEqual(first["fixed"], 1)
            after = doc.read_text(encoding="utf-8")
            self.assertIn("```text", after)

            second = call_json("sopbook_optimize", arguments)
            self.assertEqual(second["fixed"], 0)
            self.assertEqual(doc.read_text(encoding="utf-8"), after)

    def test_fix_with_backup_creates_bak(self):
        """P3-#9: optimize --fix --backup 应创建 .bak 备份文件。"""
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "locales" / "zh-CN"
            directory.mkdir(parents=True)
            doc = directory / "demo.md"
            original_text = "```\ncode\n```\n"
            doc.write_text(original_text, encoding="utf-8")

            arguments = {"path": tmp, "lang": "zh-CN", "fix": True, "backup": True}
            result = call_json("sopbook_optimize", arguments)

            self.assertEqual(result["fixed"], 1)
            bak_path = Path(str(doc) + ".bak")
            self.assertTrue(bak_path.exists(), f".bak 文件 {bak_path} 应存在")
            self.assertEqual(bak_path.read_text(encoding="utf-8"), original_text)


if __name__ == "__main__":
    unittest.main()
