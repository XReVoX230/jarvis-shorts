// ffmpeg yardımcıları ve video montajı (sahneler + ses + altyazı → tek MP4)
// v2: tek yönlü yumuşak kamera hareketi (ileri-geri zıplama yok), ekrana sığan kelime kelime altyazı,
// ilk sahnede kanca başlığı, ses seviyesi eşitleme. Yazılar libass ile kenar boşluğu içinde sarılır.
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ASSETS = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'assets');

export function run(args, { bin = 'ffmpeg', cwd } = {}) {
  return new Promise((resolve, reject) => {
    const p = spawn(bin, bin === 'ffmpeg' ? ['-y', '-hide_banner', '-loglevel', 'error', ...args] : args, cwd ? { cwd } : undefined);
    let out = '', err = '';
    p.stdout.on('data', (d) => (out += d));
    p.stderr.on('data', (d) => (err = (err + d).slice(-4000)));
    p.on('error', reject);
    p.on('close', (code, sig) => (code === 0 ? resolve(out) : reject(new Error(`${bin} hata: ${err.trim().slice(-600) || (sig ? `durduruldu (${sig}, büyük ihtimalle bellek yetmedi)` : `çıkış kodu ${code}`)}`))));
  });
}

export async function duration(file) {
  const out = await run(['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', file], { bin: 'ffprobe' });
  return parseFloat(out) || 0;
}

export async function hasAudio(file) {
  const out = await run(['-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', file], { bin: 'ffprobe' });
  return out.trim().length > 0;
}

