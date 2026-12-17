#!/usr/bin/env python3
"""Landing sayfası görselleri: oyunun sprite atlası, menü ikonları ve mağaza görsellerinden üretilir.
Çalıştır (Clicker klasöründen): python3 landing/tools/make_assets.py
Çıktı: landing/img/  (+ landing/fonts/)"""
import json, os, re, shutil
from PIL import Image

LAND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(LAND)
GAME = os.path.join(ROOT, "game")
STORE = os.path.join(ROOT, "store")
IMG = os.path.join(LAND, "img")
os.makedirs(IMG, exist_ok=True)
os.makedirs(os.path.join(LAND, "fonts"), exist_ok=True)

atlas = json.load(open(os.path.join(GAME, "assets/sprites/atlas.json")))
sheet = Image.open(os.path.join(GAME, "assets/sprites/buildings.png")).convert("RGBA")


def frame(key, i):
    x, y, w, h, ox, oy = atlas["rects"][atlas["sprites"][key][i]]
    c = Image.new("RGBA", (32, 64))
    c.paste(sheet.crop((x, y, x + w, y + h)), (ox, oy))
    return c


def strip(key, name):
    """24 kareli yatay şerit (her kare 32x64); CSS steps() ile oynatılır. Ortak sınır kutusuna kırpılır."""
    n = len(atlas["sprites"][key])
    fr = [frame(key, i) for i in range(n)]
    box = None
    for f in fr:
        b = f.getbbox()
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    w, h = box[2] - box[0], box[3] - box[1]
    out = Image.new("RGBA", (w * n, h))
    for i, f in enumerate(fr):
        out.paste(f.crop(box), (i * w, 0))
    out.save(os.path.join(IMG, name + ".png"), optimize=True)
    return {"w": w, "h": h, "n": n}


meta = {}
for key, name in [("dc4/3/work", "dc4"), ("cooler4/3/work", "cooler4"), ("turbine/3/work", "turbine"),
                  ("solar/3/work", "solar"), ("campus3/3/work", "campus3"), ("dc3/3/work", "dc3"),
                  ("fusion/3/work", "fusion"), ("dc4/3/fire", "dc4fire")]:
    meta[name] = strip(key, name)
json.dump(meta, open(os.path.join(IMG, "sprites.json"), "w"), indent=1)

# Menü ikonları (scripts/ui/style.gd ICONS / ICON_COLORS): oyunla aynı pikseller
src = open(os.path.join(GAME, "scripts/ui/style.gd"), encoding="utf-8").read()
colors = dict(re.findall(r'"(\w)":\s*"([0-9a-fA-F]{6,8})"', src[src.index("const ICON_COLORS"):src.index("}", src.index("const ICON_COLORS"))]))
icons_src = src[src.index("const ICONS"):src.index("const ICON_COLORS")]
for name in ["build", "research", "bonus", "sell", "arch"]:   # oyundaki şerit ikonları (Bonus = hediye kutusu)
    m = re.search(r'"%s":\s*\[(.*?)\]' % name, icons_src, re.S)
    rows = re.findall(r'"([^"]+)"', m.group(1))
    im = Image.new("RGBA", (len(rows[0]), len(rows)))
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in colors:
                h = colors[ch]
                a = int(h[6:8], 16) if len(h) == 8 else 255
                im.putpixel((x, y), (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a))
    im.save(os.path.join(IMG, "ui_%s.png" % name))

# Mağaza görselleri ve ekran görüntüleri (her dil 5 ekran, 540x960 webp)
Image.open(os.path.join(STORE, "feature_1024x500.png")).save(os.path.join(IMG, "hero.png"), optimize=True)
ic = Image.open(os.path.join(STORE, "icon_512.png"))
ic.resize((192, 192), Image.LANCZOS).save(os.path.join(IMG, "icon.png"))
ic.resize((64, 64), Image.LANCZOS).save(os.path.join(IMG, "favicon.png"))
for lang in ["tr", "en", "es", "pt", "ru"]:
    for i in [1, 2, 3, 4, 6]:
        im = Image.open(os.path.join(STORE, "screens", lang, "%d.png" % i)).convert("RGB")
        im.resize((540, 960), Image.LANCZOS).save(os.path.join(IMG, "shot_%s_%d.webp" % (lang, i)), quality=86)
        # tam ekran görüntüleyici için (dokununca açılır): 1080x1920
        im.resize((1080, 1920), Image.LANCZOS).save(os.path.join(IMG, "shot_%s_%d_full.webp" % (lang, i)), quality=85)

shutil.copy(os.path.join(GAME, "assets/fonts/NotoSans-SemiBold.ttf"), os.path.join(LAND, "fonts"))
shutil.copy(os.path.join(GAME, "assets/fonts/NotoSans-Bold.ttf"), os.path.join(LAND, "fonts"))
shutil.copy(os.path.join(GAME, "assets/fonts/LICENSE-Noto.txt"), os.path.join(LAND, "fonts"))
# privacy.html ve terms.html: landing/tools/legal_pages.py üretir
print("landing görselleri:", IMG)
