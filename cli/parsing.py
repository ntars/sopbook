"""sopbook 核心解析函数：围栏代码块与行内代码处理。

零第三方依赖，被 cli/sopbook.py 和 mcp/server.py 共同导入。
"""

import re
from pathlib import Path

# 外部链接前缀：带 URL scheme（https:、mailto:）、协议相对（//）、页内锚点（#）。
EXTERNAL_LINK_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.\-]*:|//|#)")

# 围栏行：三个以上反引号或波浪线开头，其后是语言标识（可为空）。
# 两种字符在 Markdown 里等价，必须同时识别，否则会出现
# "检查漏报"与"代码块内容被当正文扫描"两类相反的错误。
FENCE_RE = re.compile(r"^(?P<fence>`{3,}|~{3,})(?P<info>.*)$")

# Markdown 链接整体，目标地址允许被尖括号包裹，也允许带可选的标题。
LINK_RE = re.compile(r"\[[^\]]*\]\(\s*<?([^)>]+?)>?(?:\s+[\"'][^\"']*[\"'])?\s*\)")


def fence_marker(line):
    """解析围栏行，返回 (围栏字符, 长度, 语言标识)；不是围栏行返回 None。

    反引号围栏的语言标识里不允许再出现反引号，这类行按普通正文处理，
    与 CommonMark 的解析规则一致。
    """
    match = FENCE_RE.match(line)
    if not match:
        return None
    fence = match.group("fence")
    info = match.group("info").strip()
    if fence[0] == "`" and "`" in info:
        return None
    return fence[0], len(fence), info


def strip_code(text):
    """移除围栏代码块与行内代码，只保留用于扫描的正文。

    逐行扫描而非正则配对：嵌套或长度不等的围栏能正确跳过，
    波浪线围栏与反引号围栏一视同仁。围栏未闭合时把块内各行还原，
    避免因为解析异常而漏掉后半篇的链接检查。
    """
    kept = []
    pending = []
    fence = None
    for line in text.splitlines():
        parsed = fence_marker(line)
        if fence is None:
            if parsed:
                fence = (parsed[0], parsed[1])
                pending = []
                continue
            kept.append(line)
        elif parsed and parsed[0] == fence[0] and parsed[1] >= fence[1] and not parsed[2]:
            fence = None
            pending = []
        else:
            pending.append(line)
    if fence is not None:
        kept.extend(pending)
    return re.sub(r"`[^`\n]+`", "", "\n".join(kept))


def local_md_links(text):
    """取出正文中的站内 Markdown 链接目标。

    跳过外部链接、页内锚点与协议相对地址，只返回 .md 结尾的站内路径。
    返回值保留原始写法（可能带 `./` 前缀或子目录），由调用方按需解析。
    """
    targets = []
    for match in LINK_RE.finditer(strip_code(text)):
        target = match.group(1).strip()
        if not target or EXTERNAL_LINK_RE.match(target):
            continue
        path_part = target.split("#", 1)[0].strip()
        if not path_part.lower().endswith(".md"):
            continue
        targets.append(path_part)
    return targets


def analyze_fences(text):
    """检查代码围栏是否配对、哪些开口缺少语言标识。

    反引号与波浪线两种围栏都识别。围栏字符须与开口一致、长度不得短于
    开口才视为闭合，因此四重围栏内嵌三重围栏不会被误判为提前闭合。
    闭合行若带语言标识则不视为闭合（CommonMark 规则），避免把
    ```text 这类误写当成正常结尾。
    """
    stack = []
    bare_open = []
    for number, line in enumerate(text.splitlines(), 1):
        parsed = fence_marker(line)
        if not parsed:
            continue
        char, length, info = parsed
        if not stack:
            stack.append((char, length, number))
            if not info:
                bare_open.append(number)
        elif char == stack[-1][0] and length >= stack[-1][1] and not info:
            stack.pop()
    return {
        "bare_open": bare_open,
        "unclosed": [{"line": number} for _, _, number in stack],
    }


def has_purpose(text):
    """判断文件开头是否写明唯一职责：不依赖具体语种，取位置与结构判定。

    约定为首个二级标题之前存在一段以 `>` 引出的说明块。
    """
    head = text[:600]
    if "本文件解决什么问题" in head or "What this file solves" in head:
        return True
    return bool(re.search(r"(?m)^> ", head))


def has_related(text):
    """判断文件是否包含"相关文件"部分：不依赖具体语种。

    历史实现只匹配「相关文件」与大小写敏感的「Related files」两个字面量，
    导致其余 11 种语言的标题（`Related Files`、`相關檔案`、`関連ファイル`、
    `관련 파일`、`Fichiers associés`、`Verwandte Dateien` …）全部误报为缺失。

    现改为结构判定，与语种无关：
      1. 文档最后一个二级标题之后，至少含一条本地 .md 链接；
      2. 或末节标题里出现任一语种的「文件 / 文档」词根（兜底，覆盖末节
         只有外链或暂未填链接的草稿）；
      3. 或命中两个遗留字面量（完全向后兼容）。
    """
    if "相关文件" in text or "Related files" in text:
        return True

    headings = list(re.finditer(r"(?m)^##\s+(.+?)\s*$", text))
    if not headings:
        return False

    last = headings[-1]
    tail = text[last.end():]
    if local_md_links(tail):
        return True

    # 中英双语里「文件 / 文档」的词根，用于末节尚无链接时兜底。
    stems = (
        "文件", "檔案", "文档", "文檔",          # zh
        "file", "document", "specification",     # en
        "ファイル", "ドキュメント",              # ja
        "파일", "문서",                          # ko
        "fichier", "document",                   # fr
        "datei", "dokument",                     # de
        "archivo", "documento",                  # es
        "arquivo", "documento",                  # pt
        "файл", "документ",                      # ru
        "ملف", "مستند",                          # ar
        "फ़ाइल", "फाइल", "दस्तावेज़", "दस्तावेज",  # hi
    )
    title = last.group(1).casefold()
    return any(stem.casefold() in title for stem in stems)



def index_links(directory):
    """按出现顺序读取索引页的规范链接，作为跨语种文件名的一一映射依据。"""
    index = directory / "README.md"
    if not index.exists():
        return []
    try:
        text = index.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    return re.findall(r"\]\(\./([^)#]+\.md)\)", text)
