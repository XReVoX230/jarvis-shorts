// Klip çıkarıcı: YouTube / Twitch / Kick linkinden en güçlü anları bulur ve
// altyazısız, dikey (9:16) klipler keser. Seçim:
//   1) YouTube "en çok tekrar oynatılan" verisi (varsa)
//   2) Ses patlamaları (bağırma, kahkaha, ani tepki)
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { run, duration as probeDuration } from './lib/ffmpeg.js';

const YTDLP = process.env.YTDLP_BIN || 'yt-dlp';

function ytdlp(args, { timeoutMs = 30 * 60_000 } = {}) {
  return new Promise((resolve, reject) => {
    const p = spawn(YTDLP, ['--no-warnings', '--no-playlist', '--js-runtimes', 'node', ...args]);
    let out = '', err = '';
    const t = setTimeout(() => { p.kill('SIGKILL'); reject(new Error('İndirme çok uzun sürdü')); }, timeoutMs);
    p.stdout.on('data', (d) => (out += d));
    p.stderr.on('data', (d) => (err = (err + d).slice(-3000)));
    p.on('error', (e) => { clearTimeout(t); reject(new Error('yt-dlp çalışmadı: ' + e.message)); });
    p.on('close', (code) => {
      clearTimeout(t);
      if (code === 0) return resolve(out);
      const msg = err.trim().split('\n').filter((l) => /ERROR/.test(l)).pop() || err.trim().slice(-300);
      if (/Sign in to confirm|bot/i.test(msg)) return reject(new Error('YouTube bu videoyu sunucudan indirmeye izin vermedi (bot kontrolü). Twitch/Kick linkleri sorunsuz çalışır.'));
      reject(new Error('İndirilemedi: ' + msg.replace(/^ERROR:\s*/, '')));
    });
  });
}

