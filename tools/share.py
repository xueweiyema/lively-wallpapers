# -*- coding: utf-8 -*-
"""生成朋友圈分享海报 share/poster.png（1080x1350）。

依赖：Pillow、qrcode。素材取自两款壁纸的 thumbnail.png。
"""
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "share"
FONTS = Path(r"C:\Windows\Fonts")
REPO = "https://github.com/xueweiyema/lively-wallpapers"

W, H = 1080, 1350
M = 64
INK = (240, 244, 250, 255)
DIM = (150, 163, 184, 255)
MUTED = (110, 124, 146, 255)
MINT = (94, 234, 212, 255)
CORAL = (255, 128, 110, 255)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, img.size[0] - 1, img.size[1] - 1), radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def fit_font(draw, name, text, size, max_w):
    while size > 8:
        f = font(name, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(name, size)


def background():
    # 垂直渐变
    base = Image.new("RGB", (1, H))
    px = base.load()
    top, bot = (9, 12, 19), (17, 23, 34)
    for y in range(H):
        k = y / (H - 1)
        px[0, y] = tuple(round(top[i] + (bot[i] - top[i]) * k) for i in range(3))
    bg = base.resize((W, H)).convert("RGBA")

    # 两处柔光：上方珊瑚红（Macintosh），下方青绿（Pixel Flow）
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse((W - 560, -300, W + 360, 520), fill=(255, 96, 80, 78))
    g.ellipse((-320, H - 460, 560, H + 320), fill=(40, 210, 160, 62))
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    bg = Image.alpha_composite(bg, glow)

    # 细颗粒，压住渐变色带
    noise = Image.effect_noise((W, H), 22).convert("L")
    grain = Image.merge("RGBA", (noise, noise, noise, Image.new("L", (W, H), 14)))
    bg = Image.alpha_composite(bg, grain)
    return bg


def card(img, size, radius=26):
    w, h = size
    shot = img.convert("RGB").resize((w, h), Image.LANCZOS)
    return rounded(shot, radius)


def shadow_layer(layer, radius, blur=34, offset=(0, 20), alpha=150):
    """给整层内容投一张模糊黑影。"""
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(blur))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    black = Image.new("RGBA", layer.size, (0, 0, 0, alpha))
    sh = Image.composite(black, sh, a)
    return sh, offset


