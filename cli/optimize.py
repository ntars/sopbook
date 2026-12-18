"""sopbook 优化与工具函数：optimize / list / spec / status。

被 cli/sopbook.py 和 mcp/server.py 共同导入。
"""

import json
import os
import re
import shutil
import sys
import threading
from pathlib import Path

from config import TERM_MATRIX_TERMS, get_supported_langs
from parsing import analyze_fences, fence_marker

# P3-#4: 并发备份锁，防止多线程下多个文件同时写入 .bak 冲突。
_backup_lock = threading.Lock()


def list_specs(root, lang):
    """列出语言目录内全部规范文件名。"""
    directory = Path(root) / "locales" / lang
    if not directory.exists():
        return []
    return sorted(path.name for path in directory.glob("*.md"))


def get_spec(root, lang, name):
    """读取指定规范全文。

    只允许读取 locales/<lang>/ 下顶层的 Markdown 文件。名称含路径分隔、
    绝对路径或跳出语种目录的写法一律拒绝，避免被用来读取仓库外文件。

    使用 os.path.realpath() 解析符号链接后比较，防止目录内 symlink
    指向外部文件时绕过 parent 检查（Python 3.8+ 兼容写法）。
    """
    directory = Path(root) / "locales" / lang
    if not directory.is_dir():
        return ""
    candidate = (directory / name).resolve()
    real_directory = os.path.realpath(directory)
    real_candidate = os.path.realpath(candidate)
    # 确保解析后的真实路径仍在语种目录内（含符号链接场景）
    if not (real_candidate == real_directory or
            real_candidate.startswith(real_directory + os.sep)):
        raise ValueError(f"非法文件名：{name}（只允许 {lang} 目录下的 .md 文件）")
    if candidate.suffix.lower() != ".md":
        raise ValueError(f"非法文件名：{name}（只允许 {lang} 目录下的 .md 文件）")
    return candidate.read_text(encoding="utf-8") if candidate.exists() else ""


def language_status(root):
    """从根 README 语言表读取各语言完成状态。"""
    readme = Path(root) / "README.md"
    if not readme.exists():
        return []
    try:
        text = readme.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    rows = []
    for line in text.splitlines():
        match = re.match(r"^\|\s*([^|]+?)\s*\|\s*([a-zA-Z]{2}-[A-Z]{2})\s*\|\s*([^|]+?)\s*\|", line)
        if match:
            rows.append({
                "language": match.group(1).strip(),
                "code": match.group(2),
                "status": match.group(3).strip(),
            })
    return rows


def optimize(root, lang, fix, backup):
    """执行安全优化：仅为裸代码围栏补充 text 语言标识。

    按文件分组处理，每个文件只读写一次、只备份一次；修改前后行数不变，
    因此同一文件内多处裸围栏可以一次性全部修好。

    支持任意长度的反引号与波浪线围栏（三重、四重等），补齐时保留原字符
    与原长度：四重围栏加语言标识后仍是四重，不会与其内嵌的三重围栏混淆，
    波浪线围栏也不会被改成反引号。补齐语义固定为 text，不按内容猜测语言。
    changes 中每项带 fixed 标记，用于区分"已写入"与"仅报告"。
    """
    directory = Path(root) / "locales" / lang
    if not directory.exists():
        return {"fixed": 0, "planned": 0, "changes": []}

    planned = []
    for path in sorted(directory.glob("*.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"警告：跳过 {path.name}，读取失败：{exc}", file=sys.stderr)
            continue
        for line in analyze_fences(text)["bare_open"]:
            planned.append({"file": path.name, "line": line, "fixed": False})
    if not fix:
        return {"fixed": 0, "planned": len(planned), "changes": planned}

    grouped = {}
    for item in planned:
        grouped.setdefault(item["file"], []).append(item)

    fixed = 0
    for name, items in grouped.items():
        path = directory / name
        try:
            lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        except (OSError, UnicodeDecodeError) as exc:
            print(f"警告：跳过 {name}，读取失败：{exc}", file=sys.stderr)
            continue
        changed = False
        for item in items:
            index = item["line"] - 1
            if not 0 <= index < len(lines):
                continue
            # 拆分行尾再匹配，避免直接用 \s* 把换行符一起吞掉（会造成行数减少）。
            body = lines[index].rstrip("\r\n")
            ending = lines[index][len(body):]
            parsed = fence_marker(body)
            if not parsed or parsed[2]:
                continue
            char, length, _ = parsed
            lines[index] = f"{char * length}text{ending}"
            item["fixed"] = True
            changed = True
            fixed += 1
        if not changed:
            continue
        if backup:
            with _backup_lock:
                shutil.copy2(path, str(path) + ".bak")
        path.write_text("".join(lines), encoding="utf-8")
    return {"fixed": fixed, "planned": len(planned), "changes": planned}


def print_report(report, as_json):
    """输出文本或 JSON 报告。

    按 report["kind"] 显式分发，不靠键名猜测：check 与 status 都含
    "languages" 键，语义却完全不同（一个是语言码列表，一个是状态行）。
    """
    if as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    kind = report.get("kind")
    if kind == "check":
        print(f"检查语言：{', '.join(report['languages'])}")
        print(f"文档数：{report['files']}，问题数：{len(report['issues'])}")
        for item in report["issues"]:
            print(f"- {item['file']} / {item['type']}：{item['detail']}")
    elif kind == "xcheck":
        print(f"参考语种：{report['reference']}")
        print(f"比对语种：{', '.join(report['compared']) or '无'}")
        print(f"检查篇目：{report['documents']}，问题数：{len(report['issues'])}")
        for item in report["issues"]:
            print(f"- {item['file']} / {item['type']}：{item['detail']}")
    elif kind == "termcheck":
        print(f"检查语言：{', '.join(report['languages'])}")
        print(f"校验术语：{', '.join(report['terms'])}")
        print(f"问题数：{len(report['issues'])}")
        for item in report["issues"]:
            print(f"- {item['file']} / {item['type']}：{item['detail']}")
    elif kind == "optimize":
        print(f"计划修复：{report['planned']}，已修复：{report['fixed']}")
        for item in report["changes"]:
            mark = "" if item.get("fixed", True) else "（仅报告）"
            print(f"- {item['file']}:{item['line']} → 补 text 语言标识{mark}")
    elif kind == "list":
        for name in report["specs"]:
            print(name)
    elif kind == "spec":
        print(report["content"])
    elif kind == "status":
        for row in report["languages"]:
            print(f"{row['code']}\t{row['status']}\t{row['language']}")
    elif kind == "filenames":
        if report["issues"]:
            print(f"索引覆盖不一致：{len(report['languages'])} 个语言目录")
            for item in report["issues"]:
                print(f"- {item['file']}：{item['detail']}")
        else:
            print("索引覆盖一致。")
    elif kind == "package":
        print(f"已生成 {report['out']}（{len(report['files'])} 个文件，{report['bytes']} 字节）")
        for name in report["files"]:
            print(f"- {name}")
    else:
        raise ValueError(f"未知报告类型：{kind}")


def fail(message):
    """向标准错误输出错误信息，并返回参数错误退出码。"""
    print(f"错误：{message}", file=sys.stderr)
    return 64


def resolve_langs(lang):
    """把 --lang 解析为语言码列表，对未知语言码给出提示但不阻断。"""
    SUPPORTED_LANGS = get_supported_langs()
    if lang != "all" and lang not in SUPPORTED_LANGS:
        print(f"警告：{lang} 不在支持列表中，仍按该语言码检查", file=sys.stderr)
    return SUPPORTED_LANGS if lang == "all" else (lang,)
