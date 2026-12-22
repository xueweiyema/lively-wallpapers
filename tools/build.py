#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把壁纸目录打包成可拖入 Lively Wallpaper 的 zip（内含 LivelyInfo.json）。

用法:
    python tools/build.py              # 打包全部壁纸
    python tools/build.py macintosh    # 只打包指定壁纸
输出:
    dist/PixelFlow.zip / dist/Macintosh.zip
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

PACK_FILES = [
    "index.html",
    "LivelyInfo.json",
    "LivelyProperties.json",
    "thumbnail.png",
    "preview.gif",
]

# 壁纸目录名 -> 输出 zip 文件名
WALLPAPERS = {
    "pixel-flow": "PixelFlow.zip",
    "macintosh": "Macintosh.zip",
}


def build(name: str) -> None:
    wallpaper = ROOT / name
    out = DIST / WALLPAPERS[name]

    info = json.loads((wallpaper / "LivelyInfo.json").read_text(encoding="utf-8"))
    props = json.loads((wallpaper / "LivelyProperties.json").read_text(encoding="utf-8"))

    missing = [f for f in PACK_FILES if not (wallpaper / f).exists()]
    if missing:
        sys.exit("缺少文件（先运行 python tools/render_assets.py）: " + ", ".join(missing))

    # 清单里引用的文件必须存在
    for key in ("FileName", "Thumbnail", "Preview"):
        if info[key] not in PACK_FILES:
            sys.exit(f"LivelyInfo.json 的 {key} 指向了未打包的文件: {info[key]}")

    html = (wallpaper / "index.html").read_text(encoding="utf-8")
    for key in props:
        if key not in html:
            sys.exit(f"LivelyProperties.json 的属性在 index.html 中找不到对应处理: {key}")

    DIST.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for f in PACK_FILES:
            zf.write(wallpaper / f, arcname=f)

    print(f"[{name}] 打包完成: {out}")
    print(f"  大小: {out.stat().st_size / 1024:.1f} KB")
    for f in PACK_FILES:
        print(f"  - {f:22s} {(wallpaper / f).stat().st_size / 1024:8.1f} KB")


def main() -> None:
    names = sys.argv[1:] or list(WALLPAPERS)
    if names == ["all"]:
        names = list(WALLPAPERS)
    for n in names:
        if n not in WALLPAPERS:
            sys.exit(f"未知壁纸: {n}（可选: {', '.join(WALLPAPERS)}）")
    for n in names:
        build(n)


if __name__ == "__main__":
    main()
