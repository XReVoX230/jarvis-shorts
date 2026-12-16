import json, os, subprocess, sys, wave
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
durs = []
for i, line in enumerate(cfg["beats"]):
    f = f"{out}/b{i}.wav"
    subprocess.run([sys.executable, "server/tools/local_tts.py", "kokoro", f, cfg.get("voice", "am_michael"), str(cfg.get("speed", 1.0))], input=line.encode(), check=True)
    with wave.open(f) as w: durs.append(round(w.getnframes() / w.getframerate(), 3))
json.dump({"beats": cfg["beats"], "durs": durs}, open(f"{out}/durs.json", "w"), indent=1)
print(durs, sum(durs))
