"""sopbook 命令行入口。

零第三方依赖，通过 argparse + subparsers 提供六个子命令：
check / optimize / list / spec / status / xcheck / termcheck / filenames / package。

所有核心逻辑已拆分为独立模块：
  - parsing.py: 围栏代码块与行内代码处理
  - checkers.py: check / xcheck 核心逻辑
  - termcheck.py: termcheck 核心逻辑
  - optimize.py: 优化、报告输出与工具函数

新增语种只需在 locales/ 下创建目录并放入 .md 文件，
无需修改本文件或任何核心逻辑。

用法:
    python cli/sopbook.py check --path . [--lang all] [--include-root] [--json]
    python cli/sopbook.py optimize --path . --fix --backup [--lang all] [--json]
    python cli/sopbook.py list --path . --lang zh-CN [--json]
    python cli/sopbook.py spec --path . --lang zh-CN --name 硬规则.md [--json]
    python cli/sopbook.py status --path . [--json]
    python cli/sopbook.py xcheck --path . --lang all [--reference zh-CN] [--json]
    python cli/sopbook.py termcheck --path . --lang all [--json]
    python cli/sopbook.py filenames --path . [--json]
    python cli/sopbook.py package --path . [--out dist/sopbook-optimize.zip] [--json]

退出码: 0 = OK, 64 = 用法错误, 65 = 发现问题。

MCP 服务器通过 import sopbook 访问以下符号：
  SUPPORTED_LANGS, check_language, optimize, list_specs, get_spec,
  language_status, cross_check_language, term_check_language, TERM_MATRIX_TERMS.
"""

import argparse
import os
import re
import sys
from pathlib import Path

from config import TERM_MATRIX_TERMS, get_supported_langs
from checkers import (
    check_filename_consistency,
    check_language,
    check_root_docs,
    cross_check_language,
    index_links,
)
from packaging import build_skill_package
from optimize import (
    fail,
    get_spec,
    language_status,
    list_specs,
    optimize,
    print_report,
    resolve_langs,
)
from termcheck import term_check_language

# 向后兼容：MCP server 通过 sopbook.SUPPORTED_LANGS 访问。
SUPPORTED_LANGS = get_supported_langs()

EXIT_OK = 0
EXIT_USAGE = 64
EXIT_ISSUES = 65


def check_filename(root):
    """P3-#10: 跨语种文件名一致性检查（MCP 入口）。"""
    issues = check_filename_consistency(root)
    return {
        "kind": "filenames",
        "languages": sorted({i["file"] for i in issues}) if issues else [],
        "issues": issues,
    }


