// Uzun (yatay 16:9, 8-10 dk) TRUE STORIES derleme videoları. GitHub Actions'ta üç aşamada çalışır:
//   node tools/long-produce.js plan [bölüm_id]   -> out/long/script.json (senaryo + bilgi kontrolü)
//   node tools/long-produce.js seg <i>           -> out/long/seg_<i>.mp4 (bölümler paralel işlenir)
//   node tools/long-produce.js join              -> out/long/<ad>.mp4 + kapak + açıklama (bölüm işaretleriyle)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

process.env.TTS_ENGINE ||= 'edge';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'out', 'long');
fs.mkdirSync(OUT, { recursive: true });
const SCRIPT = path.join(OUT, 'script.json');
const PLAN = path.join(ROOT, 'ci', 'long_plan.json');
const TS_SPEED = { mystery: 0.98, build: 1.04, hype: 1.08, calm: 1.02 };
const [cmd, arg] = process.argv.slice(2);
const channels = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'channels.json'), 'utf8'));

async function ntfy(title, message, priority = 3, click = process.env.RUN_URL) {
  const topic = process.env.NTFY_TOPIC; if (!topic) return;
  try {
    await fetch('https://ntfy.sh', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, title: `JARVIS · ${title}`, message, priority, tags: ['clapper'], ...(click ? { click } : {}) }) });
  } catch (e) { console.warn('ntfy:', e.message); }
}
const ts = (s) => { s = Math.floor(s); const m = Math.floor(s / 60), r = s % 60; return `${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`; };

