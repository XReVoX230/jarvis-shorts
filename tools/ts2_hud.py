# 16:9 uzun video: altyazıyı yataya çevirir + sol üste can barı ve yıl/yaş ekler.
# python3 tools/ts2_hud.py subs.ass hud.json out.ass   hud.json: {"start":f,"end":f,"hp":[[kare,yüzde],...],"age":[[kare,"1880 · AGE 0"],...]}
import json, re, sys
L = open(sys.argv[1]).read(); H = json.load(open(sys.argv[2])); F = 30
L = L.replace("PlayResX: 1080", "PlayResX: 1920").replace("PlayResY: 1920", "PlayResY: 1080").replace("pos(540,1240)", "pos(960,975)")
L = re.sub(r"Anton,\d+,", "Anton,82,", L)
def ts(f): x = max(0, (f - 1) / F); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
W, HH, X, Y = 430, 34, 128, 52
def box(w, h): return f"m 0 0 l {w} 0 l {w} {h} l 0 {h}"
ev = []; a, b = H["start"], H["end"]
def add(layer, f0, f1, tag, txt): ev.append(f"Dialogue: {layer},{ts(f0)},{ts(f1)},C,,0,0,0,,{{{tag}}}{txt}")
base = "\\an7\\shad0"
add(5, a, b, f"{base}\\pos({X-6},{Y-6})\\bord3\\3c&H000000&\\1c&H241A18&\\p1", box(W + 12, HH + 12))
def col(p): return "&H5AD84C&" if p > 60 else ("&H28B4FF&" if p > 30 else "&H3A3AF0&")
hp = H["hp"]
for i, (f, p) in enumerate(hp):
    e = hp[i + 1][0] if i + 1 < len(hp) else b; q = hp[i - 1][1] if i else p
    if q > p: add(6, f, min(e, f + 24), f"{base}\\pos({X},{Y})\\bord0\\1c&HFFFFFF&\\fscx{q}\\t(120,700,\\fscx{p})\\p1", box(W, HH))       # beyaz iz
    add(7, f, e, f"{base}\\pos({X},{Y})\\bord0\\1c{col(p)}\\fscx{q}\\t(0,140,\\fscx{p})\\p1", box(W, HH))
    if q > p: add(9, f, min(e, f + 36), f"\\an4\\move({X+W+24},{Y+HH//2},{X+W+24},{Y+HH//2-18})\\fs46\\bord4\\1c&H4040FF&\\fad(60,250)", f"-{q-p}")
heart = "m 32 60 l 4 30 b -8 10 14 -8 32 12 b 50 -8 72 10 60 30 l 32 60"
beat = "".join(f"\\t({k*900},{k*900+120},\\fscx112\\fscy112)\\t({k*900+120},{k*900+320},\\fscx100\\fscy100)" for k in range(int((b - a) / F / .9) + 1))
add(8, a, b, f"\\an5\\pos(84,{Y+HH//2})\\bord4\\3c&H000000&\\1c&H4030F0&{beat}\\p1", heart)
for i, (f, t) in enumerate(H["age"]):
    e = H["age"][i + 1][0] if i + 1 < len(H["age"]) else b
    add(8, f, e, f"\\an7\\pos({X-4},{Y+HH+12})\\fs58\\bord4\\1c&HFFFFFF&\\fad(150,0)", t)
open(sys.argv[3], "w").write(L.rstrip("\n") + "\n" + "\n".join(ev) + "\n")
