#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""用无头 Edge 渲染壁纸截图，生成 Lively 所需的 thumbnail.png 与 preview.gif。

用法:
    python tools/render_assets.py            # 重新生成全部壁纸
    python tools/render_assets.py macintosh  # 只生成指定壁纸
依赖:
    pip install pillow
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("缺少 Pillow，请先执行: python -m pip install pillow")

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / ".preview" / "frames"

EDGE_CANDIDATES = [
    os.environ.get("EDGE_PATH", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

# 每个壁纸的素材参数
#   thumb.query  : 缩略图页面的 URL 查询串
#   gif.query(t) : 第 t 秒对应帧的 URL 查询串
#   gpu          : 是否允许浏览器使用 GPU 合成（macintosh 的软件合成在 1080p 下会截出黑图）
WALLPAPERS = {
    "pixel-flow": {
        "dir": ROOT / "pixel-flow",
        "thumb": {"size": (1920, 1080), "query": "clean=1&t=6"},
        "gif": {"size": (640, 360), "frames": 16, "step": 2.0, "dur": 170, "query": lambda t: f"clean=1&t={t}"},
        "gpu": False,
    },
    "macintosh": {
        "dir": ROOT / "macintosh",
        "thumb": {"size": (1920, 1080), "query": "clean=1&scene=boot&t=5.0"},
        # 预览 GIF 用「高光集锦」而不是线性时间线：每个场景挑最适合展示的瞬间
        "gif": {
            "size": (640, 360),
            "dur": 220,
            "queries": [
                "clean=1&scene=boot&t=1.0",
                "clean=1&scene=boot&t=5.0",
                "clean=1&scene=icongarden&t=2.2",
                "clean=1&scene=icongarden&t=4.8",
                "clean=1&scene=icongarden&t=8.4",
                "clean=1&scene=macpaint&t=0.8",
                "clean=1&scene=macpaint&t=4.2",
                "clean=1&scene=macpaint&t=6.2",
                "clean=1&scene=macpaint&t=8.2",
                "clean=1&scene=macwrite&t=3.2",
                "clean=1&scene=macwrite&t=7.6",
                "clean=1&scene=macwrite&t=11.4",
                "clean=1&scene=controlpanel&t=1.0",
                "clean=1&scene=controlpanel&t=3.6",
                "clean=1&scene=controlpanel&t=9.0",
                "clean=1&scene=calculator&t=3.4",
                "clean=1&scene=calculator&t=7.6",
                "clean=1&scene=finder&t=2.2",
                "clean=1&scene=finder&t=7.6",
                "clean=1&scene=shutdown&t=3.0",
            ],
        },
        "gpu": True,
    },
}


def find_browser() -> str:
    for c in EDGE_CANDIDATES:
        if c and Path(c).exists():
            return c
    sys.exit("未找到 Edge / Chrome，请设置环境变量 EDGE_PATH 指向浏览器可执行文件")


def screenshot(browser: str, url: str, out: Path, width: int, height: int, gpu: bool = False) -> None:
    if out.exists():
        out.unlink()
    cmd = [browser, "--headless=new"]
    if not gpu:
        cmd.append("--disable-gpu")
    cmd += [
        "--hide-scrollbars",
        "--allow-file-access-from-files",
        "--force-device-scale-factor=1",
        f"--window-size={width},{height}",
        "--virtual-time-budget=1200",
        f"--screenshot={out}",
        url,
    ]
    subprocess.run(cmd, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not out.exists() or out.stat().st_size == 0:
        sys.exit(f"截图失败: {out}")


def make_thumbnail(browser: str, cfg: dict) -> None:
    folder = cfg["dir"]
    w, h = cfg["thumb"]["size"]
    out = folder / "thumbnail.png"
    url = (folder / "index.html").as_uri() + "?" + cfg["thumb"]["query"]
    screenshot(browser, url, out, w, h, cfg["gpu"])
    with Image.open(out) as im:
        if im.size != (w, h):
            im.convert("RGB").resize((w, h), Image.LANCZOS).save(out, optimize=True)
    print(f"  thumbnail.png  {out.stat().st_size // 1024} KB")


def make_preview(browser: str, cfg: dict) -> None:
    folder = cfg["dir"]
    g = cfg["gif"]
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)

    w, h = g["size"]
    if "queries" in g:
        queries = g["queries"]
    else:
        queries = [g["query"](round(i * g["step"], 2)) for i in range(g["frames"])]
    n = len(queries)
    frames = []
    for i, q in enumerate(queries):
        path = SCRATCH / f"frame_{i:02d}.png"
        url = (folder / "index.html").as_uri() + "?" + q
        screenshot(browser, url, path, w, h, cfg["gpu"])
        with Image.open(path) as im:
            rgb = im.convert("RGB").resize((w, h), Image.LANCZOS)
            frames.append(rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
        print(f"  frame {i + 1}/{n}")

    out = folder / "preview.gif"
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=g["dur"],
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"  preview.gif    {out.stat().st_size // 1024} KB")


def main() -> None:
    names = sys.argv[1:] or list(WALLPAPERS)
    if names == ["all"]:
        names = list(WALLPAPERS)
    for n in names:
        if n not in WALLPAPERS:
            sys.exit(f"未知壁纸: {n}（可选: {', '.join(WALLPAPERS)}）")
    browser = find_browser()
    for n in names:
        print(f"[{n}]")
        cfg = WALLPAPERS[n]
        make_thumbnail(browser, cfg)
        make_preview(browser, cfg)
    shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    main()
