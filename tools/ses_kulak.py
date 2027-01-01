# Bedava "kulak": ne anlaşılıyor (Whisper), ne kadar doğal (UTMOS 1-5), hangi duygu. python ses_kulak.py <klasor> <rapor.json>
import sys, json, re, difflib, traceback
import librosa, torch
D, O = sys.argv[1:3]; T = json.load(open(D+'/durs.json'))['beats']; R = {"beats": []}
from faster_whisper import WhisperModel
W = WhisperModel("small.en", device="cpu", compute_type="int8"); nz = lambda s: re.sub(r"[^a-z0-9' ]", "", s.lower().replace("-", " ")).split()
def asr(f):
    s, _ = W.transcribe(librosa.load(f, sr=16000)[0], beam_size=5, word_timestamps=True, condition_on_previous_text=False); w = [x for g in s for x in (g.words or [])]
    return " ".join(x.word.strip() for x in w), [(x.word.strip(), round(x.start, 2), round(x.probability, 2)) for x in w]
mos = emo = None
try: mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
except Exception: R["mos_hata"] = traceback.format_exc()[-400:]
try:
    from transformers import pipeline; emo = pipeline("audio-classification", model="superb/wav2vec2-base-superb-er")
except Exception: R["duygu_hata"] = traceback.format_exc()[-400:]
def say(f, txt):
    t, w = asr(f); a, sr = librosa.load(f, sr=16000); r = dict(duyulan=t, benzer=round(difflib.SequenceMatcher(None, nz(txt), nz(t)).ratio(), 2), zayif=[x for x in w if x[2] < .5])
    if mos is not None: r["dogal"] = round(float(mos(torch.from_numpy(a)[None], 16000)), 2)
    if emo is not None: r["duygu"] = {x["label"]: round(x["score"], 2) for x in emo({"raw": a, "sampling_rate": 16000}, top_k=4)}
    return r
for i, t in enumerate(T): R["beats"].append(dict(i=i, metin=t, duz=say(f"{D}/duz_b{i}.mp3", t), duygulu=say(f"{D}/duygu_b{i}.mp3", t)))
import os; A = " ".join(T)
for F in ("final", "final2"):
    if not os.path.exists(f"{D}/{F}.mp3"): continue
    t, w = asr(f"{D}/{F}.mp3"); R[F] = dict(duyulan=t, benzer=round(difflib.SequenceMatcher(None, nz(A), nz(t)).ratio(), 3), zayif=[x for x in w if x[2] < .5])
json.dump(R, open(O, "w"), ensure_ascii=False, indent=1); print("RAPOR"+json.dumps(R, ensure_ascii=False))
