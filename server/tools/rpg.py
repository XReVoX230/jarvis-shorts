# Interaktif retro piksel RPG bölümü ("You decide" dizisi).
# Kullanım: python3 rpg.py spec.json
# spec: { series, episode, color:[r,g,b], out, beats:[{kind:line|choice, scene, speaker, npc, caption, audio, dur, a?, b?}] }
import json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arcade import W, H, S, FPS, SR, clean, text_w, draw_text, draw_center, wrap, sq, bell, lowpass, read_wav, ease
import arcade as AR

def px(d, x, y, w, h, c):
    if w > 0 and h > 0: d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)

# ---------------- karakterler (özgün, kodla çizilmiş) ----------------
CH = {
 'hero': (["...RRRR.....","..RHHHHR....","..HHHHHH....","..HSSSSH....","...SESES....","...SSSSS....","..CBBBBBC...",".CCBBYBBCC..",".SCBBBBBCS.G",".S.BBBBB.S.G","...LLLLL...G","...LL.LL....","...KK.KK....","..KKK.KKK..."],
          {'R': (200, 40, 40), 'H': (110, 60, 20), 'S': (241, 194, 150), 'E': (20, 20, 40), 'B': (50, 90, 200), 'C': (200, 40, 40), 'Y': (240, 200, 60), 'L': (80, 60, 40), 'K': (40, 30, 20), 'G': (200, 200, 220)}),
 'old_man': (["...WWWW.....","..WWWWWW....","..SSSSSS....","..SESSES....","..WWWWWW....","...WWWW.....","..PPPPPP....",".PPPPPPPP...",".SPPPPPPS..T",".SPPPPPPS..T","..PPPPPP...T","..PPPPPP...T","..PP..PP...T","..KK..KK...."],
             {'W': (230, 230, 230), 'S': (224, 172, 105), 'E': (20, 20, 40), 'P': (110, 60, 160), 'K': (60, 40, 30), 'T': (140, 100, 50)}),
 'knight': (["...MMMM.....","..MMMMMM....","..MVVVVM....","..MMMMMM....","...MMMM.....","..AAAAAA....",".AAAXXAAA...",".MAAXXAAM.Z.",".MAAAAAAM.Z.","..AAAAAA..Z.","..LL..LL..Z.","..MM..MM....","..MM..MM....",".MMM..MMM..."],
            {'M': (170, 175, 190), 'V': (30, 30, 40), 'A': (140, 145, 160), 'X': (200, 40, 40), 'L': (100, 100, 110), 'Z': (220, 220, 235)}),
 'merchant': (["....OOOO....","...OOOOOO...","..OOOOOOOO..","...SSSSSS...","...SESSES...","...SSSSSS...","..GGGGGGGG..",".SGGGGGGGGS.",".SGGNNGGGGS.","..GGGGGGGG..","..GGGGGGGG..","...LL..LL...","...KK..KK..."],
              {'O': (150, 90, 40), 'S': (198, 134, 66), 'E': (20, 20, 40), 'G': (40, 140, 90), 'N': (240, 200, 60), 'L': (80, 60, 40), 'K': (40, 30, 20)}),
 'wizard': (["....PP......","...PPPP.....","..PPPPPP....",".PPPPPPPP...","..SSSSSS....","..SESSES....","..WWWWWW....","..WWWWWW..*.",".PPPPPPPP.T.",".SPPPPPPS.T.","..PPPPPP..T.","..PPPPPP..T.","..PPPPPP..T.",".PPP..PPP..."],
            {'P': (60, 60, 170), 'S': (241, 194, 150), 'E': (20, 20, 40), 'W': (230, 230, 230), 'T': (140, 100, 50), '*': (255, 240, 120)}),
 'slime': (["............","............","............","............","............","....GGGG....","..GGGGGGGG..",".GGWGGGGWGG.",".GGEGGGGEGG.","GGGGGGGGGGGG","GGGGGMMGGGGG","GGGGGGGGGGGG",".GGGGGGGGGG."],
           {'G': (80, 200, 90), 'W': (255, 255, 255), 'E': (20, 20, 40), 'M': (30, 90, 40)}),
 'cat': (["............","............","............","............","............","............","..O.....O...","..OO...OO...","..OOOOOOO...","..OEOOOEO...","..OOONOOO..O",".OOOOOOOOOO.",".OOOOOOOOO..",".OO.OO.OO..."],
         {'O': (240, 160, 60), 'E': (20, 20, 40), 'N': (240, 120, 140)}),
 'rival': (["...DDDD.....","..DDDDDD....","..DSSSSD....","...SESES....","...SSSSS....","..VVVVVV....",".VVVVVVVV...",".SVVVVVVS.Q.",".S.VVVVV..Q.","...VVVVV..Q.","...LLLLL....","...LL.LL....","...KK.KK....","..KKK.KKK..."],
          {'D': (30, 30, 30), 'S': (224, 172, 105), 'E': (160, 20, 20), 'V': (40, 40, 50), 'L': (60, 60, 70), 'K': (20, 20, 20), 'Q': (170, 60, 200)}),
}

