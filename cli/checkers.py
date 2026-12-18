"""sopbook 检查函数：check / xcheck 核心逻辑。

被 cli/sopbook.py 和 mcp/server.py 共同导入。
"""

import re
from pathlib import Path

from config import CROSS_AXES
from parsing import (
    analyze_fences,
    fence_marker,
    has_purpose,
    has_related,
    index_links,
    local_md_links,
)


def read_language(directory):
    """一次性读入某语种目录的全部 Markdown，供各检查复用。

    单个文件读失败时跳过并给出提示，不让一个坏文件中断整轮检查。
    """
    texts = {}
    for path in sorted(directory.glob("*.md")):
        try:
            texts[path.name] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"警告：跳过 {path.name}，读取失败：{exc}", file=__import__("sys").stderr)
    return texts


def check_links(directory, texts):
    """检查同一语言目录内的相对 Markdown 链接是否存在。

    外部链接（http、mailto 等）与页内锚点不属于本地校验范围，直接跳过。
    """
    issues = []
    for name, text in texts.items():
        for target in local_md_links(text):
            if not (directory / target).exists():
                issues.append({
                    "file": name,
                    "type": "broken-link",
                    "detail": target,
                })
    return issues


def check_index(directory, texts):
    """检查索引域计数、表格条目数与声明合计是否一致。"""
    text = texts.get("README.md")
    if text is None:
        return []
    numbers = [int(value) for value in re.findall(r"[（(](\d+)\s*(?:篇|files?|specs?)\s*[）)]", text)]
    listed = len(re.findall(r"^\| \[[^\]]+\]\(\./[^)]+\.md\)", text, flags=re.M))
    declared_match = re.search(r"(?:合计|合計|total)[^\d]{0,12}(\d+)", text, flags=re.I)
    declared = int(declared_match.group(1)) if declared_match else None
    issues = []
    if numbers and sum(numbers) != listed:
        issues.append({
            "file": "README.md",
            "type": "index-count",
            "detail": f"域计数合计 {sum(numbers)}，表格条目 {listed}",
        })
    if declared is not None and declared != listed:
        issues.append({
            "file": "README.md",
            "type": "index-declaration",
            "detail": f"声明合计 {declared}，表格条目 {listed}",
        })
    return issues


def find_template_file(texts):
    """按语言无关的结构特征定位 README 模板：同时含模板正文与占位符对照表。"""
    for name, text in texts.items():
        if "{{" not in text:
            continue
        has_body = re.search(r"(?mi)^##\s+.*(模板正文|template body|模板內文)", text)
        has_table = re.search(r"(?mi)^##\s+.*(占位符对照表|placeholder reference|佔位符對照表)", text)
        if has_body and has_table:
            return name
    return None


def check_placeholders(texts):
    """检查 README 模板正文占位符是否全部登记到对照表。"""
    name = find_template_file(texts)
    if not name:
        return []
    chunks = re.split(r"(?m)^##\s+", texts[name])
    body, table = "", ""
    for chunk in chunks:
        low = chunk.lower()
        if re.search(r"(模板正文|template body|模板內文)", chunk) or "template body" in low:
            body = chunk
        if re.search(r"(占位符对照表|placeholder reference|佔位符對照表)", chunk) or "placeholder reference" in low:
            table = chunk
    if not body or not table:
        return []
    body_names = set(re.findall(r"\{\{([^{}]+)\}\}", body))
    table_names = set(re.findall(r"\{\{([^{}]+)\}\}", table))
    missing = sorted(body_names - table_names)
    if missing:
        return [{
            "file": name,
            "type": "unregistered-placeholder",
            "detail": ", ".join(missing),
        }]
    return []


def check_language(root, lang):
    """检查单个语言目录，返回结构化问题列表。"""
    directory = Path(root) / "locales" / lang
    if not directory.exists():
        return [{"file": lang, "type": "missing-language", "detail": str(directory)}]
    texts = read_language(directory)
    issues = []
    for name, text in texts.items():
        if not has_purpose(text):
            issues.append({"file": name, "type": "missing-purpose", "detail": ""})
        if not has_related(text):
            issues.append({"file": name, "type": "missing-related", "detail": ""})
        fences = analyze_fences(text)
        for line in fences["bare_open"]:
            issues.append({"file": name, "type": "bare-code-fence", "detail": f"line {line}"})
        for item in fences["unclosed"]:
            issues.append({"file": name, "type": "unclosed-code-fence", "detail": f"line {item['line']}"})
    issues.extend(check_links(directory, texts))
    issues.extend(check_index(directory, texts))
    issues.extend(check_placeholders(texts))

    referenced = set()
    for text in texts.values():
        for target in local_md_links(text):
            referenced.add(Path(target).name)
    for name in texts:
        if name != "README.md" and name not in referenced:
            issues.append({"file": name, "type": "orphan", "detail": ""})
    return issues


def cross_metrics(text):
    """提取用于跨语种比对的各轴结构指标。

    章号形态（`## 一、` 与 `## 1.`）先归一，其余数字保留，供占位符与数字比对。
    围栏计数与 analyze_fences 同口径：反引号与波浪线都计入，否则
    "结构一致"的判定会与"围栏配对"的判定互相矛盾。
    """
    normalized = re.sub(r"^## [一二三四五六七八九十]+、", "## ", text, flags=re.M)
    normalized = re.sub(r"^## \d+\. ", "## ", normalized, flags=re.M)
    table = [line for line in text.split("\n") if line.strip().startswith("|")]
    return {
        "heading": len(re.findall(r"^#{1,6} ", text, re.M)),
        "fence": sum(1 for line in text.splitlines() if fence_marker(line)),
        "link": len(re.findall(r"\]\(", text)),
        "ordered": len(re.findall(r"^\d+\. ", text, re.M)),
        "unordered": len(re.findall(r"^[-*] ", text, re.M)),
        "table": table,
        "placeholder": sorted(re.findall(r"\{\{[^{}]*\}\}", normalized)),
    }


