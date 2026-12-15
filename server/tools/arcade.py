# Retro piksel futbol quiz videosu ("nadir cevap = büyük gol").
# Kullanım: python3 arcade.py spec.json
# spec: { brand, color:[r,g,b], prompt, out, beats:[{kind:intro|answer|outro, name?, tier?, points?, caption, audio?, dur}] }
# 360x640 mantıksal piksel tuvale çizilir, ffmpeg ile 3 kat (1080x1920) keskin büyütülür.
import json, math, os, random, subprocess, sys, unicodedata, wave
import numpy as np
from PIL import Image, ImageDraw

W, H, S, FPS, SR = 360, 640, 3, 30, 48000

# ---------------- 5x7 piksel yazı tipi ----------------
G = {
 'A':"01110 10001 10001 11111 10001 10001 10001",'B':"11110 10001 10001 11110 10001 10001 11110",
 'C':"01111 10000 10000 10000 10000 10000 01111",'D':"11110 10001 10001 10001 10001 10001 11110",
 'E':"11111 10000 10000 11110 10000 10000 11111",'F':"11111 10000 10000 11110 10000 10000 10000",
 'G':"01111 10000 10000 10011 10001 10001 01111",'H':"10001 10001 10001 11111 10001 10001 10001",
 'I':"11111 00100 00100 00100 00100 00100 11111",'J':"00111 00010 00010 00010 00010 10010 01100",
 'K':"10001 10010 10100 11000 10100 10010 10001",'L':"10000 10000 10000 10000 10000 10000 11111",
 'M':"10001 11011 10101 10101 10001 10001 10001",'N':"10001 11001 10101 10011 10001 10001 10001",
 'O':"01110 10001 10001 10001 10001 10001 01110",'P':"11110 10001 10001 11110 10000 10000 10000",
 'Q':"01110 10001 10001 10001 10101 10010 01101",'R':"11110 10001 10001 11110 10100 10010 10001",
 'S':"01111 10000 10000 01110 00001 00001 11110",'T':"11111 00100 00100 00100 00100 00100 00100",
 'U':"10001 10001 10001 10001 10001 10001 01110",'V':"10001 10001 10001 10001 10001 01010 00100",
 'W':"10001 10001 10001 10101 10101 10101 01010",'X':"10001 10001 01010 00100 01010 10001 10001",
 'Y':"10001 10001 01010 00100 00100 00100 00100",'Z':"11111 00001 00010 00100 01000 10000 11111",
 '0':"01110 10011 10101 10101 11001 10001 01110",'1':"00100 01100 00100 00100 00100 00100 01110",
 '2':"01110 10001 00001 00110 01000 10000 11111",'3':"11110 00001 00001 01110 00001 00001 11110",
 '4':"00010 00110 01010 10010 11111 00010 00010",'5':"11111 10000 11110 00001 00001 10001 01110",
 '6':"00110 01000 10000 11110 10001 10001 01110",'7':"11111 00001 00010 00100 01000 01000 01000",
 '8':"01110 10001 10001 01110 10001 10001 01110",'9':"01110 10001 10001 01111 00001 00010 01100",
 '.':"00000 00000 00000 00000 00000 01100 01100",',':"00000 00000 00000 00000 01100 00100 01000",
 '!':"00100 00100 00100 00100 00100 00000 00100",'?':"01110 10001 00001 00110 00100 00000 00100",
 "'":"00100 00100 01000 00000 00000 00000 00000",'-':"00000 00000 00000 11111 00000 00000 00000",
 '+':"00000 00100 00100 11111 00100 00100 00000",':':"00000 01100 01100 00000 01100 01100 00000",
 '/':"00001 00010 00010 00100 01000 01000 10000",'&':"01100 10010 10100 01000 10101 10010 01101",
 '#':"01010 11111 01010 01010 11111 01010 00000",'%':"11001 11010 00010 00100 01000 01011 10011",
 '"':"01010 01010 00000 00000 00000 00000 00000",'(':"00010 00100 01000 01000 01000 00100 00010",
 ')':"01000 00100 00010 00010 00010 00100 01000",'=':"00000 00000 11111 00000 11111 00000 00000",' ':"00000 00000 00000 00000 00000 00000 00000",
}
GLYPH = {k: [r for r in v.split()] for k, v in G.items()}

def clean(t):
    t = unicodedata.normalize('NFKD', str(t)).encode('ascii', 'ignore').decode().upper()
    return ''.join(c if c in GLYPH else ' ' for c in t)