def main():
    OUT.mkdir(exist_ok=True)
    bg = background()
    d = ImageDraw.Draw(bg)

    # ---------- 抬头 ----------
    f_label = font("consolab.ttf", 25)
    d.text((M, 74), "LIVELY WALLPAPER", font=f_label, fill=MINT)
    lw = d.textlength("LIVELY WALLPAPER", font=f_label)
    d.text((M + lw + 18, 74), "/  WINDOWS 动态壁纸", font=font("msyh.ttc", 25), fill=DIM)

    f_title = font("msyhbd.ttc", 82)
    d.text((M, 118), "给 Windows 桌面", font=f_title, fill=INK)
    d.text((M, 216), "一份 1984 年的浪漫", font=f_title, fill=INK)

    f_sub = font("msyh.ttc", 30)
    sub_y = 336
    d.text((M, sub_y), "Macintosh 经典像素", font=f_sub, fill=DIM)
    w1 = d.textlength("Macintosh 经典像素", font=f_sub)
    d.text((M + w1 + 16, sub_y + 2), "×", font=font("msyhbd.ttc", 26), fill=MUTED)
    d.text((M + w1 + 44, sub_y), "Pixel Flow 极光像素流", font=f_sub, fill=DIM)

    # ---------- 两张壁纸卡片 ----------
    cw, ch = 672, 378
    cards = [
        # (来源图, x, y, 序号, 名称, 强调色)
        (ROOT / "macintosh" / "thumbnail.png", W - M - cw, 388, "01", "Macintosh · 经典像素", CORAL),
        (ROOT / "pixel-flow" / "thumbnail.png", M, 720, "02", "Pixel Flow · 极光像素流", MINT),
    ]

    f_chip_i = font("consolab.ttf", 24)
    f_chip_t = font("msyhbd.ttc", 24)

    for idx, (src, x, y, no, name, color) in enumerate(cards):
        img = Image.open(src).convert("RGB")
        c = card(img, (cw, ch))
        layer = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        layer.paste(c, (x, y))

        # 柔和阴影：整卡轮廓模糊后垫在下面
        sh = Image.new("L", bg.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((x, y + 18, x + cw - 1, y + ch + 17), 27, fill=255)
        sh = sh.filter(ImageFilter.GaussianBlur(24))
        black = Image.new("RGBA", bg.size, (0, 0, 0, 160 if idx else 125))
        bg = Image.composite(black, bg, sh)
        bg.alpha_composite(layer)

        d = ImageDraw.Draw(bg)
        # 描边
        d.rounded_rectangle((x, y, x + cw - 1, y + ch - 1), 26, outline=(255, 255, 255, 40), width=2)

        # 角标胶囊
        txt = name
        tw = d.textlength(no, font=f_chip_i) + 14 + d.textlength(txt, font=f_chip_t)
        px, py = x + 22, y + 22
        ph = 46
        pill = Image.new("RGBA", (int(tw) + 40, ph), (0, 0, 0, 0))
        pd = ImageDraw.Draw(pill)
        pd.rounded_rectangle((0, 0, pill.size[0] - 1, ph - 1), 23, fill=(8, 10, 16, 200))
        pd.rounded_rectangle((0, 0, pill.size[0] - 1, ph - 1), 23, outline=(255, 255, 255, 36), width=1)
        pd.text((18, 8), no, font=f_chip_i, fill=color)
        pd.text((18 + d.textlength(no, font=f_chip_i) + 14, 7), txt, font=f_chip_t, fill=INK)
        bg.alpha_composite(pill, (px, py))

    # ---------- 底部 ----------
    d = ImageDraw.Draw(bg)
    qr_size = 132
    qx, qy = W - M - qr_size, H - M - qr_size

    # 二维码白底卡片
    d.rounded_rectangle((qx - 14, qy - 14, qx + qr_size + 14, qy + qr_size + 14), 22, fill=(255, 255, 255, 255))

    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=8)
    qr.add_data(REPO)
    qr.make(fit=True)
    qi = qr.make_image(fill_color=(10, 12, 18), back_color=(255, 255, 255)).convert("RGB")
    qi = qi.resize((qr_size, qr_size), Image.NEAREST)
    bg.paste(qi, (qx, qy))

    # 左侧文字
    d = ImageDraw.Draw(bg)
    ty = qy + 4
    d.text((M, ty - 8), "OPEN SOURCE  ·  MIT LICENSE  ·  FREE", font=font("consolab.ttf", 22), fill=MINT)
    f_url = fit_font(d, "consolab.ttf", "github.com/xueweiyema/lively-wallpapers", 34, qx - 24 - M - 12)
    d.text((M, ty + 28), "github.com/xueweiyema/lively-wallpapers", font=f_url, fill=INK)
    d.text((M, ty + 78), "扫码看源码　·　搜索仓库 lively-wallpapers", font=font("msyh.ttc", 24), fill=DIM)

    bg.convert("RGB").save(OUT / "poster.png", optimize=True)

    # 顺带把两张动图与方形版复制/导出，方便直接发朋友圈
    for src, dst in [
        (ROOT / "macintosh" / "preview.gif", OUT / "Macintosh-动图.gif"),
        (ROOT / "pixel-flow" / "preview.gif", OUT / "PixelFlow-动图.gif"),
    ]:
        (OUT / dst.name).write_bytes(src.read_bytes())

    # 1:1 方形版（配色同上，仅裁切布局时单独排一版）
    print("poster:", (OUT / "poster.png").stat().st_size // 1024, "KB", Image.open(OUT / "poster.png").size)


if __name__ == "__main__":
    main()