def sprite(d, name, x, y, sc=6, bob=0, flip=False):
    rows, pal = CH.get(name, CH['old_man'])
    for ry, row in enumerate(rows):
        for rx, c in enumerate(row):
            if c in pal:
                cx = (len(row) - 1 - rx) if flip else rx
                px(d, x + cx * sc, y + ry * sc + bob, sc, sc, pal[c])

# ---------------- mekânlar ----------------
def scene(d, name, f):
    rnd = random.Random(hash(name) % 1000)
    top, ground = 62, 300
    if name == 'stadium':
        tmp = Image.new('RGB', (W, H)); td = ImageDraw.Draw(tmp)
        AR.background(td, f, (0, 0, 0)); AR.goal(td)
        d._image.paste(tmp.crop((0, 60, W, 400)), (0, 60))
        return
    if name in ('dungeon', 'cave'):
        for y in range(top, 400, 4): c = 18 + (y - top) // 30; px(d, 0, y, W, 4, (c, c, c + 8))
        for by in range(top, ground, 16):
            for bx in range((by // 16) % 2 * 12, W, 24): d.rectangle([bx, by, bx + 22, by + 14], outline=(50, 50, 62))
        for tx in (60, 300):
            fl = 3 + (f // 3 + tx) % 3
            px(d, tx, 150, 4, 16, (90, 60, 30)); px(d, tx - 2, 150 - fl * 2, 8, fl * 2, (255, 170, 40)); px(d, tx, 148 - fl, 4, fl, (255, 240, 120))
        px(d, 0, ground, W, 100, (38, 34, 44))
    elif name in ('castle', 'arena'):
        px(d, 0, top, W, ground - top, (90, 140, 220))
        for k in range(5): px(d, 40 + k * 70, 120, 40, ground - 120, (150, 150, 165)); px(d, 40 + k * 70, 110, 10, 10, (150, 150, 165)); px(d, 70 + k * 70, 110, 10, 10, (150, 150, 165))
        px(d, 150, 200, 60, ground - 200, (60, 40, 30))
        px(d, 0, ground, W, 100, (170, 150, 110) if name == 'arena' else (90, 150, 70))
    elif name == 'night_town':
        for y in range(top, ground, 4): c = 10 + (y - top) // 12; px(d, 0, y, W, 4, (c, c, c + 30))
        for _ in range(40): x, y = rnd.randrange(W), rnd.randrange(top, 180); px(d, x, y, 2, 2, (255, 255, 220) if (x + f // 8) % 5 else (120, 120, 160))
        px(d, 290, 80, 24, 24, (250, 250, 210))
        for k in range(4):
            hx = 10 + k * 90; px(d, hx, 190, 70, ground - 190, (60, 50, 70)); d.polygon([(hx - 6, 190), (hx + 35, 160), (hx + 76, 190)], fill=(110, 40, 40))
            px(d, hx + 25, 220, 16, 16, (255, 210, 100) if (k + f // 20) % 3 else (180, 140, 60))
        px(d, 0, ground, W, 100, (50, 50, 60))
    elif name == 'beach':
        px(d, 0, top, W, 120, (120, 190, 250)); px(d, 0, 182, W, ground - 182, (40, 110, 200))
        for k in range(8): px(d, (k * 50 + f) % W, 190 + (k % 3) * 30, 20, 3, (220, 240, 255))
        px(d, 0, ground, W, 100, (240, 220, 160))
    else:  # village / forest
        sky = (110, 180, 250) if name == 'village' else (60, 120, 90)
        px(d, 0, top, W, ground - top, sky)
        for k in range(4): x = (k * 110 + f // 4) % (W + 60) - 40; px(d, x, 90 + k * 12, 50, 10, (240, 245, 255))
        if name == 'village':
            for k in range(3):
                hx = 20 + k * 115; px(d, hx, 200, 80, ground - 200, (210, 180, 130)); d.polygon([(hx - 8, 200), (hx + 40, 160), (hx + 88, 200)], fill=(170, 60, 50))
                px(d, hx + 30, 250, 20, 50, (100, 60, 30))
        for k in range(7 if name == 'forest' else 3):
            tx = rnd.randrange(0, W - 30); th = rnd.randrange(60, 120)
            px(d, tx + 12, ground - th // 2, 8, th // 2, (100, 70, 40)); d.ellipse([tx, ground - th - 10, tx + 34, ground - th // 2 + 6], fill=(40, 130, 60))
        px(d, 0, ground, W, 100, (90, 170, 80)); px(d, 140, ground, 80, 100, (200, 170, 120))
    px(d, 0, 398, W, 2, (0, 0, 0))

# ---------------- bilgi kartı (anahtar kelime / sayı) ----------------
def card(d, text, p, accent):
    t = clean(text)[:16]
    if not t.strip(): return
    sc = 6 if text_w(t, 6) <= W - 60 else 5 if text_w(t, 5) <= W - 60 else 4 if text_w(t, 4) <= W - 60 else 3
    w, h = text_w(t, sc) + 32, 7 * sc + 28
    x, y = (W - w) // 2, 92
    k = ease(min(1, p / 0.12))  # yukarıdan kayarak gelir (büyüme yok)
    y = int(y - (1 - k) * 40)
    px(d, x + 4, y + 4, w, h, (0, 0, 0)); px(d, x, y, w, h, (16, 14, 34)); d.rectangle([x, y, x + w - 1, y + h - 1], outline=accent, width=3)
    draw_text(d, x + 16, y + 14, t, sc, (255, 230, 80))

# ---------------- arayüz ----------------
def dialog(d, speaker, text, p, accent, f):
    px(d, 8, 404, W - 16, 196, (12, 12, 28)); d.rectangle([8, 404, W - 9, 599], outline=(240, 240, 255), width=3)
    if speaker:
        nm = clean(speaker); px(d, 18, 390, text_w(nm, 2) + 16, 24, accent); draw_text(d, 26, 395, nm, 2, (10, 10, 20), None)
    sc = 3 if len(wrap(text, 3, W - 52)) <= 6 else 2
    lines = wrap(text, sc, W - 52)
    total = sum(len(l) for l in lines); shown = int(total * min(1, p / 0.7) + 0.999)
    y = 426
    for ln in lines[:7]:
        part = ln[:max(0, shown)]; shown -= len(ln)
        draw_text(d, 24, y, part, sc, (255, 255, 255), (40, 40, 70)); y += 28 if sc == 3 else 22
    if p > 0.75 and (f // 10) % 2: d.polygon([(W - 34, 580), (W - 22, 580), (W - 28, 588)], fill=(255, 255, 255))

def choice(d, q, a, b, p, accent, f):
    px(d, 8, 380, W - 16, 220, (12, 12, 28)); d.rectangle([8, 380, W - 9, 599], outline=accent, width=3)
    for i, ln in enumerate(wrap(q, 2, W - 52)[:2]): draw_center(d, 394 + i * 20, ln, 2, (255, 230, 80))
    sel = 'A' if (f // 15) % 2 == 0 else 'B'
    for k, (lab, txt) in enumerate((('A', a), ('B', b))):
        y = 448 + k * 58
        col = accent if sel == lab else (255, 255, 255)
        if sel == lab: d.polygon([(18, y + 4), (28, y + 10), (18, y + 16)], fill=accent)
        draw_text(d, 34, y, lab + ')', 2, col)
        for i, ln in enumerate(wrap(txt, 2, W - 100)[:2]): draw_text(d, 66, y + i * 20, ln, 2, col)
    if (f // 12) % 2: draw_center(d, 570, 'COMMENT A OR B!', 2, (255, 230, 80))

def hud(d, series, sub, accent):
    px(d, 0, 0, W, 60, (10, 10, 24)); px(d, 0, 58, W, 2, accent)
    draw_center(d, 12, series, 2, accent)
    draw_center(d, 36, sub, 2, (255, 255, 255))

# ---------------- müzik ----------------
def lofi(total, seed=5):
    """Sakin lo-fi fon müziği: yumuşak elektrik piyano akorları, yavaş tempo, hafif davul ve plak cızırtısı."""
    rs = np.random.default_rng(seed)
    n = int(SR * (total + 1)); out = np.zeros(n, dtype=np.float32)
    bpm = 72; beat = 60 / bpm
    chords = [[220.0, 261.6, 329.6, 392.0], [174.6, 220.0, 261.6, 329.6], [196.0, 246.9, 293.7, 349.2], [164.8, 207.7, 246.9, 329.6]]  # Am7 Fmaj7 G7 E7
    def add(a, at):
        i = int(at * SR); j = min(n, i + len(a))
        if j > i: out[i:j] += a[:j - i]
    t, bar = 0.0, 0
    while t < total:
        ch = chords[bar % 4]
        for k, f in enumerate(ch): add(bell(f, beat * 4, 0.045), t + k * 0.03)       # akor (hafif arpej)
        add(bell(ch[0] / 2, beat * 2, 0.06), t); add(bell(ch[0] / 2, beat * 2, 0.05), t + beat * 2)  # bas
        for q in range(4):
            tk = np.arange(int(SR * .18)) / SR
            if q in (0, 2): add((np.sin(2 * np.pi * (90 - 120 * tk) * tk) * np.exp(-tk * 18) * 0.12).astype(np.float32), t + q * beat)  # yumuşak kick
            hat = lowpass(rs.standard_normal(int(SR * .05)).astype(np.float32), 3) * np.exp(-np.arange(int(SR * .05)) / SR * 70) * 0.012
            add(hat.astype(np.float32), t + q * beat + beat / 2)
        t += beat * 4; bar += 1
    crackle = (rs.random(n) > 0.9993).astype(np.float32) * rs.uniform(-0.04, 0.04, n).astype(np.float32)
    out += lowpass(crackle, 4)
    return lowpass(out, 5)[:int(SR * total)]

def main():
    spec = json.load(open(sys.argv[1]))
    beats, accent = spec['beats'], tuple(spec.get('color', [170, 110, 255]))
    starts, t = [], 0.0
    for b in beats: starts.append(t); t += b['dur']
    total = t; nframes = int(math.ceil(total * FPS))
    mix = np.zeros(int(SR * (total + 0.5)), dtype=np.float32)
    def put(a, at, g=1.0):
        i = int(at * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    put(lofi(total), 0, 0.7)
    for b, st in zip(beats, starts):
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), st + 0.1)
        if b['kind'] == 'line':
            for k in range(int(b['dur'] * 0.7 / 0.09)):  # çok hafif yazı sesi
                put(bell(740 + (k % 3) * 60, 0.03, 0.008), st + k * 0.09)
        if b['kind'] == 'choice': put(np.concatenate([bell(523, .16, .1), bell(659, .16, .1), bell(784, .6, .1)]), st)
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wav = spec['out'] + '.wav'
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', wav, '-vf', f'scale={W * S}:{H * S}:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                           '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', spec['out']], stdin=subprocess.PIPE)
    for f in range(nframes):
        tt = f / FPS
        bi = max(i for i, s in enumerate(starts) if s <= tt + 1e-9)
        b, p = beats[bi], (tt - starts[bi]) / max(0.01, beats[bi]['dur'])
        img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
        scene(d, b.get('scene', 'village'), f)
        # karakterler: kahraman solda, NPC sağda; konuşan hafifçe zıplar
        spk = (b.get('speaker') or '').upper()
        hero_name = clean(spec.get('hero', 'HERO'))
        hero_talk = spk in (hero_name, 'HERO')
        npc_talk = spk not in ('', 'NARRATOR') and not hero_talk
        bob = lambda talking: (-3 if (f // 6) % 2 else 0) if talking else 0
        host = spec.get('host', 'hero')
        if host == 'footballer':
            AR.draw_sprite(d, 50, 300 - 16 * 6, 'run1' if (f // 8) % 2 else 'run2', accent, AR.SKINS[0], AR.HAIRS[0], sc=6)
        elif host != 'none':
            sprite(d, host if host in CH else 'hero', 60, 300 - 14 * 6, 6, bob((hero_talk or spk in ('', 'NARRATOR') and spec.get('host_talks')) and b['kind'] == 'line'))
        if b.get('card'): card(d, b['card'], p, accent)
        if b.get('npc') in CH and b['npc'] != 'hero':
            rows = CH[b['npc']][0]
            sprite(d, b['npc'], 230, 300 - len(rows) * 6, 6, bob(npc_talk and b['kind'] == 'line'), flip=True)
        # sahne açılış kararması
        if p < 0.06 and (bi == 0 or beats[bi - 1].get('scene') != b.get('scene')):
            ov = Image.new('RGB', (W, H)); img = Image.blend(ov, img, p / 0.06); d = ImageDraw.Draw(img)
        hud(d, spec.get('series', 'PIXEL QUEST'), spec.get('sub') or f"EPISODE {spec.get('episode', 1)}", accent)
        if b['kind'] == 'line': dialog(d, b.get('speaker', ''), b.get('caption', ''), p, accent, f)
        else: choice(d, b.get('caption', ''), b.get('a', ''), b.get('b', ''), p, accent, f)
        px(d, 0, H - 4, int(W * tt / total), 4, accent)
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    if ff.wait() != 0: sys.exit('ffmpeg rpg montajı başarısız')
    os.remove(wav)
    print(json.dumps({'duration': total}))

if __name__ == '__main__':
    main()
