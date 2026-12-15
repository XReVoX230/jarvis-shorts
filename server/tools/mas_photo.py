#!/usr/bin/env python3
"""MAŞ ürün fotoğrafı: ölçer, otomatik düzenler, Instagram boyutuna getirir.
Kullanım: mas_photo.py giris.jpg cikti.jpg logo.png  -> stdout'a JSON ölçümler
"""
import sys, json
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageStat

src, out, logo_path = sys.argv[1], sys.argv[2], sys.argv[3]
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
W, H = im.size

def measure(img):
    g = img.convert('L')
    st = ImageStat.Stat(g)
    bright = st.mean[0]                    # 0-255
    contrast = st.stddev[0]                # dağılım
    small = g.resize((512, int(512 * g.height / g.width)))
    edges = ImageStat.Stat(small.filter(ImageFilter.FIND_EDGES))
    sharp = edges.var[0]                   # düşükse bulanık
    r, gg, b = ImageStat.Stat(img).mean
    cast = 'sari' if (r + gg) / 2 - b > 22 else 'mavi' if b - (r + gg) / 2 > 18 else None
    hist = g.histogram(); n = sum(hist)
    clip_hi = sum(hist[250:]) / n; clip_lo = sum(hist[:5]) / n
    return dict(parlaklik=round(bright), kontrast=round(contrast), netlik=round(sharp), renk=cast,
                patlak=round(clip_hi * 100, 1), karanlik=round(clip_lo * 100, 1))

before = measure(im)

# --- Düzenleme ---
e = ImageOps.autocontrast(im, cutoff=0.6)
if before['parlaklik'] < 105:   # karanlık -> aç
    gamma = 0.75 if before['parlaklik'] < 80 else 0.87
    e = e.point(lambda v: int(255 * ((v / 255) ** gamma)))
elif before['parlaklik'] > 190:  # aşırı parlak -> kıs
    e = e.point(lambda v: int(255 * ((v / 255) ** 1.12)))
if before['renk'] == 'sari':     # sarı ampul ışığını nötrle
    r, g, b = e.split(); b = b.point(lambda v: min(255, int(v * 1.08))); r = r.point(lambda v: int(v * 0.96)); e = Image.merge('RGB', (r, g, b))
elif before['renk'] == 'mavi':
    r, g, b = e.split(); r = r.point(lambda v: min(255, int(v * 1.06))); b = b.point(lambda v: int(v * 0.95)); e = Image.merge('RGB', (r, g, b))
e = ImageEnhance.Color(e).enhance(1.08)
e = e.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=3))

# --- 4:5 Instagram kare (1080x1350): ürün kesilmesin, boşluk bulanık arka planla dolsun ---
TW, TH = 1080, 1350
ratio = e.width / e.height
if abs(ratio - TW / TH) < 0.06:
    canvas = ImageOps.fit(e, (TW, TH), Image.LANCZOS)
else:
    bg = ImageOps.fit(e, (TW, TH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    fg = ImageOps.contain(e, (TW, TH), Image.LANCZOS)
    bg.paste(fg, ((TW - fg.width) // 2, (TH - fg.height) // 2))
    canvas = bg

# --- Küçük logo (sağ alt) ---
try:
    lg = Image.open(logo_path).convert('RGBA')
    lw = 190; lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
    a = lg.split()[3].point(lambda v: int(v * 0.85)); lg.putalpha(a)
    c = canvas.convert('RGBA'); c.alpha_composite(lg, (TW - lw - 28, TH - lg.height - 24)); canvas = c.convert('RGB')
except Exception:
    pass

canvas.save(out, quality=90, optimize=True)
print(json.dumps(dict(once=before, sonra=measure(canvas), boyut=[W, H])))