if (cmd === 'fix') {
  // DÜZELTME: önceki senaryoyu (out/long/script.json, önceki çalışmadan indirilmiş) ci/long_fix.json'daki
  // bul-değiştir kurallarıyla düzelt; sadece değişen bölümler yeniden işlenir.
  const sc = JSON.parse(fs.readFileSync(SCRIPT, 'utf8'));
  const fixes = (JSON.parse(fs.readFileSync(path.join(ROOT, 'ci', 'long_fix.json'), 'utf8'))[sc.episode.id]) || [];
  const touched = new Set((arg || '').split(',').map((x) => x.trim()).filter(Boolean).map(Number));
  for (const f of fixes) {
    const re = new RegExp(f.find, 'gi');
    sc.segments.forEach((seg, i) => { if (f.seg != null && f.seg !== i) return; for (const b of seg.beats) {
      let hit = false;
      for (const k of ['line', 'card']) if (b[k] && (re.lastIndex = 0, re.test(b[k]))) { re.lastIndex = 0; b[k] = b[k].replace(re, f.replace); hit = true; }
      if (hit && f.set) Object.assign(b, f.set); // sahneyi de değiştir (set/action/creature/role/card)
      if (hit) { touched.add(i); console.log(`  bölüm ${i}: [${b.set}/${b.action}${b.card ? ' «' + b.card + '»' : ''}] ${b.line}`); }
    } });
  }
  if (!touched.size) throw new Error('Düzeltilecek bir şey bulunamadı (ci/long_fix.json)');
  fs.writeFileSync(SCRIPT, JSON.stringify(sc, null, 1));
  fs.writeFileSync(path.join(OUT, 'matrix.json'), JSON.stringify([...touched].sort()));
  console.log('Yeniden işlenecek bölümler:', [...touched].join(', '));
} else if (cmd === 'plan') {
  const claude = await import('../server/lib/claude.js');
  const plan = JSON.parse(fs.readFileSync(PLAN, 'utf8'));
  const ep = arg ? plan.episodes.find((e) => e.id === arg) : plan.episodes.find((e) => !e.done);
  if (!ep) throw new Error('Üretilecek uzun video kalmadı (ci/long_plan.json)');
  const ch = channels.find((c) => c.id === ep.channel);
  console.log(`Uzun video: ${ep.title} (${ep.topics.length} bölüm)`);
  const segments = [];
  for (let i = 0; i < ep.topics.length; i++) {
    const rank = ep.topics.length - i;
    const s = await claude.longSegment(ch, { topic: ep.topics[i], rank, total: ep.topics.length, series: ep.series });
    console.log(`  #${rank} ${s.answer}: ${s.beats.length} sahne, ${s.beats.map((b) => b.line).join(' ').split(/\s+/).length} kelime`);
    segments.push(s);
  }
  const wrap = await claude.longWrap(ch, { title: ep.title, answers: segments.map((s) => s.answer) });
  const first = segments[0].beats[0];
  segments[0].beats.unshift(...wrap.intro.map((line, k) => ({ kind: 'intro', set: 'city', action: k === wrap.intro.length - 1 ? 'think' : 'wide', role: 'villager', creature: first.creature, color: 'brown',
    card: k === 0 ? String(wrap.thumb || '').slice(0, 18) : '', tone: k === 0 ? 'mystery' : 'build', line, year: '' })));
  const last = segments[segments.length - 1];
  last.beats.push(...wrap.outro.map((line) => ({ set: 'town', action: 'crowd', role: 'villager', creature: last.beats[0].creature, color: 'brown', card: '', tone: 'calm', line, year: '' })));
  if (ep.style === 'footage') {
    // belgesel modu: her cümle için arşivde aranacak 2 görsel sorgu (dönemine uygun, somut)
    for (const s of segments) {
      const txt = await claude.nimText(`Bir belgesel için arşiv görüntüsü arıyoruz (Archive.org, Wikimedia Commons, Library of Congress, NASA). Olay: ${s.answer} (${s.year || ''} ${s.place || ''}).
Her satır için TEK satır yaz: <no>|<sorgu 1>;<sorgu 2>
Sorgular İngilizce, 2-5 kelime, arşivde gerçekten bulunabilecek somut görüntüler (dönemine uygun: "1919 Boston harbor", "brewery vats", "dancing crowd engraving", "Siberian forest aerial"). Kişi adı, kan, ölüm görüntüsü yok. Başka bir şey yazma.
${s.beats.map((b, k) => `${k + 1}. ${b.line}`).join('\n')}`);
      const rows = {}; for (const l of String(txt).split(/\n+/)) { const m = l.match(/^\s*(\d+)\s*\|\s*(.+)$/); if (m) rows[Number(m[1]) - 1] = m[2].split(';').map((x) => x.trim()).filter(Boolean).slice(0, 2); }
      s.beats.forEach((b, k) => { b.q = rows[k] || rows[k - 1] || [`${s.answer} ${s.year || ''}`.trim()]; });
    }
    for (const b of segments[0].beats.filter((x) => x.kind === 'intro')) b.q = segments.map((x) => `${x.answer} ${x.year || ''}`.trim()).slice(0, 2);
  }
  fs.writeFileSync(SCRIPT, JSON.stringify({ episode: ep, wrap, segments }, null, 1));
  fs.writeFileSync(path.join(OUT, 'style.txt'), ep.style || '3d');
  // kontrol için tüm anlatımı kayda yaz (Actions günlüğünden okunabilsin)
  for (const s of segments) { console.log(`\n=== ${s.answer} ===`); s.beats.forEach((b, k) => console.log(`  ${String(k + 1).padStart(2)} [${b.set}/${b.action}${b.creature && ['chase', 'flee', 'animals', 'breed', 'release'].includes(b.action) ? '/' + b.creature : ''}${b.card ? ' «' + b.card + '»' : ''}] ${b.line}`)); }
  fs.writeFileSync(path.join(OUT, 'matrix.json'), JSON.stringify(segments.map((_, i) => i)));
  console.log('Senaryo hazır:', SCRIPT);
} else if (cmd === 'seg') {
  const gemini = await import('../server/lib/gemini.js');
  const { duration: probe, finishVideo } = await import('../server/lib/ffmpeg.js');
  const { episode: ep, segments } = JSON.parse(fs.readFileSync(SCRIPT, 'utf8'));
  const ch = channels.find((c) => c.id === ep.channel);
  const i = Number(arg), seg = segments[i];
  const dir = path.join(OUT, `tmp_${i}`); fs.mkdirSync(dir, { recursive: true });
  const voice = ch.storyVoice || ch.horrorVoice || 'am_michael';
  const beats = [], lines = []; let t = 0, introEnd = 0;
  for (const b of seg.beats) {
    const raw = path.join(dir, `b${beats.length}_raw.wav`), audio = path.join(dir, `b${beats.length}.wav`);
    await gemini.tts(b.line, raw, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice, speed: TS_SPEED[b.tone] || 1.02 });
    const fx = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/voicefx.py'), raw, audio, b.tone || 'calm'], { encoding: 'utf8' });
    if (fx.status !== 0) fs.copyFileSync(raw, audio);
    const dur = Math.max(2.8, (await probe(audio)) + 0.45) + (b.kind === 'reveal' ? 1.4 : 0);
    beats.push({ ...b, audio, dur }); lines.push({ start: t, end: t + dur, text: b.line }); t += dur;
    if (b.kind === 'intro') introEnd = t;
  }
  let footage = ep.style === 'footage';
  const story3d = { mode: 'story', series: ep.series || 'TRUE STORIES', accent: ch.storyAccent || '#ffb02e', w: 1280, h: 720, fps: 30, ss: 1.25, beats };
  let spec = footage ? { mode: 'doc', beats, om_dir: process.env.OM_DIR || '/tmp/om', max_clips: 150, answer: seg.answer, year: seg.year, place: seg.place } : story3d;
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const rawV = path.join(dir, 'raw.mp4'), wav = path.join(dir, 'mix.wav');
  let r;
  if (footage) {
    try { await (async () => {
    // arşiv görüntüsü (OpenMontage araçları) + üstüne kartlar
    const base = path.join(dir, 'base.mp4');
    r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'tools/footage.py'), path.join(dir, 'spec.json'), base, path.join(OUT, `seg_${i}_credits.json`)], { encoding: 'utf8', maxBuffer: 1e8, stdio: ['ignore', 'pipe', 'pipe'] });
    console.log((r.stdout || '').trim().split('\n').slice(-40).join('\n'));
    if (r.status !== 0) throw new Error('arşiv görüntüsü: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-4).join(' | '));
    const T = (x) => { const h = Math.floor(x / 3600), m = Math.floor(x / 60) % 60, s2 = (x % 60).toFixed(2).padStart(5, '0'); return `${h}:${String(m).padStart(2, '0')}:${s2}`; };
    const esc = (t) => String(t).replace(/[{}\\]/g, '').toUpperCase();
    let ev = '', t0 = 0;
    for (const b of beats) {
      if (b.card && b.kind !== 'reveal') ev += `Dialogue: 1,${T(t0 + 0.1)},${T(t0 + Math.min(b.dur, 3.2))},Card,,0,0,0,,${esc(b.card)}\n`;
      if (b.year && b.kind !== 'intro') ev += `Dialogue: 0,${T(t0)},${T(t0 + b.dur)},Year,,0,0,0,,${esc(b.year)}\n`;
      if (b.kind === 'reveal') ev += `Dialogue: 2,${T(t0 + 0.1)},${T(t0 + b.dur)},Small,,0,0,0,,{\\pos(960,330)}IT'S CALLED\nDialogue: 2,${T(t0 + 0.1)},${T(t0 + b.dur)},Big,,0,0,0,,{\\pos(960,470)}${esc(b.card)}\n`;
      t0 += b.dur;
    }
    fs.copyFileSync(path.join(ROOT, 'server', 'assets', 'Anton-Regular.ttf'), path.join(dir, 'Anton-Regular.ttf'));
    fs.writeFileSync(path.join(dir, 'ov.ass'), `[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Card,Anton,110,&H004DE1FF,&H00FFFFFF,&H00101010,&HB4000000,0,0,0,0,100,100,2,0,3,10,0,8,60,60,70,1\nStyle: Year,Anton,60,&H00FFFFFF,&H00FFFFFF,&H00101010,&HB4000000,0,0,0,0,100,100,1,0,3,8,0,9,50,50,40,1\nStyle: Small,Anton,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,2,0,1,6,3,5,60,60,0,1\nStyle: Big,Anton,150,&H002EB0FF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,2,0,1,10,5,5,60,60,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n${ev}`);
    const ff = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', base, '-vf', 'ass=ov.ass:fontsdir=.', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', rawV], { cwd: dir, encoding: 'utf8' });
    if (ff.status !== 0) throw new Error('kart katmanı: ' + ff.stderr.slice(-300));
    })(); } catch (e) {
      // uygun arşiv görüntüsü yoksa bu bölüm 3D ile yapılır (video yine de çıkar)
      console.warn(`ARŞİV OLMADI, 3D'ye geçiliyor: ${String(e.message).slice(0, 300)}`);
      footage = false; spec = story3d; fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
      fs.rmSync(path.join(OUT, `seg_${i}_credits.json`), { force: true });
    }
  }
  if (!footage) {
    r = spawnSync('node', [path.join(ROOT, 'tools/render3d.mjs'), path.join(dir, 'spec.json'), rawV], { encoding: 'utf8', maxBuffer: 1e8 });
    if (r.status !== 0) throw new Error('3D render: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
    console.log(r.stdout.trim().split('\n').pop());
  }
  r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/mix3d.py'), path.join(dir, 'spec.json'), wav], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('3D ses: ' + (r.stderr || '').trim().split('\n').slice(-2).join(' | '));
  // kapak adayı: altyazısız ham görüntüden, en hareketli sahnenin ortası
  const BIG = ['chase', 'flee', 'animals', 'flood', 'release', 'money', 'crowd', 'breed'];
  let ti = beats.findIndex((b) => BIG.includes(b.action) && b.kind !== 'reveal' && b.kind !== 'intro'); if (ti < 0) ti = Math.floor(beats.length / 2);
  const at = beats.slice(0, ti).reduce((a, b) => a + b.dur, 0) + beats[ti].dur * 0.5;
  spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', at.toFixed(2), '-i', rawV, '-frames:v', '1', path.join(OUT, `seg_${i}.png`)]);
  await finishVideo({ video: rawV, audio: wav, lines, dir, out: path.join(OUT, `seg_${i}.mp4`), language: 'en', vertical: false, bar: false });
  fs.writeFileSync(path.join(OUT, `seg_${i}.json`), JSON.stringify({ i, duration: t, introEnd, answer: seg.answer }));
  fs.rmSync(dir, { recursive: true, force: true });
  console.log(`Bölüm ${i} hazır (${t.toFixed(1)} sn)`);
} else if (cmd === 'join') {
  const { run, duration: probe } = await import('../server/lib/ffmpeg.js');
  const { episode: ep, wrap, segments } = JSON.parse(fs.readFileSync(SCRIPT, 'utf8'));
  const ch = channels.find((c) => c.id === ep.channel);
  const files = segments.map((_, i) => path.join(OUT, `seg_${i}.mp4`));
  const missing = files.filter((f) => !fs.existsSync(f));
  if (missing.length) throw new Error('Eksik bölümler: ' + missing.map((f) => path.basename(f)).join(', '));
  fs.writeFileSync(path.join(OUT, 'list.txt'), files.map((f) => `file '${path.basename(f)}'`).join('\n'));
  const name = `${ep.date}_${ep.id}`, file = path.join(OUT, `${name}.mp4`);
  await run(['-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', '-movflags', '+faststart', path.resolve(file)], { cwd: OUT });
  // bölüm işaretleri: ilk bölüm açılışı içerir
  let t = 0; const chap = [];
  for (let i = 0; i < files.length; i++) {
    const d = await probe(files[i]);
    if (i === 0) chap.push('00:00 Intro');
    const ie = i === 0 && fs.existsSync(path.join(OUT, 'seg_0.json')) ? JSON.parse(fs.readFileSync(path.join(OUT, 'seg_0.json'), 'utf8')).introEnd || 12 : 0;
    chap.push(`${ts(i === 0 ? Math.max(10, ie) : t)} #${segments.length - i} ${segments[i].answer}`);
    t += d;
  }
  const total = await probe(file);
  // kapak: altyazısız kare (en hareketli sahne) + büyük yazı üstte
  const thumb = path.join(OUT, `${name}.jpg`), fr = path.join(OUT, 'frame.png');
  const cand = [1, 3, 0, 2, 4].map((k) => path.join(OUT, `seg_${k}.png`)).find((f) => fs.existsSync(f));
  if (cand) await run(['-y', '-i', cand, '-vf', 'scale=1920:1080', fr]);
  else await run(['-y', '-ss', '30', '-i', path.resolve(files[0]), '-frames:v', '1', fr]);
  const tt = String(wrap.thumb || 'IT BACKFIRED').toUpperCase().replace(/[\\{}]/g, '');
  fs.copyFileSync(path.join(ROOT, 'server', 'assets', 'Anton-Regular.ttf'), path.join(OUT, 'Anton-Regular.ttf'));
  fs.writeFileSync(path.join(OUT, 'thumb.ass'), `[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: T,Anton,200,&H004DE1FF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,2,0,1,14,8,8,80,80,60,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\nDialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,${tt}\n`);
  await run(['-y', '-i', 'frame.png', '-vf', 'eq=contrast=1.12:saturation=1.3,ass=thumb.ass:fontsdir=.', '-frames:v', '1', '-q:v', '2', path.basename(thumb)], { cwd: OUT });
  if (!/^\d/.test(process.env.NO_HUMANIZE || '')) { try { const claude = await import('../server/lib/claude.js'); wrap.description = await claude.humanizeDesc(wrap.description, { title: ep.title }); } catch (e) { console.warn('humanizer:', e.message); } }
  // arşiv görüntüsü künyeleri (CC BY gibi lisanslar kaynak göstermeyi şart koşar)
  const cred = []; for (let k = 0; k < files.length; k++) { const f = path.join(OUT, `seg_${k}_credits.json`); if (fs.existsSync(f)) cred.push(...JSON.parse(fs.readFileSync(f, 'utf8'))); }
  const uniq = [...new Map(cred.map((c) => [c.source_url, c])).values()];
  // YouTube açıklaması en fazla 5000 karakter: künyeler sabitlenmiş yoruma (10.000 karakter) gider
  const short = (c) => `${(c.creator || c.source).replace(/\s*\(.*?\)\s*/g, ' ').trim().slice(0, 40)} (${(c.license || 'see source').replace(/^http:\/\/creativecommons\.org\/publicdomain\/mark\/1\.0\/$/, 'Public domain')}): ${c.source_url}`;
  const credTxt = uniq.length ? `\n\nArchival images: public domain and Creative Commons. Full credits in the pinned comment.` : '';
  const pinned = uniq.length ? `Image credits (public domain / Creative Commons):\n${uniq.map(short).join('\n')}` : '';
  const desc = `${wrap.description}\n\nChapters:\n${chap.join('\n')}\n\nWhich one was the craziest? Tell me in the comments.${credTxt}`;
  fs.writeFileSync(path.join(OUT, `${name}.txt`), `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${ep.title}\n\nAÇIKLAMA:\n${desc}\n\nETİKETLER:\n${(wrap.tags || []).join(', ')}${pinned ? `\n\nSABİTLENMİŞ YORUM (videoyu yükledikten sonra yorum olarak yaz ve sabitle — CC BY lisansları kaynak göstermeyi şart koşar):\n${pinned}` : ''}\n\nBİLGİLER:\n${segments.map((s) => `#${s.answer} (${s.year}${s.place ? ', ' + s.place : ''}): ${(s.facts || []).join(' / ')}`).join('\n')}\n\nSÜRE: ${ts(total)} (${Math.round(total)} sn)\n\nYÜKLERKEN: yatay uzun video; kapak ${path.basename(thumb)}; ${uniq.length ? `gerçek arşiv görüntüsü + yapay zekâ seslendirme; ${uniq.length} kaynak künyesini sabitlenmiş yorum olarak ekle. 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR (görüntüler gerçek arşiv, değiştirilmedi)` : "'Değiştirilmiş veya yapay içerik' sorusuna HAYIR (kodla yapılmış low-poly 3D animasyon)"}.\n`);
  for (const f of ['list.txt', 'frame.png', 'thumb.ass', 'Anton-Regular.ttf']) fs.rmSync(path.join(OUT, f), { force: true });
  fs.writeFileSync(path.join(OUT, 'name.txt'), name);
  console.log(`Uzun video hazır: ${file} (${ts(total)})`);
} else if (cmd === 'done') {
  // en güncel plan dosyasına "üretildi" işareti (git pull'dan SONRA çalışır, çakışma olmaz)
  const { episode: ep, segments } = JSON.parse(fs.readFileSync(SCRIPT, 'utf8'));
  const plan = JSON.parse(fs.readFileSync(PLAN, 'utf8'));
  const e = plan.episodes.find((x) => x.id === ep.id); if (e) { e.done = new Date().toISOString().slice(0, 10); e.answers = segments.map((s) => s.answer); }
  fs.writeFileSync(PLAN, JSON.stringify(plan, null, 2) + '\n');
} else {
  console.error('Kullanım: long-produce.js plan [id] | fix [bölümler] | seg <i> | join | done'); process.exit(2);
}