// Saniye başına ses seviyesi (dB)
let lastFfErr = '';
async function loudness(audioFile, { ss = 0, t = 0 } = {}) {
  return new Promise((resolve, reject) => {
    const net = /^https?:/.test(audioFile) ? ['-reconnect', '1', '-reconnect_streamed', '1', '-reconnect_delay_max', '10', '-rw_timeout', '30000000'] : [];
    const seek = ss > 0 ? ['-ss', String(ss)] : [];
    const dur = t > 0 ? ['-t', String(t)] : [];
    const p = spawn('ffmpeg', ['-hide_banner', '-nostats', ...net, ...seek, '-i', audioFile, ...dur, '-vn', '-sn', '-ac', '1', '-af',
      'aresample=8000,asetnsamples=n=8000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level', '-f', 'null', '-']);
    const vals = [];
    let buf = '', tail = '';
    p.stderr.on('data', (d) => {
      buf += d;
      let i;
      while ((i = buf.indexOf('\n')) >= 0) {
        const line = buf.slice(0, i); buf = buf.slice(i + 1);
        const m = line.match(/RMS_level=(-?[\d.]+|-inf)/);
        if (m) vals.push(m[1] === '-inf' ? -90 : parseFloat(m[1]));
        else if (!/^\s*\[Parsed_ametadata|frame:|pts_time/.test(line)) tail = (tail + '\n' + line).slice(-600);
      }
    });
    p.on('error', reject);
    p.on('close', () => { lastFfErr = tail.trim().split('\n').slice(-3).join(' | '); resolve(vals); });
  });
}

function zscores(arr) {
  const n = arr.length || 1;
  const mean = arr.reduce((a, b) => a + b, 0) / n;
  const sd = Math.sqrt(arr.reduce((a, b) => a + (b - mean) ** 2, 0) / n) || 1;
  return arr.map((v) => (v - mean) / sd);
}

function pickMoments({ total, loud, heat, count, clipLen, range, exclude }) {
  const secs = Math.max(1, Math.floor(total));
  const score = new Array(secs).fill(0);
  if (loud.length) {
    // ani yükselişler: kısa pencere ortalaması - uzun pencere ortalaması
    const z = zscores(loud.slice(0, secs));
    for (let s = 0; s < secs; s++) {
      let a = 0, b = 0, na = 0, nb = 0;
      for (let k = -2; k <= 2; k++) if (z[s + k] != null) { a += z[s + k]; na++; }
      for (let k = -30; k <= 30; k++) if (z[s + k] != null) { b += z[s + k]; nb++; }
      score[s] += Math.max(0, a / na) + Math.max(0, a / na - b / nb);
    }
  }
  if (heat?.length) {
    const hv = heat.map((h) => h.value);
    const max = Math.max(...hv) || 1;
    for (const h of heat) for (let s = Math.floor(h.start_time); s < Math.min(secs, Math.ceil(h.end_time)); s++) score[s] += 3 * (h.value / max);
  }
  // Sadece istenen kısım (ör. yayının CS bölümü)
  if (range) for (let s = 0; s < secs; s++) if (s < range[0] || s > range[1]) score[s] = -1e6;
  // Daha önce kesilen anlar tekrar seçilmesin
  for (const [a, b] of exclude || []) for (let s = Math.max(0, Math.floor(a) - 5); s < Math.min(secs, Math.ceil(b) + 5); s++) score[s] = -1e6;
  // En iyi pencereleri seç (çakışmasın, baştaki/sondaki 5 sn'yi atla)
  const win = Math.min(clipLen, secs);
  const sums = [];
  for (let s = 0; s + win <= secs; s++) {
    let sum = 0; for (let k = 0; k < win; k++) sum += score[s + k];
    sums.push({ start: s, sum });
  }
  sums.sort((a, b) => b.sum - a.sum);
  const chosen = [];
  for (const c of sums) {
    if (chosen.length >= count) break;
    if (c.sum < -1e5) break;
    if (secs > 60 && (c.start < 5 || c.start + win > secs - 3)) continue;
    if (chosen.some((x) => Math.abs(x.start - c.start) < win + 10)) continue;
    chosen.push(c);
  }
  return chosen.sort((a, b) => a.start - b.start).map((c) => ({ start: c.start, end: c.start + win, sum: c.sum }));
}


// HLS (Kick/Twitch VOD) için hafif parça indirici: sadece gereken .ts parçalarını çeker,
// yayının tamamını ya da büyük bellek kullanmadan.
async function hlsText(u) { const r = await fetch(u); if (!r.ok) throw new Error('Liste alınamadı ' + r.status); return r.text(); }
async function hlsMedia(m3u8) {
  let url = m3u8, txt = await hlsText(url);
  if (/#EXT-X-STREAM-INF/.test(txt)) {
    const lines = txt.split('\n'); let best = null;
    for (let i = 0; i < lines.length; i++) if (lines[i].startsWith('#EXT-X-STREAM-INF')) {
      const h = Number(lines[i].match(/RESOLUTION=\d+x(\d+)/)?.[1] || 0); const u = lines[i + 1]?.trim();
      if (u && h <= 1080 && (!best || h > best.h)) best = { h, u };
    }
    if (!best) { const i = lines.findIndex((l) => l.startsWith('#EXT-X-STREAM-INF')); best = { u: lines[i + 1].trim() }; }
    url = new URL(best.u, url).href; txt = await hlsText(url);
  }
  const segs = []; let t = 0, dur = 0, init = null;
  for (const raw of txt.split('\n')) {
    const l = raw.trim();
    if (l.startsWith('#EXT-X-MAP')) init = new URL(l.match(/URI="([^"]+)"/)[1], url).href;
    else if (l.startsWith('#EXTINF:')) dur = parseFloat(l.slice(8));
    else if (l && !l.startsWith('#')) { segs.push({ u: new URL(l, url).href, t, d: dur }); t += dur; }
  }
  return { segs, init };
}
async function hlsSection(m3u8, start, end, out) {
  const { segs, init } = await hlsMedia(m3u8);
  const pick = segs.filter((g) => g.t + g.d > start && g.t < end);
  if (!pick.length) throw new Error('Bu aralık için parça yok');
  const fd = fs.openSync(out, 'w');
  try {
    for (const u of [init, ...pick.map((g) => g.u)].filter(Boolean)) {
      let ok = false;
      for (let k = 0; k < 3 && !ok; k++) { try { const r = await fetch(u); if (!r.ok) throw 0; fs.writeSync(fd, Buffer.from(await r.arrayBuffer())); ok = true; } catch {} }
      if (!ok) throw new Error('Parça indirilemedi');
    }
  } finally { fs.closeSync(fd); }
  return Math.max(0, start - pick[0].t); // ham dosyada anın başladığı saniye
}

// Klibin sesini yazıya dök (faster-whisper). Olmazsa boş döner, klip yine kesilir.
const TRANSCRIBE = path.join(path.dirname(new URL(import.meta.url).pathname), 'tools', 'transcribe.py');
export let lastTranscribeErr = '';
export async function transcribe(src, { ss = 0, t = 30, lang = 'en' } = {}) {
  const wav = src.replace(/\.[^.]+$/, '') + '_ses.wav';
  try {
    await run(['-ss', String(ss), '-i', src, '-t', String(t), '-vn', '-ac', '1', '-ar', '16000', wav]);
    const out = await new Promise((resolve) => {
      const p = spawn('python3', [TRANSCRIBE, wav, lang]);
      let o = '', er = '';
      const k = setTimeout(() => p.kill('SIGKILL'), 180_000);
      p.stdout.on('data', (d) => (o += d));
      p.stderr.on('data', (d) => (er = (er + d).slice(-1500)));
      p.on('close', (code) => { if (code) lastTranscribeErr = `kod ${code}: ${er.trim().split('\n').slice(-4).join(' | ')}`; });
      p.on('error', () => { clearTimeout(k); resolve(''); });
      p.on('close', () => { clearTimeout(k); resolve(o); });
    });
    const j = JSON.parse(out.trim().split('\n').pop() || '{}');
    return { text: j.text || '', segments: j.segments || [] };
  } catch (e) { lastTranscribeErr = lastTranscribeErr || String(e.message || e); return { text: '', segments: [] }; }
  finally { fs.rmSync(wav, { force: true }); }
}

const VERT = '[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2,eq=brightness=-0.08[bg];' +
  '[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,fps=30[v]';
const fmt = (s) => `${Math.floor(s / 3600)}:${String(Math.floor((s % 3600) / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

/**
 * url → [{ file, start, end, title }]
 * onStep(msg) ilerleme mesajları için.
 */
export async function probeInfo(url) {
  const info = JSON.parse(await ytdlp(['-J', url], { timeoutMs: 3 * 60_000 }));
  return { duration: info.duration || 0, title: info.title || '', isLive: !!info.is_live };
}

// Kanal sayfası verildiyse (twitch.tv/kaicenat) en son yayın kaydını bul
export async function resolveVod(url) {
  const m = String(url).match(/^https?:\/\/(?:www\.)?twitch\.tv\/([A-Za-z0-9_]+)\/?(?:\?.*)?$/);
  if (!m || ['videos', 'directory'].includes(m[1])) return url;
  const out = await ytdlp(['--flat-playlist', '-J', '-I', '1:1', `https://www.twitch.tv/${m[1]}/videos?filter=archives&sort=time`], { timeoutMs: 2 * 60_000 });
  const e = (JSON.parse(out).entries || [])[0];
  if (!e) throw new Error(`${m[1]} için yayın kaydı bulunamadı`);
  return e.url || `https://www.twitch.tv/videos/${String(e.id).replace(/^v/, '')}`;
}

