# Kısa klip sesini yazıya döker: python3 transcribe.py <ses.wav> [dil]
# Çıktı (stdout): JSON {"text": "...", "segments": [{"s":0.0,"e":1.2,"t":"..."}]}
import sys, json, os
from faster_whisper import WhisperModel

audio = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else 'en'
name = os.environ.get('WHISPER_MODEL', 'base.en' if lang == 'en' else 'base')
model = WhisperModel(name, device='cpu', compute_type='int8', cpu_threads=2,
                     download_root=os.environ.get('WHISPER_DIR', '/tmp/whisper'))
segs, _ = model.transcribe(audio, language=lang, beam_size=1, vad_filter=True)
out = [{'s': round(s.start, 2), 'e': round(s.end, 2), 't': s.text.strip()} for s in segs]
print(json.dumps({'text': ' '.join(x['t'] for x in out), 'segments': out}, ensure_ascii=False))