def table_shape(table):
    """把表格行转为「每行列数」序列，用于逐行比对列数是否一致。"""
    shape = []
    for line in table:
        cells = line.strip().strip("|")
        shape.append(cells.count("|") + 1 if cells else 0)
    return shape


def cross_check_language(root, lang, reference="zh-CN"):
    """以参考语种为基准，比对某一语种的结构是否一致。

    文件名映射完全依赖两个语种索引页的链接顺序，不依赖外部映射表，
    因此新增语种时无需额外维护清单。

    检查顺序固定，前面的分支一旦命中即返回，不再进入后续比对：
    目标目录缺失 -> 参考索引无链接 -> 两索引链接数不等 -> 逐篇比对。

    注意 cross-missing-reference 表示**参考语种自己**索引里有、但目录里
    没有该文件；因为逐语种独立调用，同一个缺失会按语种数各报一条。
    """
    base_dir = Path(root) / "locales" / reference
    target_dir = Path(root) / "locales" / lang
    if not target_dir.exists():
        return [{"file": lang, "type": "cross-missing-language", "detail": str(target_dir)}]
    base_names = index_links(base_dir)
    target_names = index_links(target_dir)
    if not base_names:
        return [{"file": reference, "type": "cross-no-reference", "detail": "索引页无规范链接"}]
    if len(base_names) != len(target_names):
        return [{
            "file": lang,
            "type": "cross-index-count",
            "detail": f"索引链接 {len(target_names)}，参考 {reference} 为 {len(base_names)}",
        }]

    issues = []
    for base_name, target_name in zip(base_names, target_names):
        base_path = base_dir / base_name
        target_path = target_dir / target_name
        if not base_path.exists():
            issues.append({"file": base_name, "type": "cross-missing-reference", "detail": reference})
            continue
        if not target_path.exists():
            issues.append({
                "file": target_name,
                "type": "cross-broken-index",
                "detail": f"{lang} 索引指向不存在的文件",
            })
            continue
        try:
            base_m = cross_metrics(base_path.read_text(encoding="utf-8"))
            target_m = cross_metrics(target_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as exc:
            issues.append({"file": target_name, "type": "cross-unreadable", "detail": str(exc)})
            continue
        # 索引页的语言切换条比参考语种多一个本语种自链接，属固有条目。
        is_index = target_name == "README.md"
        for axis in CROSS_AXES:
            base_v, target_v = base_m[axis], target_m[axis]
            if is_index and axis == "link" and target_v - base_v == 1:
                continue
            if base_v != target_v:
                issues.append({
                    "file": target_name,
                    "type": f"cross-{axis}",
                    "detail": f"{lang} {target_v}，参考 {base_v}",
                })
        base_shape = table_shape(base_m["table"])
        target_shape = table_shape(target_m["table"])
        if len(base_shape) != len(target_shape):
            issues.append({
                "file": target_name,
                "type": "cross-table-rows",
                "detail": f"{lang} {len(target_shape)}，参考 {len(base_shape)}",
            })
        else:
            for row, (base_col, target_col) in enumerate(zip(base_shape, target_shape), 1):
                if base_col != target_col:
                    issues.append({
                        "file": target_name,
                        "type": "cross-table-columns",
                        "detail": f"第 {row} 行 {lang} {target_col} 列，参考 {base_col} 列",
                    })
                    break
        if base_m["placeholder"] != target_m["placeholder"]:
            missing = sorted(set(base_m["placeholder"]) - set(target_m["placeholder"]))
            extra = sorted(set(target_m["placeholder"]) - set(base_m["placeholder"]))
            detail = f"缺失 {len(missing)} 个，多出 {len(extra)} 个"
            if missing:
                detail += f"；首个缺失 {missing[0]}"
            if extra:
                detail += f"；首个多出 {extra[0]}"
            issues.append({"file": target_name, "type": "cross-placeholder", "detail": detail})
    return issues


def check_filename_consistency(root):
    """P3-#10: 检查所有语言目录的文件名是否一致。

    直接比较 locales/<lang>/*.md 的文件名集合，不依赖索引页链接。
    返回每个缺失/多出文件的列表。
    """
    locales_dir = Path(root) / "locales"
    if not locales_dir.is_dir():
        return []

    lang_files = {}
    for lang_dir in sorted(locales_dir.iterdir()):
        if not lang_dir.is_dir():
            continue
        files = {f.name for f in lang_dir.glob("*.md")}
        if files:  # 跳过空目录
            lang_files[lang_dir.name] = files

    if len(lang_files) < 2:
        return []

    # 取所有语言目录的文件名并集作为参考集合
    all_files = set()
    for files in lang_files.values():
        all_files |= files

    issues = []
    for lang, files in sorted(lang_files.items()):
        missing = all_files - files
        if missing:
            issues.append({
                "file": lang,
                "type": "cross-missing-files",
                "detail": f"缺少 {len(missing)} 个文件：{sorted(missing)[:5]}",
            })
    return issues
