import json, os, subprocess, sys, wave
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
durs = []
def at(key, i, default):  # cümleye özel ayar: speeds / pitches / voices listeleri (boşsa genel ayar)
    v = cfg.get(key) or []
    return v[i] if i < len(v) and v[i] else default
for i, line in enumerate(cfg["beats"]):
    f = f"{out}/b{i}.wav"
    subprocess.run([sys.executable, "server/tools/local_tts.py", "kokoro", f, at("voices", i, cfg.get("voice", "am_michael")), str(at("speeds", i, cfg.get("speed", 1.0)))], input=line.encode(), check=True)
    if cfg.get("tempo"):  # sessizlik kırp + hızlandır (eskiden yerelde yapılıyordu)
        tmp = f + ".tmp.wav"
        af = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
              f"atempo={cfg['tempo']}")
        pt = at("pitches", i, 1.0)
        if pt != 1.0: af += f",asetrate={int(24000 * pt)},aresample=24000,atempo={1 / pt:.4f}"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f, "-af", af, "-ar", "24000", "-ac", "1", tmp], check=True)
        os.replace(tmp, f)
    with wave.open(f) as w: durs.append(round(w.getnframes() / w.getframerate(), 3))
json.dump({"beats": cfg["beats"], "durs": durs, "gaps": cfg.get("gaps", [])}, open(f"{out}/durs.json", "w"), indent=1)
print(durs, sum(durs))
