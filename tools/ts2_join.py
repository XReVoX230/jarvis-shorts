# Uzun video bölümlerini birleştir: python3 tools/ts2_join.py join.json   {"dir":..,"parts":[{"video":..,"ass":..,"sfx":..,"frames":n}],"out_ass":..,"out_sfx":..,"out_list":..}
import json, re, sys
J = json.load(open(sys.argv[1])); off = 0; ev = []; head = None; fx = []; quiet = []; mus = .5
def sh(t, o): h, m, s = t.split(":"); x = int(h) * 3600 + int(m) * 60 + float(s) + o; return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
for p in J["parts"]:
    a = open(p["ass"]).read(); i = a.index("Dialogue:")
    if head is None: head = a[:i]
    for l in a[i:].splitlines():
        m = re.match(r"Dialogue: (\d+),([^,]+),([^,]+),(.*)", l)
        if m: ev.append(f"Dialogue: {m[1]},{sh(m[2], off/30)},{sh(m[3], off/30)},{m[4]}")
    s = json.load(open(p["sfx"])); fx += [[e[0], e[1] + off, *e[2:]] for e in s["fx"]]; quiet += [[q[0] + off, q[1] + off, q[2]] for q in s.get("quiet", [])]; off += p["frames"]
open(J["out_ass"], "w").write(head + "\n".join(ev) + "\n"); json.dump({"fps": 30, "music": mus, "quiet": quiet, "fx": fx}, open(J["out_sfx"], "w"))
open(J["out_list"], "w").write("".join(f"file '{p['video']}'\n" for p in J["parts"])); print("toplam kare", off, "olay", len(ev), "efekt", len(fx))
