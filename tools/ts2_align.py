# WhisperX forced alignment: senaryo metni bilindiği için ASR yok, sadece kelime zamanları.
# Rakamlar seste okunduğu gibi yazıya çevrilip hizalanır (2012 -> twenty twelve), sonra asıl kelimeye geri eşlenir.
# python3 tools/ts2_align.py <ses_klasoru>   (durs.json + bN.wav okur, words.json yazar)
import json, re, sys, wave
from num2words import num2words
d = sys.argv[1]
D = json.load(open(f"{d}/durs.json"))

def spoken(tok):
    """Bir senaryo kelimesini seste okunduğu biçimde alt kelimelere çevirir."""
    core = re.sub(r"[^\w']", "", tok.replace(",", "")) if re.search(r"\d", tok) else tok
    if re.fullmatch(r"\d+", core or ""):
        n = int(core)
        if 1100 <= n <= 2099 and "," not in tok:
            txt = num2words(n, to="year")
        else:
            txt = num2words(n)
        return re.sub(r"[-,]", " ", txt).split()
    return [tok]

import whisperx
dev = "cpu"
model, meta = whisperx.load_align_model(language_code="en", device=dev)
out = []
for i, line in enumerate(D["beats"]):
    f = f"{d}/b{i}.wav"
    with wave.open(f) as w: dur = w.getnframes() / w.getframerate()
    toks = line.replace("...", "…").split()
    subs, owner = [], []
    for k, t in enumerate(toks):
        for s in spoken(t):
            subs.append(s); owner.append(k)
    audio = whisperx.load_audio(f)
    res = whisperx.align([{"text": " ".join(subs), "start": 0.0, "end": dur}], model, meta, audio, dev, return_char_alignments=False)
    ws = res.get("word_segments", [])
    times = [(x.get("start"), x.get("end")) for x in ws]
    if len(times) != len(subs):  # beklenmedik bölünme: oransal yedek
        times = [(None, None)] * len(subs)
    words = []
    for k, t in enumerate(toks):
        idx = [j for j, o in enumerate(owner) if o == k]
        st = [times[j][0] for j in idx if times[j][0] is not None]
        en = [times[j][1] for j in idx if times[j][1] is not None]
        words.append({"w": t, "s": min(st) if st else None, "e": max(en) if en else None})
    for k, x in enumerate(words):  # boşlukları komşulardan doldur
        if x["s"] is None:
            prev = next((words[j]["e"] for j in range(k - 1, -1, -1) if words[j]["e"] is not None), 0.0)
            nxt = next((words[j]["s"] for j in range(k + 1, len(words)) if words[j]["s"] is not None), dur)
            x["s"] = prev; x["e"] = nxt if nxt > prev else prev + 0.2
    out.append([{"w": x["w"], "s": round(float(x["s"]), 3), "e": round(float(x["e"]), 3)} for x in words])
    print(i, len(words), "kelime |", " ".join(f"{x['w']}@{x['s']:.2f}" for x in out[-1][:8]))
json.dump({"beats": D["beats"], "words": out}, open(f"{d}/words.json", "w"), indent=1)
