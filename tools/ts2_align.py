# WhisperX forced alignment: senaryo metni zaten bilindiği için ASR yok, sadece kelime zamanları.
# python3 tools/ts2_align.py <ses_klasoru>   (durs.json + bN.wav okur, words.json yazar)
import json, os, re, sys, wave
d = sys.argv[1]
D = json.load(open(f"{d}/durs.json"))
import whisperx
dev = "cpu"
model, meta = whisperx.load_align_model(language_code="en", device=dev)
out = []
for i, line in enumerate(D["beats"]):
    f = f"{d}/b{i}.wav"
    with wave.open(f) as w: dur = w.getnframes() / w.getframerate()
    audio = whisperx.load_audio(f)
    res = whisperx.align([{"text": line, "start": 0.0, "end": dur}], model, meta, audio, dev, return_char_alignments=False)
    ws = []
    for x in res.get("word_segments", []):
        ws.append({"w": x.get("word", ""), "s": x.get("start"), "e": x.get("end")})
    # zaman damgası olmayan kelimeler (sayılar vb.): komşulardan doldur
    for k, x in enumerate(ws):
        if x["s"] is None:
            prev = next((ws[j]["e"] for j in range(k - 1, -1, -1) if ws[j]["e"] is not None), 0.0)
            nxt = next((ws[j]["s"] for j in range(k + 1, len(ws)) if ws[j]["s"] is not None), dur)
            x["s"], x["e"] = prev, (prev + nxt) / 2 if nxt > prev else prev + 0.2
    out.append([{"w": x["w"], "s": round(float(x["s"]), 3), "e": round(float(x["e"]), 3)} for x in ws])
    print(i, len(ws), "kelime", [x["w"] for x in ws][:6])
json.dump({"beats": D["beats"], "words": out}, open(f"{d}/words.json", "w"), indent=1)
