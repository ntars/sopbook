"""sopbook 术语检查函数：termcheck 核心逻辑。

被 cli/sopbook.py 和 mcp/server.py 共同导入。
"""

import re
from pathlib import Path

from config import TERM_MATRIX_TERMS, TERM_STEMS


def parse_term_matrix_of_text(text):
    """从文本中解析译名矩阵表头，返回 (表头列名, 首个表头行号)。

    读不到则返回 ([], -1)。行号用于后续从紧随的表体取本语种行。
    """
    for index, line in enumerate(text.splitlines()):
        if matrix_header_terms(line):
            header = [cell.strip() for cell in line.strip().strip("|").split("|")]
            return header, index
    return [], -1


def matrix_header_terms(line):
    """若该行是译名矩阵表头，返回其中的术语列名，否则返回空列表。

    避免把普通表格误认成矩阵：要求表头同时出现两个以上已知术语列名。
    """
    if not line.strip().startswith("|"):
        return []
    header = [cell.strip() for cell in line.strip().strip("|").split("|")]
    known = set(TERM_MATRIX_TERMS)
    terms = [cell for cell in header[2:] if cell in known]
    return terms if len(terms) >= 2 else []


def parse_term_matrix(texts, lang):
    """从已读入的术语表中取回本语种的译名。

    矩阵形态：表头为「语种 | 语种名称 | 术语1 | 术语2 ...」，
    每行以反引号包裹的语言码开头。

    返回 (术语列表, {术语: 该语种译名})，读不到则返回 ([], {})。
    """
    for text in texts.values():
        header, start = parse_term_matrix_of_text(text)
        if start < 0:
            continue
        lines = text.splitlines()
        for row in lines[start + 2:]:
            if not row.strip().startswith("|"):
                break
            cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
            if len(cells) < len(header):
                continue
            if cells[0].strip("`") != lang:
                continue
            return header[2:], dict(zip(header[2:], cells[2:]))
    return [], {}


def term_corpus(texts, glossary_name):
    """拼接某语种全部正文，用于术语检索。

    排除术语表本身与索引页：前者是矩阵的出处，计入会自证；
    后者是导航，不承载术语定义。
    """
    return "\n".join(
        text for name, text in texts.items()
        if name != glossary_name and name != "README.md"
    )


def term_check_language(root, lang):
    """校验某语种的术语矩阵与正文用词是否自洽。

    检查四类问题：
    1. term-not-in-corpus：矩阵登记的译名在正文一次都没出现。
    2. term-doubtful-stem：变格语言的矩阵值与登记词干对不上。
    3. term-no-matrix：术语表存在但找不到译名矩阵。
    4. term-missing-language：语种目录不存在。

    只做"矩阵 -> 正文"的单向核对。不做"正文缺术语"检查：技术规范按
    主题分篇，某篇不涉及某术语是正常的，强行要求出现会产生大量误报。
    """
    directory = Path(root) / "locales" / lang
    if not directory.exists():
        return [{"file": lang, "type": "term-missing-language", "detail": str(directory)}]

    texts = {}
    for path in sorted(directory.glob("*.md")):
        try:
            texts[path.name] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            pass

    # 术语表文件名随语种变化（术语表.md / glossary.md / 用語集.md），
    # 按"文件含矩阵"识别比按文件名匹配更可靠。
    glossary = next((name for name in texts if parse_term_matrix_of_text(texts[name])[1] >= 0), None)
    if glossary is None:
        return [{"file": lang, "type": "term-no-matrix", "detail": "术语表未找到译名矩阵"}]

    terms, rendering = parse_term_matrix({glossary: texts[glossary]}, lang)
    if not terms:
        return [{"file": lang, "type": "term-no-matrix", "detail": "术语表未找到译名矩阵"}]

    corpus = term_corpus(texts, glossary).lower()
    issues = []
    for term in terms:
        value = rendering.get(term, "").strip()
        if not value or value in ("—", "-"):
            continue
        # 先查矩阵值本身是否见于正文。变格语言允许用词干命中，
        # 但前提是矩阵值的词干必须与登记词干一致，否则视为矩阵填错。
        stem = TERM_STEMS.get((lang, term))
        if stem:
            consistent = value.lower().startswith(stem.lower()[:6]) or stem.lower() in value.lower()
            if not consistent:
                issues.append({
                    "file": lang,
                    "type": "term-doubtful-stem",
                    "detail": f"{term} 矩阵作「{value}」，与登记词干「{stem}」不符",
                })
                continue
            hit = stem.lower() in corpus
        else:
            hit = value.lower() in corpus
        if not hit:
            issues.append({
                "file": lang,
                "type": "term-not-in-corpus",
                "detail": f"{term} 矩阵作「{value}」，正文未出现",
            })
    return issues
