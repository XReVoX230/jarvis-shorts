// Uzun UGC videosu: ekran görüntüleri + İngilizce seslendirme + yakınlaştırma + altyazı
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import crypto from 'node:crypto';
import { ROOT, MEDIA } from './store.js';

export const ugcState = {};

const run = (cmd, args, ms = 600_000) => new Promise((res, rej) => {
  const p = spawn(cmd, args); let out = '', err = '';
  const k = setTimeout(() => p.kill('SIGKILL'), ms);
  p.stdout.on('data', (d) => (out += d));
  p.stderr.on('data', (d) => (err = (err + d).slice(-1500)));
  p.on('error', rej);
  p.on('close', (c) => { clearTimeout(k); c ? rej(new Error(`${cmd}: ${err.trim().split('\n').slice(-3).join(' | ')}`)) : res(out); });
});
const dur = async (f) => Number((await run('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])).trim());

const assTime = (s) => {
  const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = (s % 60).toFixed(2).padStart(5, '0');
  return `${h}:${String(m).padStart(2, '0')}:${sec}`;
};

export async function renderUgc(name) {
  const dir = path.join(ROOT, 'ugc', path.basename(name));
  const sc = JSON.parse(fs.readFileSync(path.join(dir, 'script.json'), 'utf8'));
  const work = path.join('/tmp', 'ugc_' + name); fs.rmSync(work, { recursive: true, force: true }); fs.mkdirSync(work, { recursive: true });
  const st = (ugcState[name] = { status: 'running', step: 'başladı', at: Date.now() });
  const voice = sc.voice || 'en-US-AndrewNeural', rate = sc.rate || '+0%';
  const FPS = 30, W = 1280, H = 720;
  let offset = 0; const cues = []; const parts = [];
  try {
    for (const [i, s] of sc.segments.entries()) {
      st.step = `bölüm ${i + 1}/${sc.segments.length}`;
      const txt = path.join(work, `s${i}.txt`), mp3 = path.join(work, `s${i}.mp3`), js = path.join(work, `s${i}.json`), mp4 = path.join(work, `s${i}.mp4`);
      fs.writeFileSync(txt, s.text);
      const key = crypto.createHash('sha1').update(voice + rate + s.text).digest('hex').slice(0, 16);
      const cache = path.join('/tmp/ugc_tts', key); fs.mkdirSync('/tmp/ugc_tts', { recursive: true });
      if (fs.existsSync(cache + '.json')) { fs.copyFileSync(cache + '.mp3', mp3); fs.copyFileSync(cache + '.json', js); }
      else for (let t = 1; ; t++) {
        try { await run('python3', [path.join(ROOT, 'server/tools/ugc_tts.py'), voice, rate, txt, mp3, js], 180_000); break; }
        catch (e) { if (t >= 5) throw e; st.step = `bölüm ${i + 1} ses tekrar ${t}`; await new Promise((r) => setTimeout(r, 4000 * t)); }
      }
      if (!fs.existsSync(cache + '.json')) { fs.copyFileSync(mp3, cache + '.mp3'); fs.copyFileSync(js, cache + '.json'); }
      const d = (await dur(mp3)) + (s.pad ?? 0.45);
      const N = Math.ceil(d * FPS);
      const z = s.z || 1.15, [fx, fy] = s.f || [0.5, 0.5];
      const zp = `zoompan=z='1+(${z}-1)*on/${N}':x='max(0,min(iw-iw/zoom,${fx}*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,${fy}*ih-ih/zoom/2))':d=${N}:s=${W}x${H}:fps=${FPS}`;
      await run('ffmpeg', ['-y', '-i', path.join(dir, s.img), '-i', mp3,
        '-filter_complex', `[0:v]scale=2560:1440:flags=lanczos,${zp},format=yuv420p[v];[1:a]aresample=44100,apad[a]`,
        '-map', '[v]', '-map', '[a]', '-t', d.toFixed(3), '-r', String(FPS),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', mp4]);
      // altyazı: 4-6 kelimelik satırlar
      const words = JSON.parse(fs.readFileSync(js, 'utf8'));
      for (let k = 0; k < words.length;) {
        const grp = []; let len = 0;
        while (k < words.length && grp.length < 6 && len < 32) { grp.push(words[k]); len += words[k].w.length + 1; k++; if (/[.,!?]$/.test(grp.at(-1).w) && grp.length >= 3) break; }
        const a = offset + grp[0].t, b = offset + grp.at(-1).t + grp.at(-1).d + 0.08;
        cues.push([a, b, grp.map((g) => g.w).join(' ')]);
      }
      offset += await dur(mp4);
      parts.push(mp4);
    }
    st.step = 'birleştiriliyor';
    const list = path.join(work, 'list.txt');
    fs.writeFileSync(list, parts.map((p) => `file '${p}'`).join('\n'));
    const full = path.join(work, 'full.mp4');
    await run('ffmpeg', ['-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', full]);
    // ASS altyazı
    for (let i = 0; i < cues.length - 1; i++) if (cues[i][1] > cues[i + 1][0]) cues[i][1] = cues[i + 1][0];
    const ass = path.join(work, 'subs.ass');
    fs.writeFileSync(ass, `[Script Info]
ScriptType: v4.00+
PlayResX: ${W}
PlayResY: ${H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DejaVu Sans,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,3,2,0,2,60,60,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
${cues.map(([a, b, t]) => `Dialogue: 0,${assTime(a)},${assTime(b)},Cap,,0,0,0,,${t.replace(/[{}]/g, '')}`).join('\n')}
`);
    st.step = 'altyazı basılıyor';
    const od = MEDIA; // disk artık yeterli (5 GB)
    const out = path.join(od, `w_ugc_${name}.mp4`);
    await run('ffmpeg', ['-y', '-i', full, '-vf', `ass=${ass}`, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'copy', '-movflags', '+faststart', out], 1_200_000);
    Object.assign(st, { status: 'done', step: 'bitti', file: `w_ugc_${name}.mp4`, seconds: Math.round(await dur(out)), bytes: fs.statSync(out).size });
    fs.rmSync(work, { recursive: true, force: true });
  } catch (e) {
    Object.assign(st, { status: 'error', error: e.message });
  }
  return st;
}