def main():
    """命令行入口。"""
    parser = argparse.ArgumentParser(prog="sopbook", description="sopbook 文档规范检查与一键优化工具")
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check", help="检查文档规范一致性")
    check.add_argument("--path", default=".", help="仓库根目录")
    check.add_argument("--lang", default="all", help="语言码或 all")
    check.add_argument("--include-root", action="store_true", help="同时检查仓库根级 .md 文档")
    check.add_argument("--json", action="store_true", help="输出 JSON")

    optimize_cmd = sub.add_parser("optimize", help="安全优化文档")
    optimize_cmd.add_argument("--path", default=".", help="仓库根目录")
    optimize_cmd.add_argument("--lang", default="all", help="语言码或 all")
    optimize_cmd.add_argument("--fix", action="store_true", help="实际写入修改")
    optimize_cmd.add_argument("--backup", action="store_true", help="写入前生成 .bak")
    optimize_cmd.add_argument("--json", action="store_true", help="输出 JSON")

    listing = sub.add_parser("list", help="列出规范文件")
    listing.add_argument("--path", default=".", help="仓库根目录")
    listing.add_argument("--lang", default="zh-CN", help="语言码")
    listing.add_argument("--json", action="store_true", help="输出 JSON")

    spec = sub.add_parser("spec", help="读取单篇规范全文")
    spec.add_argument("--path", default=".", help="仓库根目录")
    spec.add_argument("--lang", default="zh-CN", help="语言码")
    spec.add_argument("--name", required=True, help="文件名，例如 硬规则.md")
    spec.add_argument("--json", action="store_true", help="输出 JSON")

    status = sub.add_parser("status", help="查看语言适配状态")
    status.add_argument("--path", default=".", help="仓库根目录")
    status.add_argument("--json", action="store_true", help="输出 JSON")

    xcheck = sub.add_parser("xcheck", help="跨语种结构一致性校验")
    xcheck.add_argument("--path", default=".", help="仓库根目录")
    xcheck.add_argument("--lang", default="all", help="待比对语言码或 all")
    xcheck.add_argument("--reference", default="zh-CN", help="参考语种")
    xcheck.add_argument("--json", action="store_true", help="输出 JSON")

    termcheck = sub.add_parser("termcheck", help="术语矩阵与正文用词一致性校验")
    termcheck.add_argument("--path", default=".", help="仓库根目录")
    termcheck.add_argument("--lang", default="all", help="语言码或 all")
    termcheck.add_argument("--json", action="store_true", help="输出 JSON")

    filenames = sub.add_parser("filenames", help="索引覆盖一致性检查（索引与文件对应）")
    filenames.add_argument("--path", default=".", help="仓库根目录")
    filenames.add_argument("--json", action="store_true", help="输出 JSON")

    package = sub.add_parser("package", help="构建 Skill 分发包")
    package.add_argument("--path", default=".", help="仓库根目录")
    package.add_argument("--out", default=None, help="输出压缩包路径，默认 dist/sopbook-optimize.zip")
    package.add_argument("--json", action="store_true", help="输出 JSON")

    args = parser.parse_args()
    root = os.path.abspath(args.path)

    locales_root = Path(root) / "locales"
    if not locales_root.is_dir():
        return fail(f"未找到 {locales_root}，请用 --path 指定仓库根目录")

    if args.command == "check":
        langs = resolve_langs(args.lang)
        issues = []
        total_files = 0
        for lang in langs:
            directory = locales_root / lang
            if directory.exists():
                total_files += len(list(directory.glob("*.md")))
            issues.extend(check_language(root, lang))
        if args.include_root:
            root_issues = check_root_docs(root)
            issues.extend(root_issues)
            total_files += len(list(Path(root).glob("*.md")))
        report = {
            "kind": "check",
            "languages": list(langs),
            "files": total_files,
            "includeRoot": bool(args.include_root),
            "issues": issues,
        }
        print_report(report, args.json)
        return EXIT_ISSUES if issues else EXIT_OK

    if args.command == "optimize":
        langs = resolve_langs(args.lang)
        all_changes = []
        fixed = 0
        planned = 0
        for lang in langs:
            result = optimize(root, lang, args.fix, args.backup)
            planned += result["planned"]
            fixed += result["fixed"]
            for item in result["changes"]:
                all_changes.append({"lang": lang, **item})
        print_report({"kind": "optimize", "planned": planned, "fixed": fixed, "changes": all_changes}, args.json)
        return EXIT_OK

    if args.command == "list":
        print_report({"kind": "list", "specs": list_specs(root, args.lang)}, args.json)
        return EXIT_OK

    if args.command == "spec":
        try:
            content = get_spec(root, args.lang, args.name)
        except ValueError as exc:
            return fail(str(exc))
        if not content:
            return fail(f"{args.lang} 目录下没有 {args.name}")
        print_report({"kind": "spec", "content": content}, args.json)
        return EXIT_OK

    if args.command == "status":
        print_report({"kind": "status", "languages": language_status(root)}, args.json)
        return EXIT_OK

    if args.command == "xcheck":
        reference_dir = locales_root / args.reference
        if not reference_dir.is_dir():
            return fail(f"参考语种目录不存在：{reference_dir}")
        if args.lang != "all" and args.lang == args.reference:
            return fail("待比对语种与参考语种相同，无需比对")
        langs = [lang for lang in get_supported_langs() if lang != args.reference]
        if args.lang != "all":
            if args.lang not in get_supported_langs():
                print(f"警告：{args.lang} 不在支持列表中，仍按该语言码检查", file=__import__("sys").stderr)
            langs = [args.lang]
        issues = []
        for lang in langs:
            issues.extend(cross_check_language(root, lang, args.reference))
        report = {
            "kind": "xcheck",
            "reference": args.reference,
            "compared": langs,
            "documents": len(index_links(reference_dir)),
            "issues": issues,
        }
        print_report(report, args.json)
        return EXIT_ISSUES if issues else EXIT_OK

    if args.command == "termcheck":
        langs = resolve_langs(args.lang)
        issues = []
        for lang in langs:
            issues.extend(term_check_language(root, lang))
        report = {
            "kind": "termcheck",
            "languages": list(langs),
            "terms": list(TERM_MATRIX_TERMS),
            "issues": issues,
        }
        print_report(report, args.json)
        return EXIT_ISSUES if issues else EXIT_OK

    if args.command == "filenames":
        issues = check_filename_consistency(root)
        report = {
            "kind": "filenames",
            "languages": sorted({i["file"] for i in issues}) if issues else [],
            "issues": issues,
        }
        print_report(report, args.json)
        return EXIT_ISSUES if issues else EXIT_OK

    if args.command == "package":
        try:
            report = build_skill_package(root, args.out)
        except FileNotFoundError as exc:
            return fail(str(exc))
        print_report(report, args.json)
        return EXIT_OK

    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