const FPS = 30;
const enc = ['-r', String(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2'];

// Her sahne için kamera hareketi: hep içeri doğru yavaş itme + hafif kaydırma (yön sahneden sahneye değişir)
const MOVES = [
  { x0: .5, x1: .5, y0: .5, y1: .45 },   // ortadan, hafif yukarı
  { x0: .35, x1: .6, y0: .5, y1: .5 },   // soldan sağa
  { x0: .65, x1: .4, y0: .5, y1: .5 },   // sağdan sola
  { x0: .5, x1: .5, y0: .6, y1: .4 },    // aşağıdan yukarı
];

function motionFilter(i, d, W, H) {
  const F = Math.max(1, Math.ceil(d * FPS));
  const m = MOVES[i % MOVES.length], Z = 0.10;
  const p = `(on/${F})`, e = `(3*${p}*${p}-2*${p}*${p}*${p})`; // yumuşak başlayıp yumuşak biten hareket
  const z = `1+${Z}*${e}`;
  const fx = `(${m.x0}+(${m.x1 - m.x0})*${e})`, fy = `(${m.y0}+(${m.y1 - m.y0})*${e})`;
  // 2 kat büyük kaynaktan örnekleme: titreme olmasın
  return `scale=${W * 2}:${H * 2}:force_original_aspect_ratio=increase,crop=${W * 2}:${H * 2},` +
    `zoompan=z='${z}':x='(iw-iw/zoom)*${fx}':y='(ih-ih/zoom)*${fy}':d=${F}:s=${W}x${H}:fps=${FPS},setsar=1`;
}

/**
 * scenes: [{ narration, on_screen_text, audio?, image?, clip? }]
 * opts.hook: ilk sahnede üstte gösterilecek kanca yazısı (yoksa ilk sahnenin on_screen_text'i)
 * opts.textInImages: görsellerde zaten yazı varsa (SVG modu) sahne başlıkları tekrar yazılmaz
 */
const TRANS = ['smoothleft', 'slideup', 'circleopen', 'smoothright', 'fadeblack', 'zoomin', 'wipeleft'];
// Sinematik doku: hafif renk ayarı + vinyet + film greni (her şey düz/yapay durmasın)
const LOOK = 'eq=contrast=1.06:saturation=1.12:brightness=-0.01,vignette=angle=PI/4.6,noise=alls=7:allf=t';

/**
 * scenes: [{ narration, on_screen_text, audio?, image?, clip? }]
 * opts.hook: ilk sahnede üstte gösterilecek kanca yazısı (yoksa ilk sahnenin on_screen_text'i)
 */
export async function render(scenes, { vertical, dir, out, thumbText, language = 'tr', hook }) {
  const up = (t) => t.toLocaleUpperCase(language === 'tr' ? 'tr-TR' : 'en-US');
  const W = vertical ? 1080 : 1920, H = vertical ? 1920 : 1080;
  const cover = `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1`;
  const T = scenes.length > 1 ? 0.4 : 0; // geçiş süresi
  const durs = [];
  for (const s of scenes) durs.push(s.audio ? (await duration(s.audio)) + 0.2 : s.clip ? await duration(s.clip) : 3.5);
  const total = durs.reduce((a, b) => a + b, 0);

  // 1) Görüntü parçaları (sessiz). Son sahne hariç her parça geçiş kadar uzun: toplam süre sese eşit kalır.
  const vparts = [];
  for (let i = 0; i < scenes.length; i++) {
    const s = scenes[i], d = durs[i] + (i < scenes.length - 1 ? T : 0);
    const part = path.join(dir, `v_${String(i).padStart(3, '0')}.mp4`);
    const inp = s.clip ? ['-stream_loop', '-1', '-i', s.clip] : ['-i', s.image];
    const vf = s.clip ? `${cover},fps=${FPS}` : motionFilter(i, d, W, H);
    await run([...inp, '-vf', `${vf},format=yuv420p`, '-t', d.toFixed(3), '-an', '-r', String(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', part]);
    vparts.push(part);
  }

  // 2) Geçişlerle birleştir
  const vjoined = path.join(dir, 'vjoined.mp4');
  if (vparts.length === 1) fs.copyFileSync(vparts[0], vjoined);
  else {
    let fc = '', last = '0:v', off = 0;
    for (let i = 1; i < vparts.length; i++) {
      off += durs[i - 1];
      const o = i === vparts.length - 1 ? 'vx' : `x${i}`;
      fc += `[${last}][${i}:v]xfade=transition=${TRANS[(i - 1) % TRANS.length]}:duration=${T}:offset=${off.toFixed(3)}[${o}];`;
      last = o;
    }
    await run([...vparts.flatMap((p) => ['-i', p]), '-filter_complex', fc.replace(/;$/, ''), '-map', '[vx]', '-r', String(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', vjoined]);
  }

  // 3) Ses: her sahnenin sesi kendi süresine tamamlanıp art arda eklenir
  const aparts = [];
  for (let i = 0; i < scenes.length; i++) {
    const a = path.join(dir, `a_${String(i).padStart(3, '0')}.wav`);
    const src = scenes[i].audio ? ['-i', scenes[i].audio] : ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'];
    await run([...src, '-af', 'aresample=48000,apad', '-ac', '2', '-t', durs[i].toFixed(3), a]);
    aparts.push(a);
  }
  fs.writeFileSync(path.join(dir, 'alist.txt'), aparts.map((p) => `file '${path.basename(p)}'`).join('\n'));
  await run(['-f', 'concat', '-safe', '0', '-i', 'alist.txt', '-c', 'pcm_s16le', 'audio.wav'], { cwd: dir });

  // 4) Altyazı + doku + ilerleme çubuğu, ses eşitleme
  const timeline = []; let t = 0;
  scenes.forEach((scene, i) => { timeline.push({ start: t, end: t + durs[i], scene, i }); t += durs[i]; });
  fs.writeFileSync(path.join(dir, 'subs.ass'), buildAss(timeline, { W, H, vertical, up, hook, total }));
  for (const f of ['Anton-Regular.ttf', 'BebasNeue.ttf']) { const src = path.join(ASSETS, f); if (fs.existsSync(src)) fs.copyFileSync(src, path.join(dir, f)); }
  await run(['-i', 'vjoined.mp4', '-i', 'audio.wav', '-vf', `${LOOK},ass=subs.ass:fontsdir=.`, '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest',
    '-movflags', '+faststart', path.resolve(out)], { cwd: dir });

  // Kapak görseli
  const thumb = out.replace(/\.mp4$/, '.jpg');
  await run(['-ss', String(Math.min(1.5, total / 2)), '-i', 'vjoined.mp4', '-frames:v', '1', 'frame.png'], { cwd: dir });
  if (thumbText) {
    fs.writeFileSync(path.join(dir, 'thumb.ass'), assHeader(W, H, vertical) +
      `Dialogue: 0,0:00:00.00,0:00:05.00,Thumb,,0,0,0,,${escAss(up(thumbText))}\n`);
    await run(['-i', 'frame.png', '-vf', 'ass=thumb.ass:fontsdir=.', '-frames:v', '1', '-q:v', '3', path.resolve(thumb)], { cwd: dir });
  } else {
    await run(['-i', 'frame.png', '-frames:v', '1', '-q:v', '3', path.resolve(thumb)], { cwd: dir });
  }
  for (const p of [...vparts, ...aparts, vjoined, path.join(dir, 'audio.wav'), path.join(dir, 'frame.png')]) fs.rmSync(p, { force: true });
  return { duration: total, thumb };
}

function assHeader(W, H, vertical) {
  const cap = vertical ? 146 : 92, hook = vertical ? 104 : 80, thumb = vertical ? 150 : 140, side = vertical ? 90 : 120;
  return `[Script Info]
ScriptType: v4.00+
PlayResX: ${W}
PlayResY: ${H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,${cap},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,7,3,2,${side},${side},${vertical ? 560 : 120},1
Style: Hook,Anton,${hook},&H00FFFFFF,&H00FFFFFF,&H00101010,&HC0000000,0,0,0,0,100,100,1,0,3,18,0,8,${side},${side},${vertical ? 330 : 80},1
Style: Bar,Arial,20,&H0000E5FF,&H0000E5FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Thumb,Anton,${thumb},&H0000E5FF,&H0000FFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,10,4,5,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
`;
}

// Önemli kelimeler (rakam, yıl, büyük harfli isim) sarı yanar
const hot = (w, prev) => /\d/.test(w) || (prev && !/[.!?]$/.test(prev) && /^[A-ZÇĞİÖŞÜ][a-zçğıöşüé]{2,}/.test(w));

function buildAss(timeline, { W, H, vertical, up, hook, total }) {
  let s = assHeader(W, H, vertical);
  // İnce ilerleme çubuğu (izleyici videonun ne kadar kaldığını görsün)
  if (total) {
    const y = H - 14;
    s += `Dialogue: 3,${ts(0)},${ts(total)},Bar,,0,0,0,,{\\p1\\pos(0,${y})\\clip(0,0,0,${H})\\t(0,${Math.round(total * 1000)},\\clip(0,0,${W},${H}))}m 0 0 l ${W} 0 l ${W} 14 l 0 14{\\p0}\n`;
  }
  const maxWords = vertical ? 3 : 6, maxChars = vertical ? 14 : 34;
  for (const { start, end, scene, i } of timeline) {
    // Kanca: sadece ilk sahnede, üstte kutu içinde
    const hk = i === 0 ? (hook || scene.on_screen_text) : null;
    if (hk) {
      s += `Dialogue: 2,${ts(start)},${ts(end)},Hook,,0,0,0,,{\\fad(250,250)}${escAss(up(hk))}\n`;
    }
    const words = (scene.narration || '').split(/\s+/).filter(Boolean);
    if (!words.length) continue;
    const chunks = [];
    let cur = [];
    for (const w of words) {
      const next = [...cur, w].join(' ');
      if (cur.length && (cur.length >= maxWords || next.length > maxChars || /[.!?,;:]$/.test(cur[cur.length - 1]))) { chunks.push(cur); cur = []; }
      cur.push(w);
    }
    if (cur.length) chunks.push(cur);
    const total = chunks.reduce((a, c) => a + c.join(' ').length + 2, 0);
    const span = Math.max(0.5, end - start - 0.15);
    let c0 = start;
    for (const c of chunks) {
      const len = ((c.join(' ').length + 2) / total) * span;
      const txt = c.map((w, k) => { const prev = k ? c[k - 1] : null; const u = escAss(vertical ? up(w) : w); return hot(w, prev) ? `{\\c&H0000E5FF&}${u}{\\c&H00FFFFFF&}` : u; }).join(' ');
      s += `Dialogue: 0,${ts(c0)},${ts(c0 + len)},Cap,,0,0,0,,{\\fad(70,40)}${txt}\n`;
      c0 += len;
    }
  }
  return s;
}

const escAss = (t) => String(t).replace(/[{}]/g, '').replace(/\\/g, '').replace(/\n/g, '\\N');
function ts(sec) {
  const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
  return `${h}:${String(m).padStart(2, '0')}:${s.toFixed(2).padStart(5, '0')}`;
}

// Hazır (sessiz) görüntü + ses + kelime kelime altyazı → son MP4 (3D bölümler için)
export async function finishVideo({ video, audio, lines, dir, out, language = 'en', bar = true, vertical = true }) {
  const up = (t) => t.toLocaleUpperCase(language === 'tr' ? 'tr-TR' : 'en-US');
  const W = vertical ? 1080 : 1920, H = vertical ? 1920 : 1080;
  const timeline = lines.map((l, i) => ({ start: l.start, end: l.end, scene: { narration: l.text }, i: i + 1 }));
  const total = lines.length ? lines[lines.length - 1].end : 0;
  fs.writeFileSync(path.join(dir, 'subs.ass'), buildAss(timeline, { W, H, vertical, up, hook: null, total: bar ? total : 0 }));
  for (const f of ['Anton-Regular.ttf']) fs.copyFileSync(path.join(ASSETS, f), path.join(dir, f));
  await run(['-i', path.resolve(video), '-i', path.resolve(audio), '-vf', 'ass=subs.ass:fontsdir=.', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', path.resolve(out)], { cwd: dir });
}