def text_w(t, sc): return len(t) * 6 * sc - sc

def draw_text(d, x, y, t, sc, col, shadow=(0, 0, 0)):
    t = clean(t)
    for pass_, c, off in ((0, shadow, sc), (1, col, 0)):
        if shadow is None and pass_ == 0: continue
        cx = x
        for ch in t:
            g = GLYPH.get(ch, GLYPH[' '])
            for ry, row in enumerate(g):
                for rx, b in enumerate(row):
                    if b == '1':
                        d.rectangle([cx + rx * sc + off, y + ry * sc + off, cx + rx * sc + sc - 1 + off, y + ry * sc + sc - 1 + off], fill=c)
            cx += 6 * sc

def draw_center(d, y, t, sc, col, shadow=(0, 0, 0)):
    t = clean(t); draw_text(d, (W - text_w(t, sc)) // 2, y, t, sc, col, shadow)

def wrap(t, sc, maxw):
    words, lines, cur = clean(t).split(), [], ''
    for w in words:
        n = (cur + ' ' + w).strip()
        if text_w(n, sc) <= maxw or not cur: cur = n
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------------- oyuncu sprite (genel, gerçek kişi değil) ----------------
SPR = {
 'run1': ["....HHHH....","...HHHHHH...","...SSSSSS...","...SSSSSS...","....SSSS....","..JJJJJJJJ..",".SJJJJJJJJS.",".SJJJJJJJJS.",".S.JJJJJJ.S.","...JJJJJJ...","...WWWWWW...","...WWWWWW...","...WW..WW...","...KK...KK..","..KK.....KK.","..BB.....BB."],
 'run2': ["....HHHH....","...HHHHHH...","...SSSSSS...","...SSSSSS...","....SSSS....","..JJJJJJJJ..",".SJJJJJJJJS.",".SJJJJJJJJS.",".S.JJJJJJ.S.","...JJJJJJ...","...WWWWWW...","...WWWWWW...","....WWWW....","....KKKK....","....KK.KK...","....BB.BB..."],
 'kick': ["....HHHH....","...HHHHHH...","...SSSSSS...","...SSSSSS...","....SSSS....","..JJJJJJJJ..","SSJJJJJJJJ..","..JJJJJJJJSS","...JJJJJJ...","...JJJJJJ...","...WWWWWW...","...WWWWWWW..","...WW...WWKK","...KK.....KB","...KK.......","...BB......."],
}
SKINS = [(241, 194, 150), (198, 134, 66), (141, 85, 36), (224, 172, 105)]
HAIRS = [(40, 30, 20), (20, 20, 20), (120, 80, 30), (200, 170, 90)]

def draw_sprite(d, x, y, name, jersey, skin, hair, sc=4):
    pal = {'H': hair, 'S': skin, 'J': jersey, 'W': (240, 240, 240), 'K': jersey, 'B': (25, 25, 25)}
    for ry, row in enumerate(SPR[name]):
        for rx, c in enumerate(row):
            if c in pal: d.rectangle([x + rx * sc, y + ry * sc, x + rx * sc + sc - 1, y + ry * sc + sc - 1], fill=pal[c])

# ---------------- sahne ----------------
GOAL = (84, 214, 276, 318)  # x0,y0,x1,y1 (kale ağzı)
SPOT = (180, 470)
TIERS = {
 'tapin':   {'label': 'TAP-IN',   'col': (120, 220, 255), 'tgt': (180, 300)},
 'volley':  {'label': 'VOLLEY',   'col': (140, 255, 140), 'tgt': (120, 262)},
 'curler':  {'label': 'CURLER',   'col': (255, 200, 80),  'tgt': (238, 236)},
 'topbins': {'label': 'TOP BINS', 'col': (255, 80, 200),  'tgt': (94, 222)},
}

rng = random.Random(7)
CROWD = [(rng.randrange(0, W // 2) * 2, 70 + rng.randrange(0, 80) * 2, rng.choice([(200, 60, 60), (230, 230, 230), (60, 90, 200), (240, 200, 60), (90, 90, 110), (150, 150, 170)])) for _ in range(1400)]

def background(d, f, accent):
    for y in range(0, 200, 4):
        c = int(8 + y * 0.12); d.rectangle([0, y, W, y + 3], fill=(c, c + 2, c + 14))
    for x, y, col in CROWD:
        if (x * 7 + y * 3 + f // 6) % 23 == 0: col = (255, 255, 255)
        d.rectangle([x, y, x + 1, y + 1], fill=col)
    for lx in (20, 340):  # projektörler
        d.rectangle([lx - 8, 14, lx + 8, 22], fill=(255, 255, 220))
    for y in range(200, H, 20):  # çim şeritleri
        d.rectangle([0, y, W, y + 19], fill=(46, 140, 58) if (y // 20) % 2 else (40, 124, 52))
    d.rectangle([0, 318, W, 320], fill=(230, 240, 230))            # kale çizgisi
    d.rectangle([40, 318, 42, 420], fill=(230, 240, 230)); d.rectangle([318, 318, 320, 420], fill=(230, 240, 230))
    d.rectangle([40, 418, 320, 420], fill=(230, 240, 230))         # ceza sahası
    d.rectangle([SPOT[0] - 2, SPOT[1] + 30, SPOT[0] + 1, SPOT[1] + 32], fill=(230, 240, 230))

def goal(d, bulge=None, amt=0):
    x0, y0, x1, y1 = GOAL
    d.rectangle([x0 - 14, y0 - 18, x1 + 14, y1], fill=(30, 60, 40))
    for gx in range(x0 - 12, x1 + 13, 6):
        for gy in range(y0 - 16, y1, 6):
            ox = oy = 0
            if bulge and amt > 0:
                dist = math.hypot(gx - bulge[0], gy - bulge[1])
                k = max(0, 1 - dist / 46) * amt
                ox, oy = int((gx - bulge[0]) * 0.0 * k), int(-6 * k)
            d.point((gx + ox, gy + oy), fill=(200, 210, 200))
    d.rectangle([x0 - 4, y0 - 4, x1 + 4, y0 - 1], fill=(250, 250, 250))  # üst direk
    d.rectangle([x0 - 4, y0 - 4, x0 - 1, y1], fill=(250, 250, 250))
    d.rectangle([x1 + 1, y0 - 4, x1 + 4, y1], fill=(250, 250, 250))

def ball(d, x, y, r=5):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 250, 250))
    d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=(20, 20, 20))
    d.point((x - 3, y - 2), fill=(20, 20, 20)); d.point((x + 3, y + 2), fill=(20, 20, 20))

def hud(d, brand, accent, prompt_i, prompt_n, goals, score):
    d.rectangle([0, 0, W, 58], fill=(10, 12, 26))
    d.rectangle([0, 58, W, 59], fill=accent)
    draw_text(d, 10, 8, brand, 2, accent)
    draw_text(d, W - 10 - text_w('GOALS', 1), 8, 'GOALS', 1, (160, 160, 190), None)
    draw_text(d, W - 10 - text_w(str(goals), 2), 20, str(goals), 2, (255, 255, 255))
    draw_text(d, 10, 30, 'SCORE', 1, (160, 160, 190), None)
    draw_text(d, 10, 40, str(score), 2, (255, 220, 80))
    if prompt_n: draw_text(d, (W - text_w(f'PROMPT {prompt_i} OF {prompt_n}', 1)) // 2, 44, f'PROMPT {prompt_i} OF {prompt_n}', 1, (120, 200, 255), None)

def caption_chunks(t):
    lines = wrap(t, 3, W - 24)
    return [lines[i:i + 2] for i in range(0, len(lines), 2)] or [[]]

def caption(d, t, accent, p=0.0):
    chunks = caption_chunks(t)
    lines = chunks[min(len(chunks) - 1, int(p * len(chunks)))]
    y = 548 - (len(lines) - 1) * 12
    for i, ln in enumerate(lines):
        draw_center(d, y + i * 26, ln, 3, (255, 255, 255) if i % 2 == 0 else accent)

# ---------------- ses efektleri ----------------
def sq(freq, dur, vol=0.25):
    t = np.arange(int(SR * dur)) / SR
    w = np.sign(np.sin(2 * np.pi * freq * t)) * vol
    env = np.minimum(1, np.minimum(t / 0.005, (dur - t) / 0.03).clip(0))
    return w * env

def bell(freq, dur, vol=0.15):
    # yumuşak, "chill" ton: sinüs + hafif üst harmonik, üstel sönüm (kare dalga gibi kulak tırmalamaz)
    t = np.arange(int(SR * dur)) / SR
    w = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t) * np.exp(-t * 6)
    env = np.minimum(1, t / 0.008) * np.exp(-t * (3.5 / max(dur, 0.05)))
    return (w * env * vol).astype(np.float32)

def lowpass(x, k=6):
    return np.convolve(x, np.ones(k) / k, mode='same').astype(np.float32)

def sfx_kick():
    t = np.arange(int(SR * .12)) / SR
    return (np.sin(2 * np.pi * (140 - 500 * t) * t) * np.exp(-t * 30) * 0.5).astype(np.float32)
def sfx_goal():
    notes = [523, 659, 784, 1047]
    return np.concatenate([bell(f, .14, .16) for f in notes] + [bell(1047, .5, .12)])
def sfx_crowd(dur, rs):
    n = int(SR * dur); x = rs.standard_normal(n)
    x = np.convolve(x, np.ones(40) / 40, mode='same') * 0.6
    env = np.sin(np.linspace(0, np.pi, n)) ** 0.7
    return x * env * 0.35

def read_wav(p):
    with wave.open(p) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = np.frombuffer(w.readframes(n), dtype='<i2').astype(np.float32) / 32768
    if ch == 2: a = a.reshape(-1, 2).mean(1)
    if sr != SR: a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a)
    return a

def ease(p): p = max(0, min(1, p)); return p * p * (3 - 2 * p)

def main():
    spec = json.load(open(sys.argv[1]))
    beats, accent, brand = spec['beats'], tuple(spec.get('color', [40, 230, 120])), spec.get('brand', 'GOAL LORE')
    starts, t = [], 0.0
    for b in beats: starts.append(t); t += b['dur']
    total = t
    nframes = int(math.ceil(total * FPS))
    answers = [b for b in beats if b['kind'] == 'answer']

    # ---- ses
    mix = np.zeros(int(SR * (total + 0.5)), dtype=np.float32)
    def put(a, at, g=1.0):
        i = int(at * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    rs = np.random.default_rng(3)
    put(sfx_crowd(total, rs) * 0.25, 0)
    for b, st in zip(beats, starts):
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), st + (b['dur'] * 0.12 if b['kind'] == 'answer' else 0.05))
        if b['kind'] == 'answer':
            put(sfx_kick(), st + b['dur'] * 0.30, 0.8)
            put(sfx_goal(), st + b['dur'] * 0.45, 0.55)
            put(sfx_crowd(1.6, rs), st + b['dur'] * 0.45, 0.9)
        if b['kind'] == 'intro': put(np.concatenate([bell(392, .12, .14), bell(523, .3, .14)]), st)
        if b['kind'] == 'countdown':
            n = 3
            for k in range(n): put(bell(660, .18, .14), st + k * b['dur'] / n)
        if b['kind'] == 'answer': put(bell(880, .15, .1), st + b['dur'] * 0.12)
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wav = spec['out'] + '.wav'
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

    # ---- görüntü: ham kareler ffmpeg'e
    ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-vf', f'scale={W * S}:{H * S}:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                           '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', spec['out']], stdin=subprocess.PIPE)
    prng = random.Random(11)
    score = goals = 0
    for f in range(nframes):
        tt = f / FPS
        bi = max(i for i, s in enumerate(starts) if s <= tt + 1e-9)
        b, p = beats[bi], (tt - starts[bi]) / max(0.01, beats[bi]['dur'])
        # tamamlanan cevapların puanı
        done = [x for x in beats[:bi] if x['kind'] == 'answer']
        score = sum(x['points'] for x in done); goals = len(done)
        img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
        shake = (0, 0)
        if b['kind'] == 'answer' and 0.45 <= p < 0.52: shake = (prng.randint(-3, 3), prng.randint(-3, 3))
        background(d, f, accent)
        tier = TIERS.get(b.get('tier'), TIERS['tapin'])
        scored = b['kind'] == 'answer' and p >= 0.45
        goal(d, tier['tgt'], (1 - min(1, (p - 0.45) / 0.15)) if scored else 0)
        if b['kind'] == 'answer':
            idx = answers.index(b) + 1
            if scored: score += int(b['points'] * ease((p - 0.45) / 0.2)); goals += 1
            # oyuncu koşu + vuruş
            skin, hair = SKINS[idx % 4], HAIRS[idx % 4]
            px = int(100 + 40 * ease(p / 0.3)); py = 418
            draw_sprite(d, px, py, 'kick' if 0.27 < p < 0.45 else ('run1' if (f // 5) % 2 else 'run2'), accent, skin, hair)
            # top
            if p < 0.3: ball(d, SPOT[0], SPOT[1] + 16)
            elif p < 0.45:
                q = ease((p - 0.3) / 0.15); tx, ty = tier['tgt']
                bx = SPOT[0] + (tx - SPOT[0]) * q; by = SPOT[1] + 16 + (ty - SPOT[1] - 16) * q - math.sin(q * math.pi) * 60
                ball(d, int(bx), int(by), int(5 - 2 * q))
            else: ball(d, tier['tgt'][0], tier['tgt'][1], 3)
            # cevap adı
            name = clean(b['name']) if p >= 0.12 else '? ? ?'
            sc = 4 if text_w(name, 4) <= W - 20 else 3 if text_w(name, 3) <= W - 20 else 2
            yb = 96 if p > 0.08 else int(60 + 36 * (p / 0.08))
            d.rectangle([0, yb - 8, W, yb + 7 * sc + 8], fill=(10, 12, 26))
            draw_center(d, yb, name, sc, (255, 255, 255))
            if scored:
                if p < 0.5 and (f // 2) % 2: d.rectangle([0, 60, W, H], outline=(255, 255, 255), width=4)
                draw_center(d, 146, tier['label'], 4, tier['col'])
                draw_center(d, 180, f"+{b['points']}", 5, (255, 230, 80))
                for k in range(26):  # konfeti
                    a = k * 2.4 + bi; r = 20 + (p - 0.45) * 260 * (0.6 + (k % 5) / 5)
                    cx, cy = tier['tgt'][0] + int(math.cos(a) * r), tier['tgt'][1] + int(math.sin(a) * r * 0.6)
                    d.rectangle([cx, cy, cx + 2, cy + 2], fill=[accent, (255, 230, 80), (255, 255, 255), tier['col']][k % 4])
            hud(d, brand, accent, idx, len(answers), goals, score)
        elif b['kind'] == 'countdown':
            ball(d, SPOT[0], SPOT[1] + 16)
            hud(d, brand, accent, 0, 0, goals, score)
            d.rectangle([14, 150, W - 14, 300], fill=(10, 12, 26)); d.rectangle([14, 150, W - 14, 153], fill=accent); d.rectangle([14, 297, W - 14, 300], fill=accent)
            lines = wrap(spec['prompt'], 2, W - 44)[:2]
            for i, ln in enumerate(lines): draw_center(d, 162 + i * 18, ln, 2, (200, 200, 220), None)
            k = min(2, int(p * 3)); q = p * 3 - k
            num = str(3 - k); sc = 9 if q < 0.15 else 8
            draw_center(d, 206, num, sc, (255, 230, 80) if k < 2 else (255, 90, 90))
            draw_center(d, 280, 'THINK FAST...', 1, accent, None)
            # geri sayım çubuğu
            d.rectangle([40, 312, 40 + int((W - 80) * (1 - p)), 318], fill=(255, 230, 80))
        else:
            ball(d, SPOT[0], SPOT[1] + 16)
            hud(d, brand, accent, 0, 0, goals, score)
            d.rectangle([14, 150, W - 14, 300], fill=(10, 12, 26)); d.rectangle([14, 150, W - 14, 153], fill=accent); d.rectangle([14, 297, W - 14, 300], fill=accent)
            if b['kind'] == 'intro':
                lines = wrap(spec['prompt'], 3, W - 44)[:3]
                for i, ln in enumerate(lines): draw_center(d, 170 + i * 28, ln, 3, (255, 255, 255))
                draw_center(d, 262, 'RARER ANSWER = BIGGER GOAL', 1, accent, None)
                if (f // 12) % 2: draw_center(d, 278, 'KICK OFF', 1, (255, 230, 80), None)
            else:
                draw_center(d, 172, 'FULL TIME', 3, (255, 230, 80))
                draw_center(d, 210, f'SCORE {sum(x["points"] for x in answers)}', 3, (255, 255, 255))
                if (f // 12) % 2: draw_center(d, 252, 'YOUR RAREST ANSWER?', 2, accent)
                draw_center(d, 276, 'COMMENT BELOW', 1, (200, 200, 220), None)
        if b.get('caption') and not (b['kind'] == 'answer' and p < 0.12): caption(d, b['caption'], accent, p if b['kind'] != 'answer' else (p - 0.12) / 0.88)
        if shake != (0, 0): img = Image.Image.transform(img, img.size, Image.AFFINE, (1, 0, shake[0], 0, 1, shake[1]))
        # ilerleme çubuğu
        ImageDraw.Draw(img).rectangle([0, H - 4, int(W * tt / total), H - 1], fill=accent)
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    if ff.wait() != 0: sys.exit('ffmpeg arcade montajı başarısız')
    os.remove(wav)
    print(json.dumps({'duration': total}))

if __name__ == '__main__':
    main()
