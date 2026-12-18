"""sopbook 分发打包：把 skill/ 打成 dist/sopbook-optimize.zip。

零第三方依赖。写入固定时间戳与固定顺序，重复构建得到相同的归档，
避免仅因时间戳变化产生无意义差异。
"""

import zipfile
from pathlib import Path

# 固定 zip 内时间戳（zip 格式要求不早于 1980）。
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def build_skill_package(root, out=None):
    """构建 Skill 分发包，返回 {out, files, bytes}。

    默认输出到 <root>/dist/sopbook-optimize.zip；内容包括 skill/SKILL.md
    与 skill/references/ 下全部 .md，归档内保留相对 skill/ 的路径。
    """
    root_path = Path(root)
    src = root_path / "skill"
    if not src.is_dir():
        raise FileNotFoundError(f"未找到 skill 目录：{src}")
    out_path = Path(out) if out else root_path / "dist" / "sopbook-optimize.zip"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    files = []
    skill_md = src / "SKILL.md"
    if skill_md.exists():
        files.append(skill_md)
    ref_dir = src / "references"
    if ref_dir.is_dir():
        files.extend(sorted(ref_dir.glob("*.md")))
    if not files:
        raise FileNotFoundError(f"skill 目录为空：{src}")

    tmp_path = out_path.with_name(out_path.name + ".tmp")
    with zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            arcname = path.relative_to(src).as_posix()
            info = zipfile.ZipInfo(arcname, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, path.read_bytes())
    tmp_path.replace(out_path)
    try:
        shown = out_path.relative_to(root_path).as_posix()
    except ValueError:
        shown = str(out_path)
    return {
        "kind": "package",
        "out": shown,
        "files": [path.relative_to(src).as_posix() for path in files],
        "bytes": out_path.stat().st_size,
    }
