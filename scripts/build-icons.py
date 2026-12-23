"""@twig の画像を書き出す。

元の絵（.ghost/materials/icons/*.jpg、各アプリのアイコンの元の絵と同じもの）から、
白い地だけを抜いた WebP と、サイト自身のアイコンを作る。絵は描き直さず、色も変えない。
リンクを共有したときの画像（assets/og.jpg、1200×630）は、バナー（.ghost/materials/twig-banner.jpg）の
紙の地とワードマークの上に、8つのアイコンを4つずつ2段に並べて作る。

    python3 scripts/build-icons.py

必要なもの：Pillow と NumPy。
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '.ghost' / 'materials' / 'icons'
OUT = ROOT / 'assets' / 'icons'
APPS = ['contact', 'message', 'post', 'relay',
        'calendar', 'photos', 'invitation', 'emoji']  # 並び順は foundation.family
VOICE = 'ghost'  # ゴースト：8つを声で動かす。ギャラリーには入れず、専用の帯に置く（foundation.family）
SITE_ICON = ROOT / '.ghost' / 'materials' / 'twig-icon.jpg'  # サイト自身のアイコンの元の絵（粘土の小枝、foundation.icons）
SITE_ICON_TILE = (280, 280, 744, 744)   # 元の絵（1024×1024）の中の、粘土の板の内側。角丸はOSが付ける
SITE_ICON_SMALL = (300, 300, 724, 724)  # ファビコン用。小さくても枝が読めるよう、板の縁を落とす
SIZES = [256, 512]


def cut_out(path: Path, shadow: bool = True) -> Image.Image:
    """白い地を透明にする。粘土は不透明のまま、影は半透明の灰色として残す。

    shadow=False は黒い地に置く絵（ゴーストの帯）用。灰色の影は黒の上で白っぽく浮くので落とし、
    白い地がにじんだ縁も1段多く削る。
    """
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    mn = a.min(2)
    sat = a.max(2) - mn
    # 影なしでは、色のない暗い所（板の下の影）を粘土に数えない
    core = Image.fromarray((((sat >= 12) | ((mn < 150) & shadow)) * 255).astype(np.uint8))
    core = core.filter(ImageFilter.MedianFilter(5))
    w, h = core.size
    for xy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if core.getpixel(xy) == 0:
            ImageDraw.floodfill(core, xy, 128)
    obj = Image.fromarray(((np.asarray(core) != 128) * 255).astype(np.uint8))
    obj = obj.filter(ImageFilter.MinFilter(3 if shadow else 7)).filter(ImageFilter.GaussianBlur(1.2))
    k = np.asarray(obj).astype(np.float32)[..., None] / 255
    if not shadow:
        return Image.fromarray(np.dstack([a, k[..., 0] * 255]).astype(np.uint8), 'RGBA')
    shadow_a = np.clip((255 - mn) / 255 * 1.15 - 0.02, 0, 1)
    gray = np.clip(255 - (255 - a.mean(2)) / np.maximum(shadow_a, 1e-3), 0, 255)
    rgb = a * k + np.stack([gray] * 3, 2) * (1 - k)
    alpha = k[..., 0] + shadow_a * (1 - k[..., 0])
    return Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), 'RGBA')


def site_icon(size: int) -> Image.Image:
    """サイトのアイコン：粘土の小枝の板の内側を正方形に切る。透過しない（角丸はOSが付ける）。"""
    return Image.open(SITE_ICON).convert('RGB').crop(SITE_ICON_TILE).resize((size, size), Image.LANCZOS)


def favicon(size: int) -> Image.Image:
    """タブのアイコン：板の縁を落として枝を大きくし、角を丸く透かす（タブには角丸が付かないため）。"""
    big = size * 8
    im = Image.open(SITE_ICON).convert('RGB').crop(SITE_ICON_SMALL).resize((big, big), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, big - 1, big - 1), radius=round(big * 0.22), fill=255)
    im.putalpha(mask)
    return im.resize((size, size), Image.LANCZOS)


def og_image(icons: dict) -> Image.Image:
    """共有したときの画像：バナーのアイコンの帯を紙の地でならし、8つのアイコンを4つずつ2段に置いて、1200×630に切る。"""
    banner = Image.open(ROOT / '.ghost' / 'materials' / 'twig-banner.jpg').convert('RGB')
    a = np.asarray(banner).astype(np.float32)
    # アイコンの帯（ワードマークより右）を、上と下の紙の色で縦にならす。紙の粒は少しぼかして残す。
    x0, y0, y1 = 400, 215, 540
    top = np.asarray(Image.fromarray(a[y0 - 12:y0].astype(np.uint8)).filter(ImageFilter.BoxBlur(6))).astype(np.float32).mean(0)
    bot = np.asarray(Image.fromarray(a[y1:y1 + 12].astype(np.uint8)).filter(ImageFilter.BoxBlur(6))).astype(np.float32).mean(0)
    t = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:] = (top[None, x0:] * (1 - t) + bot[None, x0:] * t)
    canvas = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    cell, gap = 196, 10
    left, top_y = 430, (canvas.height - 2 * cell - gap) // 2
    for i, name in enumerate(APPS):
        im = icons[name].resize((cell, cell), Image.LANCZOS)
        canvas.alpha_composite(im, (left + (i % 4) * (cell + gap), top_y + (i // 4) * (cell + gap)))
    canvas = canvas.convert('RGB')
    w, h = 1200, round(canvas.height * 1200 / canvas.width)
    canvas = canvas.resize((w, h), Image.LANCZOS)
    cut = (h - 630) // 2
    return canvas.crop((0, cut, w, cut + 630))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    icons = {name: cut_out(SRC / f'{name}.jpg') for name in APPS}
    for name, im in {**icons, VOICE: cut_out(SRC / f'{VOICE}.jpg', shadow=False)}.items():
        for s in SIZES:
            im.resize((s, s), Image.LANCZOS).save(OUT / f'{name}-{s}.webp', 'WEBP', quality=88, method=6)
    site_icon(180).save(ROOT / 'apple-touch-icon.png', optimize=True)
    site_icon(192).save(OUT / 'twig-192.png', optimize=True)
    site_icon(512).save(OUT / 'twig-512.png', optimize=True)
    favicon(32).save(ROOT / 'favicon.png', optimize=True)
    og_image(icons).save(ROOT / 'assets' / 'og.jpg', 'JPEG', quality=86, optimize=True, progressive=True)
    # 絵が変わったら、ページが読む URL の ?v= も変える（前に来た人に古い絵を見せない）
    subprocess.run([sys.executable, str(ROOT / 'scripts' / 'stamp-assets.py')], check=True)


if __name__ == '__main__':
    main()
