# Çevrimdışı seslendirme. Metin stdin'den okunur.
#   python3 local_tts.py kokoro <cikti.wav> [ses] [hiz]   (KOKORO_DIR içinde kokoro-v1.0.onnx + voices-v1.0.bin)
#   python3 local_tts.py piper  <cikti.wav> <model.onnx>
import os, sys, wave

engine, out = sys.argv[1], sys.argv[2]
text = sys.stdin.read().strip()
if not text:
    sys.exit("bos metin")

if engine == "kokoro":
    import numpy as np
    from kokoro_onnx import Kokoro
    d = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro"))
    voice = sys.argv[3] if len(sys.argv) > 3 else "am_michael"
    speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
    lang = "en-gb" if voice.startswith(("bf_", "bm_")) else "en-us"
    samples, sr = k.create(text, voice=voice, speed=speed, lang=lang)
    pcm = (np.clip(np.asarray(samples), -1, 1) * 32767).astype("<i2").tobytes()
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)
elif engine == "piper":
    from piper import PiperVoice
    v = PiperVoice.load(sys.argv[3])
    with wave.open(out, "wb") as w:
        (v.synthesize_wav if hasattr(v, "synthesize_wav") else v.synthesize)(text, w)
else:
    sys.exit("bilinmeyen motor: " + engine)