export async function makeClips(url, { dir, count = 5, clipLen = 45, long = false, shorts = 0, range = null, exclude = null, hook = null, lang = null, onStep = () => {} }) {
  fs.mkdirSync(dir, { recursive: true });
  onStep('Video bilgileri alınıyor…');
  const info = JSON.parse(await ytdlp(['-J', url], { timeoutMs: 3 * 60_000 }));
  let total = info.duration || 0;
  if (info.is_live) {
    // Twitch'te süren yayının kaydı (videos/…): o ana kadar biriken kısmı kullan
    if (!/twitch\.tv\/videos\//.test(url)) throw new Error('Bu bir canlı yayın. Yayın bitince VOD linkini ver.');
    const m3 = (await ytdlp(['-f', 'worst', '-g', url], { timeoutMs: 3 * 60_000 })).trim().split('\n')[0];
    const { segs } = await hlsMedia(m3);
    total = segs.length ? segs[segs.length - 1].t + segs[segs.length - 1].d - 60 : 0;
    if (total < 600) throw new Error('Yayın yeni başlamış, kayıt henüz çok kısa');
    if (!range) range = [0, total];
  }
  const heat = info.heatmap || null;

  let loud = [];
  if ((range ? range[1] - range[0] : total) <= 12 * 3600) {
    // Sesi diske indirmeden, akıştan doğrudan dinle (uzun yayınlar küçük diski doldurmasın)
    onStep(total ? `Yayın taranıyor (${fmt(total)}), uzun yayınlarda 10-30 dk sürer…` : 'Yayın taranıyor…');
    const ss = range ? range[0] : 0, t = range ? range[1] - range[0] : 0;
    for (const fmtSel of ['bestaudio[abr<=96]/bestaudio/worst', 'worst', 'b[height<=480]/b']) {
      const direct = (await ytdlp(['-f', fmtSel, '-g', url], { timeoutMs: 3 * 60_000 }).catch(() => '')).trim().split('\n')[0];
      if (!direct) continue;
      if (!total) total = await probeDuration(direct).catch(() => 0);
      let part = await loudness(direct, { ss, t });
      if (part.length <= 10 && /\.m3u8/.test(direct)) {
        // Akıştan okunamadıysa (ör. Twitch VOD): HLS parçalarını geçici diske indirip oradan tara
        try {
          onStep('Ses parçaları indiriliyor (Twitch)…');
          const tmpA = path.join(dir, 'ses.ts');
          const off = await hlsSection(direct, ss, t ? ss + t : (total || 1e6), tmpA);
          part = await loudness(tmpA, { ss: off, t });
          fs.rmSync(tmpA, { force: true });
        } catch (e) { lastFfErr = 'HLS: ' + e.message; }
      }
      if (part.length > 10) { loud = new Array(Math.floor(ss)).fill(-90).concat(part); break; }
      onStep('Ses akışı okunamadı, başka biçim deneniyor…');
    }
    onStep('En güçlü anlar seçiliyor…');
  }
  if (!total) throw new Error('Videonun süresi okunamadı');
  if (!loud.length && !heat) throw new Error('Bu video için ses verisi alınamadı' + (lastFfErr ? ` (${lastFfErr.slice(0, 200)})` : ''));

  const len = Math.min(clipLen, Math.max(15, Math.floor(total / 2)));
  if (range && (range[0] >= total || range[1] <= range[0])) throw new Error('Seçtiğin zaman aralığı yayının dışında');
  const moments = pickMoments({ total, loud, heat, count, clipLen: len, range, exclude });
  if (!moments.length) throw new Error('Bu aralıkta uygun an bulunamadı');
  const out = [], shortOut = [];
  const topShort = new Set([...moments].sort((a, b) => (b.sum || 0) - (a.sum || 0)).slice(0, shorts).map((m) => m.start));
  let i = 0;
  let hls = null;
  if (/^https?:/.test(url)) {
    const g = (await ytdlp(['-f', 'b[height<=1080]/b', '-g', url], { timeoutMs: 3 * 60_000 }).catch(() => '')).trim().split('\n')[0];
    if (/\.m3u8/.test(g)) hls = g;
  }
  for (const m of moments) {
    i++;
    onStep(`Klip ${i}/${moments.length} kesiliyor…`);
    let raw = path.join(dir, `ham_${i}.mp4`), off = 0;
    const span = String(m.end - m.start);
    if (hls) {
      raw = path.join(dir, `ham_${i}.ts`);
      try { off = await hlsSection(hls, m.start, m.end, raw); } catch (e) { throw new Error(`${i}. parça alınamadı: ${e.message}`); }
    } else try {
      await ytdlp(['-f', 'bv*[height<=1080]+ba/b[height<=1080]/b', '--download-sections', `*${m.start}-${m.end}`,
        '--force-keyframes-at-cuts', '--merge-output-format', 'mp4', '-o', raw, url], { timeoutMs: 20 * 60_000 });
    } catch (e) {
      if (!/partially downloaded/i.test(e.message)) throw e;
      if (total > 40 * 60) throw new Error('Bu kaynaktan parça indirilemedi (yayın tamamını indirmek için çok uzun)');
      // Parça indirilemeyen kaynak: videoyu bir kez tam indir, sonra kes
      const full = path.join(dir, 'tam.mp4');
      if (!fs.existsSync(full)) await ytdlp(['-f', 'b[height<=1080]/b', '-o', full, url], { timeoutMs: 40 * 60_000 });
      await run(['-ss', String(m.start), '-i', full, '-t', String(m.end - m.start), '-c:v', 'libx264', '-preset', 'veryfast', '-c:a', 'aac', raw]);
    }
    const file = path.join(dir, `klip_${i}.mp4`);
    if (long) {
      // Uzun video: yatay 1080p, sonra hepsi tek videoda birleşir
      await run(['-ss', String(off), '-i', raw, '-t', span, '-vf', 'scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-maxrate', '2500k', '-bufsize', '5M', '-threads', '2', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', file]);
      // Aynı kesitten dikey Short (en güçlü anlardan, ortadaki ~50 sn)
      if (shorts && topShort.has(m.start)) {
        const sf = path.join(dir, `short_${i}.mp4`);
        const sd = Math.min(50, m.end - m.start), ss = Math.max(0, (m.end - m.start - sd) / 2);
        await run(['-ss', String(off + ss), '-i', raw, '-t', String(sd), '-filter_complex', VERT, '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '3M', '-bufsize', '6M', '-threads', '2',
          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', sf]);
        shortOut.push({ file: sf, start: m.start + ss, end: m.start + ss + sd, short: true, duration: await probeDuration(sf).catch(() => sd) });
      }
      fs.rmSync(raw, { force: true });
      out.push({ file, start: m.start, end: m.end });
      continue;
    }
    // Dikey 9:16: arkada bulanık büyütülmüş görüntü, ortada asıl video. Altyazı YOK.
    // İngilizce kanallar: üstte büyük kanca yazısı + sonda kısa yakınlaştırma (kurgulu Short)
    let fc = VERT, speech = null;
    if (lang) { onStep(`Klip ${i}/${moments.length}: konuşma yazıya dökülüyor…`); speech = await transcribe(raw, { ss: off, t: Number(span), lang }); }
    if (hook) {
      const [l1, l2] = hook(i, info.uploader || info.channel || '', speech).split('\n');
      const t1 = path.join(dir, `hook_${i}_a.txt`), t2 = path.join(dir, `hook_${i}_b.txt`);
      fs.writeFileSync(t1, l1 || ''); fs.writeFileSync(t2, l2 || '');
      const font = path.join(path.dirname(new URL(import.meta.url).pathname), 'assets', 'BebasNeue.ttf');
      const dt = (f, size, color, y) => `drawtext=fontfile=${font}:textfile=${f}:fontsize=${size}:fontcolor=${color}:borderw=7:bordercolor=black:x=(w-tw)/2:y=${y}`;
      fc = VERT.replace(/fps=30\[v\]$/, `fps=30,${dt(t1, 84, '0xffd23f', 200)},${dt(t2, 96, 'white', 300)},drawbox=x=0:y=0:w=iw:h=8:color=0xff2d55@0.9:t=fill[v]`);
    }
    await run(['-filter_threads', '1', '-ss', String(off), '-i', raw, '-t', span, '-filter_complex', fc,
      '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '3M', '-bufsize', '6M', '-threads', '2', '-pix_fmt', 'yuv420p',
      '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', file]);
    fs.rmSync(raw, { force: true });
    out.push({ file, start: m.start, end: m.end, speech, duration: await probeDuration(file).catch(() => len) });
  }
  fs.rmSync(path.join(dir, 'tam.mp4'), { force: true });
  if (long && out.length) {
    onStep('Kesitler tek videoda birleştiriliyor…');
    const list = path.join(dir, 'liste.txt');
    fs.writeFileSync(list, out.map((c) => `file '${c.file}'`).join('\n'));
    const file = path.join(dir, 'uzun.mp4');
    await run(['-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', file]);
    for (const c of out) fs.rmSync(c.file, { force: true });
    const chapters = out.map((c) => fmt(c.start)).join(', ');
    return { title: info.title || 'Kesit', uploader: info.uploader || info.channel || '', webpage: info.webpage_url || url, long: true,
      clips: [{ file, start: out[0].start, end: out.at(-1).end, parts: out.map((c) => [c.start, c.end]), chapters, duration: await probeDuration(file).catch(() => null) }, ...shortOut] };
  }
  return { title: info.title || 'Klip', uploader: info.uploader || info.channel || '', webpage: info.webpage_url || url, clips: out };
}
