# Kelime gruplu büyük altyazı (ASS). python3 tools/ts2_subs.py timing.json durs.json out.ass [ANAHTAR,KELIMELER]
import json, re, sys
T = json.load(open(sys.argv[1])); D = json.load(open(sys.argv[2])); out = sys.argv[3]
KEY = {"AIR", "RUBBER", "DOZENS", "SPEAKERS", "FAKE", "SKY", "WRONG", "SECRET", "FIFTY", "NAME", "GHOST", "ARMY.", "AIR.", "RUBBER.", "FIGHT.", "YEARS.", "IT?"}
if len(sys.argv) > 4: KEY = {k.strip().upper() for k in sys.argv[4].split(",")}
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Anton,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,7,4,5,60,60,0,1
"""
ev = ["[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for i, (line, st, du) in enumerate(zip(D["beats"], T["starts"], D["durs"])):
    words = line.replace("...", "…").split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 3 or w.endswith((".", ",", "…", "?")):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    tot = sum(len(" ".join(g)) + 4 for g in groups); t = st
    for g in groups:
        d = du * (len(" ".join(g)) + 4) / tot
        txt = []
        for w in g:
            W = w.upper()
            txt.append("{\\c&H00D7FF&}" + W + "{\\c&HFFFFFF&}" if W.strip("…") in KEY or W in KEY else W)
        pop = "{\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}"
        ev.append(f"Dialogue: 0,{ts(t)},{ts(t + d)},C,,0,0,0,,{{\\pos(540,1240)}}{pop}{' '.join(txt)}")
        t += d
open(out, "w").write(hdr + "\n" + "\n".join(ev) + "\n")
print(len(ev) - 2, "satir")
