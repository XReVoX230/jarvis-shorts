# Alex ses testi: her duygu modunda bir cümle (Kokoro + voicefx) -> ci/test/alex_ses_test.wav
import os, subprocess, sys, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEED = {'calm': 0.88, 'uneasy': 0.84, 'whisper': 0.8, 'panic': 1.0, 'shock': 0.8}
LINES = [('calm', "I was home alone that night. The house was quiet... too quiet."),
         ('uneasy', "Then my phone buzzed. A message... from a number I didn't know."),
         ('whisper', "I hid under the bed... and held my breath."),
         ('shock', "Then someone knocked. Three times."),
         ('panic', "I ran. I didn't look back. I just ran!")]
voice = sys.argv[1] if len(sys.argv) > 1 else 'am_michael'
if voice.startswith('anlat:'):  # sakin, düz anlatıcı örneği (efektsiz)
    v = voice.split(':', 1)[1]; o = os.path.join(ROOT, f'ci/test/anlat_{v}.wav'); os.makedirs(os.path.dirname(o), exist_ok=True)
    t = "He bought twelve thousand cups of pudding. And no, he wasn't hungry. You see, the company had made one tiny mistake. On the label. And he was the only man in the store, doing the math."
    subprocess.run([sys.executable, os.path.join(ROOT, 'server/tools/local_tts.py'), 'kokoro', o, v, '1.08'], input=t, text=True, check=True); sys.exit(0)
if voice == 'fb':  # Goal Lore anlatıcısı: gizemli -> merak -> heyecan -> sakin
    voice = 'bm_george'; SPEED = {'mystery': 0.9, 'build': 0.96, 'hype': 1.06, 'calm': 0.98}
    LINES = [('mystery', "Nobody talks about this goalkeeper... but they should."),
             ('build', "He took every free kick. Every penalty. Season after season."),
             ('hype', "And then... he scored his one hundred and thirty first goal!"),
             ('calm', "A keeper with more goals than most strikers. Could you name him?")]
elif voice.startswith('goat:'):  # GOAT spiker testi: goat:<kokoro sesi>
    voice = voice.split(':', 1)[1]; SPEED = {'arena': 1.1, 'hype': 1.12}
    LINES = [('arena', "Messi versus Ronaldo... but this time, the numbers decide!"),
             ('arena', "Ballon d'Or? Messi with EIGHT... Ronaldo with five!"),
             ('hype', "Champions League titles? Ronaldo strikes back! Five to four!"),
             ('arena', "So... who's the GOAT? Comment ten or seven!")]
elif voice == 'phone':  # Alex cümle + telefona düşen mesajı tedirgin okuyor
    voice = 'am_michael'; SPEED = {'calm': 0.88, 'uneasy': 0.78}
    LINES = [('calm', "Then my phone lit up. A new message."), ('uneasy', "I can see you. Don't turn around.")]
parts, sr = [], 24000
for i, (m, txt) in enumerate(LINES):
    raw, fx = f'/tmp/v{i}_raw.wav', f'/tmp/v{i}.wav'
    subprocess.run([sys.executable, os.path.join(ROOT, 'server/tools/local_tts.py'), 'kokoro', raw, voice, str(SPEED[m])], input=txt, text=True, check=True)
    subprocess.run([sys.executable, os.path.join(ROOT, 'server/tools/voicefx.py'), raw, fx, m], check=True)
    with wave.open(fx) as w:
        sr = w.getframerate(); parts.append(np.frombuffer(w.readframes(w.getnframes()), '<i2'))
    parts.append(np.zeros(int(sr * (0.5 if len(LINES) == 2 else 0.7)), '<i2'))
os.makedirs(os.path.join(ROOT, 'ci/test'), exist_ok=True)
with wave.open(os.path.join(ROOT, f'ci/test/ses_test_{(sys.argv[1] if len(sys.argv) > 1 else voice).replace(":", "_")}.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.concatenate(parts).tobytes())
print('tamam', voice)
