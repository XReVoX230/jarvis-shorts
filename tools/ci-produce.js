// GitHub Actions'ta çalışan günlük üretim: her kanal için perDay kadar Shorts üretir,
// out/ klasörüne MP4 + başlık/açıklama dosyası yazar, telefona ntfy bildirimi atar.
// Kullanım: node tools/ci-produce.js [kanal_id]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

process.env.TTS_ENGINE ||= 'edge';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'out');
const HIST = path.join(ROOT, 'ci', 'history.json');
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(path.dirname(HIST), { recursive: true });

const claude = await import('../server/lib/claude.js');
const gemini = await import('../server/lib/gemini.js');
const { render, run, duration: probe, finishVideo } = await import('../server/lib/ffmpeg.js');
const { spawnSync } = await import('node:child_process');
const sharp = (await import('sharp')).default;
const flux = await import('../server/lib/flux.js');

const only = (process.argv[2] || '').trim();
const forceFormat = (process.argv[3] || process.env.FORMAT || '').trim(); // story | arcade
const channels = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'channels.json'), 'utf8'))
  .filter((c) => !only || c.id === only);
const hist = fs.existsSync(HIST) ? JSON.parse(fs.readFileSync(HIST, 'utf8')) : {};
const RUN_URL = process.env.RUN_URL || '';
const today = new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Istanbul' });

async function ntfy(title, message, priority = 3, tags = []) {
  const topic = process.env.NTFY_TOPIC;
  if (!topic) return;
  try {
    await fetch((process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, ''), {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, title: `JARVIS · ${title}`, message, priority, tags, ...(RUN_URL ? { click: RUN_URL } : {}) })
    });
  } catch (e) { console.warn('ntfy gönderilemedi:', e.message); }
}

// açıklamayı humanizer'dan geçir (plan nesnesinde güncellenir, ntfy de yeni hâli gönderir)
async function humanize(p) { p.description = await claude.humanizeDesc(p.description, { title: p.title, hide: p.answer ? String(p.answer).replace(/^the\s+/i, '') : '' }); return p.description; }
const b64h = (t) => `=?UTF-8?B?${Buffer.from(String(t), 'utf8').toString('base64')}?=`;
// Hashtag düzeni: en fazla 5 tane, ilk üçü başlığın üstünde görünür. #Shorts + kanalın format etiketleri + modelin önerdiği konuya özel 1 etiket.
function fixHashtags(text, ch, fmt) {
  const body = String(text || '').replace(/#[\p{L}\p{N}_]+/gu, '').replace(/[ \t]+\n/g, '\n').trim();
  const fromModel = (String(text || '').match(/#[\p{L}\p{N}_]+/gu) || []).map((h) => h.toLowerCase());
  const base = (ch.hashtags?.[fmt] || []).map((h) => h.toLowerCase());
  const extra = fromModel.find((h) => !base.includes(h) && !['#shorts', '#viral', '#fyp', '#foryou'].includes(h));
  const tags = [...new Set(['#shorts', ...base.slice(0, 3), ...(extra ? [extra] : [])])].slice(0, 5);
  return `${body}\n\n${tags.join(' ')}`;
}
let CUR_FMT = 'story';

// Videoyu doğrudan telefona gönderir (ntfy eki, en fazla ~15 MB, 3 saat saklanır)
// Akıcılık kapısı: motion_qa geçmeyen video "_QA_KALDI" adıyla işaretlenir, yüklenmez
function motionGate(file) {
  const r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'tools/motion_qa.py'), file], { encoding: 'utf8' });
  const rep = (r.stdout || '').trim().split('\n')[0] || 'motion_qa çalışmadı';
  if (r.status === 0) return { ok: true, rep };
  const bad = file.replace(/\.mp4$/, '_QA_KALDI.mp4');
  try { fs.renameSync(file, bad); const t = file.replace(/\.mp4$/, '.txt'); if (fs.existsSync(t)) fs.appendFileSync(t, `\n⛔ AKICILIK KONTROLÜ GEÇMEDİ — YÜKLEME!\n${rep}\n`); } catch {}
  return { ok: false, rep, bad };
}

// Konu tekrarı kapısı: son 30 başlıkla anahtar kelime/sayı örtüşmesi yüksekse yükleme
const STOP = new Set('the a an of and to in on for vs is was who that this with how why what his her their your you shorts surprise'.split(' '));
const keys = (t) => new Set(String(t).toLowerCase().replace(/#\w+/g, '').match(/[a-z0-9']+/g)?.filter((w) => w.length > 2 && !STOP.has(w)) || []);
function dupOf(ch, title) {
  const k = keys(title); const prev = (hist[ch.id] || []).slice(0, -1).slice(-30);
  for (const p of prev) { const q = keys(p); const inter = [...k].filter((w) => q.has(w)).length; const num = [...k].some((w) => /^\d{2,}$/.test(w) && q.has(w));
    if (inter / Math.max(1, Math.min(k.size, q.size)) >= 0.6 || (num && inter >= 2)) return p; }
  return null;
}

async function sendVideo(file, fname, ch, plan, duration) {
  const dup = dupOf(ch, plan.title);
  if (dup) { const bad = file.replace(/\.mp4$/, '_TEKRAR.mp4'); try { fs.renameSync(file, bad); } catch {} await ntfy(`JARVIS · ${ch.name} KONU TEKRARI ⛔`, `${plan.title}\n≈ "${dup}"\nYÜKLEME.`, 4, ['no_entry']); return; }
  const qa = motionGate(file); console.log(`[motion_qa] ${qa.rep} → ${qa.ok ? 'GEÇTİ' : 'KALDI'}`);
  if (!qa.ok) { await ntfy(`JARVIS · ${ch.name} videosu KALİTEDEN KALDI ⛔`, `${plan.title}\n\nAkıcılık kontrolü geçmedi, YÜKLEME.\n${qa.rep}`, 4, ['no_entry']); return; }
  const topic = process.env.NTFY_TOPIC; if (!topic) return;
  const server = (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
  const msg = `${plan.title}\n\n${plan.description}\n\n(${Math.round(duration)} sn)`;
  // ntfy.sh ücretsiz ek sınırı pratikte ~2 MB: telefona 540p ön izleme kopyası (YouTube'a yüklenecek asıl dosya GitHub'daki tam kalite)
  const send = file.replace(/\.mp4$/, '_tel.mp4');
  const kb = Math.max(160, Math.floor((1.7 * 8 * 1024) / Math.max(5, duration)) - 56);
  try { await run(['-y', '-i', file, '-vf', 'scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', `${kb}k`, '-maxrate', `${kb}k`, '-bufsize', `${kb * 2}k`, '-c:a', 'aac', '-b:a', '48k', '-ac', '1', '-movflags', '+faststart', send]); } catch (e) { console.warn('telefon kopyası:', e.message); }
  let ok = false;
  if (fs.existsSync(send)) {
    console.log(`ntfy eki: ${fname} ${(fs.statSync(send).size / 1048576).toFixed(2)} MB`);
    try {
      const r = await fetch(`${server}/${topic}`, { method: 'PUT', body: fs.readFileSync(send),
        headers: { Filename: fname, Title: b64h(`JARVIS · ${ch.name} videosu`), Message: b64h((msg + '\n\nTelefon ön izlemesi. Asıl kalite GitHub\'da.').slice(0, 1500)), Tags: 'movie_camera', Priority: '4' } });
      ok = r.ok; console.log(`ntfy video eki: ${r.status} ${r.ok ? '' : (await r.text()).slice(0, 200)}`);
    } catch (e) { console.warn('ntfy video eki gönderilemedi:', e.message); }
    fs.rmSync(send, { force: true });
  }
  if (!ok) await ntfy(`JARVIS · ${ch.name} videosu hazır`, `${msg}\n\nVideo eki gönderilemedi; GitHub'dan indir: ${RUN_URL || 'Actions sayfası'}`, 4, ['movie_camera']);
}

const esc = (t) => String(t || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// Model geçersiz SVG verirse kullanılan sade kart
function fallbackSvg(ch, scene, W, H) {
  const words = String(scene.on_screen_text || scene.narration || ch.name).split(/\s+/).slice(0, 8);
  const lines = []; for (let i = 0; i < words.length; i += 3) lines.push(words.slice(i, i + 3).join(' '));
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
<defs><radialGradient id="g"><stop offset="0" stop-color="${ch.color || '#444'}" stop-opacity=".55"/><stop offset="1" stop-color="#05060a"/></radialGradient></defs>
<rect width="100%" height="100%" fill="#05060a"/><rect width="100%" height="100%" fill="url(#g)"/>
${lines.map((l, i) => `<text x="50%" y="${H * 0.36 + i * 120}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="96" fill="#fff">${esc(l.toUpperCase())}</text>`).join('\n')}
</svg>`;
}

async function mapLimit(items, n, fn) {
  const out = new Array(items.length); let i = 0;
  await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => { while (i < items.length) { const k = i++; out[k] = await fn(items[k], k); } }));
  return out;
}

async function produceOne(ch, n) {
  const W = 1080, H = 1920;
  const photo = ch.visuals === 'photo';
  const plan = await claude.planVideo(ch, { format: 'short', visualMode: photo ? 'photo' : 'image', recentTitles: (hist[ch.id] || []).slice(-30) });
  console.log(`[${ch.id}] Plan: ${plan.title} (${plan.scenes.length} sahne)`);
  const dir = path.join(OUT, `tmp_${ch.id}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const used = { photo: 0, svg: 0, card: 0 };
  const seed = Math.floor(Math.random() * 1e8); // aynı videoda benzer görsel dili için yakın tohumlar
  const scenes = await mapLimit(plan.scenes, 2, async (s, i) => {
    const o = { ...s }, base = path.join(dir, `s${String(i).padStart(3, '0')}`);
    o.image = base + '.png';
    let ok = false;
    if (photo) {
      try { await flux.image(s.visual_prompt, base + '.raw', { vertical: true, seed: seed + i }); await sharp(base + '.raw').resize(1080, 1920, { fit: 'cover' }).png().toFile(o.image); ok = true; used.photo++; }
      catch (e) { console.warn(`[${ch.id}] sahne ${i + 1} foto olmadı: ${e.message.slice(0, 140)}`); }
    }
    if (!ok) {
      try { const svg = await claude.svgFrame(ch, s, { width: W, height: H, index: i }); await sharp(Buffer.from(svg)).png().toFile(o.image); used.svg++; }
      catch (e) { console.warn(`[${ch.id}] sahne ${i + 1} SVG yedeğe düştü: ${e.message.slice(0, 120)}`); await sharp(Buffer.from(fallbackSvg(ch, s, W, H))).png().toFile(o.image); used.card++; }
    }
    if (s.narration?.trim()) { o.audio = base + '.wav'; await gemini.tts(s.narration, o.audio, { lang: ch.language, edgeVoice: ch.edgeVoice, localVoice: ch.localVoice }); }
    return o;
  });
  console.log(`[${ch.id}] görseller:`, used);
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  const r = await render(scenes, { vertical: true, dir, out: file, language: ch.language, hook: plan.scenes[0]?.on_screen_text });
  fs.rmSync(dir, { recursive: true, force: true });
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${plan.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(plan), ch, CUR_FMT)}\n\nETİKETLER:\n${(plan.tags || []).join(', ')}\n\nSÜRE: ${r.duration.toFixed(1)} sn\n\nYÜKLERKEN: 'Değiştirilmiş veya yapay içerik' sorusuna EVET de (görseller yapay zekâ ile üretildi).\n`);
  (hist[ch.id] ||= []).push(plan.title);
  await sendVideo(file, `${name}.mp4`, ch, plan, r.duration);
  return { title: plan.title, duration: r.duration, used };
}

// Retro piksel quiz videosu
async function arcadeOne(ch, n) {
  const plan = await claude.quizPlan(ch, { recentTitles: (hist[ch.id] || []).slice(-30) });
  console.log(`[${ch.id}] Quiz: ${plan.prompt} (${plan.answers.length} cevap)`);
  const dir = path.join(OUT, `tmp_${ch.id}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const say = async (text, k) => { const f = path.join(dir, `b${k}.wav`); await gemini.tts(text, f, { lang: ch.language, edgeVoice: ch.edgeVoice, localVoice: ch.localVoice }); return f; };
  const beats = [];
  const mk = async (kind, text, extra, minDur) => { const audio = await say(text, beats.length); const d = await probe(audio); beats.push({ kind, caption: text, audio, dur: Math.max(minDur, kind === 'answer' ? (d + 0.6) / 0.88 : d + 0.5), ...extra }); };
  await mk('intro', plan.intro, {}, 3.2);
  beats.push({ kind: 'countdown', caption: '', dur: Number(process.env.QUIZ_THINK_SECONDS || 3.5) }); // izleyiciye düşünme süresi
  for (const a of plan.answers) await mk('answer', a.line, { name: a.name, tier: a.tier, points: a.points }, 3.6);
  await mk('outro', plan.outro, {}, 3.4);
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  const c = (ch.color || '#28e678').replace('#', '');
  const spec = { brand: ch.name.toUpperCase(), color: [0, 2, 4].map((i) => parseInt(c.slice(i, i + 2), 16)), prompt: plan.prompt, out: file, beats };
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/arcade.py'), path.join(dir, 'spec.json')], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('arcade: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
  const dur = beats.reduce((a, b) => a + b.dur, 0);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${plan.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(plan), ch, CUR_FMT)}\n\nETİKETLER:\n${(plan.tags || []).join(', ')}\n\nSÜRE: ${dur.toFixed(1)} sn\n\nYÜKLERKEN: Görseller kodla çizildi, gerçekçi değil; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(plan.title);
  await sendVideo(file, `${name}.mp4`, ch, plan, dur);
  return { title: `[Quiz] ${plan.prompt}`, duration: dur, used: { photo: 0, svg: 0, card: 0 }, arcade: true };
}

// ---- Piksel hikâye: anlatıcı karakter + büyük bilgi kartı (anlaşılır, yakınlaştırma yok) ----
async function pixelStoryOne(ch, n) {
  const plan = await claude.pixelStory(ch, { recentTitles: (hist[ch.id] || []).slice(-30) });
  console.log(`[${ch.id}] Piksel hikâye: ${plan.title} (${plan.beats.length} sahne)`);
  const dir = path.join(OUT, `tmp_${ch.id}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const beats = [];
  for (const b of plan.beats) {
    const audio = path.join(dir, `b${beats.length}.wav`);
    await gemini.tts(b.line, audio, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: ch.localVoice });
    beats.push({ kind: 'line', scene: b.scene, speaker: 'NARRATOR', npc: null, card: b.card, caption: b.line, audio, dur: Math.max(2.6, (await probe(audio)) + 0.5) });
  }
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  const c = (ch.color || '#aa6eff').replace('#', '');
  const spec = { series: ch.name.toUpperCase(), sub: ch.storyLabel || (plan.true_story ? 'TRUE STORY' : 'STORY'), host: ch.host || 'hero', host_talks: true, color: [0, 2, 4].map((i) => parseInt(c.slice(i, i + 2), 16)), out: file, beats };
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/rpg.py'), path.join(dir, 'spec.json')], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('piksel hikâye: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
  const dur = beats.reduce((a, b) => a + b.dur, 0);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${plan.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(plan), ch, CUR_FMT)}\n\nETİKETLER:\n${(plan.tags || []).join(', ')}\n\nSÜRE: ${dur.toFixed(1)} sn\n\nYÜKLERKEN: Piksel çizim, gerçekçi değil; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(plan.title);
  await sendVideo(file, `${name}.mp4`, ch, plan, dur);
  return { title: plan.title, duration: dur, used: { photo: 0, svg: 0, card: 0 }, pixel: true };
}

// ---- İnteraktif piksel RPG dizisi ----
const NTFY = () => (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
const VOTES = path.join(ROOT, 'ci', 'votes.json');
const epTime = (e) => e?.at || (e?.date ? Date.parse(`${e.date}T00:00:00+03:00`) : 0);
// ntfy.sh mesajları ~12 saat saklar; oy-topla.yml 3 saatte bir ci/votes.json'a yazar, burası ikisine de bakar
async function readVote(ch, key = ch.id, since = 0) {
  const topic = process.env.NTFY_TOPIC;
  if (topic) try {
    const r = await fetch(`${NTFY()}/${topic}-oy/json?poll=1&since=4d`, { signal: AbortSignal.timeout(15000) });
    const msgs = (await r.text()).trim().split('\n').filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } })
      .filter((m) => m?.event === 'message' && m.time * 1000 >= since && new RegExp(`^${key}:[AB]$`).test(String(m.message).trim()));
    if (msgs.length) return String(msgs[msgs.length - 1].message).trim().slice(-1);
  } catch (e) { console.warn('oy okunamadı:', e.message); }
  try { const v = JSON.parse(fs.readFileSync(VOTES, 'utf8'))[key]; if (v && v.t >= since) return v.v; } catch {}
  return null;
}

const VOICES = { NARRATOR: null, OLD_MAN: 'bm_george', WIZARD: 'bm_fable', KNIGHT: 'bm_lewis', MERCHANT: 'am_eric', RIVAL: 'am_onyx' };
async function rpgOne(ch, n) {
  const sf = path.join(ROOT, 'ci', `series_${ch.id}.json`);
  const series = fs.existsSync(sf) ? JSON.parse(fs.readFileSync(sf, 'utf8')) : { ...(ch.series || {}), episodes: [] };
  series.title ||= 'PIXEL QUEST'; series.hero ||= 'KAI';
  series.world ||= 'A cozy 8-bit fantasy kingdom with villages, forests, dungeons and an ancient secret under the castle.';
  series.heroDesc ||= 'a brave but clumsy farm boy with a red cape and a wooden sword';
  const last = series.episodes[series.episodes.length - 1];
  if (last && !last.picked) {
    const v = await readVote(ch, ch.id, epTime(last));
    last.picked = v || (Math.random() < 0.5 ? 'A' : 'B');
    last.pickedBy = v ? 'oy' : 'rastgele';
    console.log(`[${ch.id}] önceki bölümün seçimi: ${last.picked} (${last.pickedBy})`);
  }
  const ep = await claude.rpgEpisode(ch, series);
  const epNo = series.episodes.length + 1;
  console.log(`[${ch.id}] RPG bölüm ${epNo}: ${ep.title}`);
  const dir = path.join(OUT, `tmp_${ch.id}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const beats = [];
  for (const b of ep.beats) {
    const spk = String(b.speaker || 'NARRATOR').toUpperCase().replace(/\s+/g, '_');
    const voice = spk === String(series.hero).toUpperCase() ? 'am_puck' : (VOICES[spk] ?? (spk === 'NARRATOR' ? ch.localVoice : 'am_echo'));
    const audio = path.join(dir, `b${beats.length}.wav`);
    await gemini.tts(b.line, audio, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice || ch.localVoice });
    beats.push({ kind: 'line', scene: b.scene, speaker: b.speaker, npc: b.npc, caption: b.line, audio, dur: Math.max(2.6, (await probe(audio)) + 0.7) });
  }
  const callout = `${ep.choice.question} Comment A or B. The most votes decides episode ${epNo + 1}!`;
  const ca = path.join(dir, 'choice.wav');
  await gemini.tts(callout, ca, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: ch.localVoice });
  const lastScene = beats[beats.length - 1];
  beats.push({ kind: 'choice', scene: lastScene.scene, npc: lastScene.npc, speaker: '', caption: ep.choice.question, a: ep.choice.a, b: ep.choice.b, audio: ca, dur: Math.max(5, (await probe(ca)) + 1.5) });
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  const c = (ch.color || '#aa6eff').replace('#', '');
  const spec = { series: series.title, episode: epNo, hero: series.hero, color: [0, 2, 4].map((i) => parseInt(c.slice(i, i + 2), 16)), out: file, beats };
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/rpg.py'), path.join(dir, 'spec.json')], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('rpg: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
  const dur = beats.reduce((a, b) => a + b.dur, 0);
  fs.rmSync(dir, { recursive: true, force: true });
  series.episodes.push({ n: epNo, date: today, at: Date.now(), title: ep.title, summary: ep.summary, choice: { a: ep.choice.a, b: ep.choice.b } });
  fs.writeFileSync(sf, JSON.stringify(series, null, 1));
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${ep.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(ep), ch, CUR_FMT)}\n\nETİKETLER:\n${(ep.tags || []).join(', ')}\n\nSEÇİM: A) ${ep.choice.a}  /  B) ${ep.choice.b}\nOylar: yorumlara bak, sonra ntfy bildirimindeki "A kazandı" ya da "B kazandı" düğmesine bas.\n\nSÜRE: ${dur.toFixed(1)} sn\n`);
  (hist[ch.id] ||= []).push(ep.title);
  await sendVideo(file, `${name}.mp4`, ch, ep, dur);
  // Oy düğmeleri: kullanıcı yorumları sayınca basar, sonraki bölüm bunu okur
  const topic = process.env.NTFY_TOPIC;
  if (topic) {
    const act = (k) => ({ action: 'http', label: `${k} kazandı`, url: `${NTFY()}/${topic}-oy`, method: 'POST', body: `${ch.id}:${k}`, clear: true });
    await fetch(NTFY(), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ topic, title: `JARVIS · ${ch.name} bölüm ${epNo} oylaması`,
      message: `A) ${ep.choice.a}\nB) ${ep.choice.b}\n\nYouTube yorumlarında hangisi çoksa onun düğmesine bas. Basmazsan sonraki bölüm rastgele seçer.`, tags: ['ballot_box'], actions: [act('A'), act('B')] }) }).catch(() => {});
  }
  return { title: ep.title, duration: dur, used: { photo: 0, svg: 0, card: 0 }, rpg: true };
}

// ---- 3D futbol hikâyesi ----
async function football3dOne(ch, n, given) {
  const plan = given || await claude.footballStory3d(ch, { recentTitles: (hist[ch.id] || []).slice(-30) });
  console.log(`[${ch.id}] 3D futbol: ${plan.title}`);
  const dir = path.join(OUT, `tmp_${ch.id}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const beats = [], lines = []; let t = 0;
  for (const b of plan.beats) {
    const audio = path.join(dir, `b${beats.length}.wav`);
    const tone = b.tone || 'calm', rawA = path.join(dir, `b${beats.length}_raw.wav`);
    // GOAT kapışması: genç enerjik spiker (Puck) + stadyum yankısı; diğer futbol hikâyeleri: belgesel anlatıcı
    const spk = plan.voice ? { voice: plan.voice, speed: GOAT_SPEED[tone] || 1.08, fx: 'arena' } : { voice: ch.localVoice, speed: FB_SPEED[tone] || 0.98, fx: tone };
    await gemini.tts(b.line, rawA, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: spk.voice, speed: spk.speed });
    voiceFx(rawA, audio, spk.fx);
    const dur = Math.max(b.stat ? 4.2 : 3.4, (await probe(audio)) + 0.7) + (b.kind === 'question' ? 1.8 : 0);
    beats.push({ ...b, audio, dur }); lines.push({ start: t, end: t + dur, text: b.line }); t += dur;
  }
  const spec = { mode: 'football', series: ch.name.toUpperCase(), accent: ch.color || '#28e678', w: 720, h: 1280, fps: 30, beats };
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const raw = path.join(dir, 'raw.mp4'), wav = path.join(dir, 'mix.wav');
  let r = spawnSync('node', [path.join(ROOT, 'tools/render3d.mjs'), path.join(dir, 'spec.json'), raw], { encoding: 'utf8', maxBuffer: 1e8 });
  if (r.status !== 0) throw new Error('3D render: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
  r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/mix3d.py'), path.join(dir, 'spec.json'), wav], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('3D ses: ' + (r.stderr || '').trim().split('\n').slice(-2).join(' | '));
  const name = `${today}_${ch.id}_${n}`, file = path.join(OUT, `${name}.mp4`);
  await finishVideo({ video: raw, audio: wav, lines, dir, out: file, language: 'en' });
  fs.rmSync(dir, { recursive: true, force: true });
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${plan.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(plan), ch, CUR_FMT)}\n\nETİKETLER:\n${(plan.tags || []).join(', ')}\n\nSÜRE: ${t.toFixed(1)} sn\n\nYÜKLERKEN: Kodla yapılmış low-poly 3D animasyon; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(plan.title);
  await sendVideo(file, `${name}.mp4`, ch, plan, t);
  return { title: plan.title, duration: t, used: { photo: 0, svg: 0, card: 0 }, f3d: true };
}

// ---- 3D low-poly gerilim dizisi ----
const H_MAXWAIT = Number(process.env.HORROR_MAXWAIT || 2); // oy gelmezse kaç yedek hikâyeden sonra dizi rastgele devam etsin

// duyguya göre konuşma hızı: fısıltı ve şok yavaş, panik hızlı
const TS_SPEED = { mystery: 0.98, build: 1.05, hype: 1.1, calm: 1.03 }; // TRUE STORIES: enerjik açıklayıcı tempo
const GOAT_SPEED = { mystery: 1.04, build: 1.08, hype: 1.12, calm: 1.06 };
const FB_SPEED = { mystery: 0.9, build: 0.96, hype: 1.06, calm: 0.98 };
function voiceFx(src, dst, mood) {
  const fx = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/voicefx.py'), src, dst, mood], { encoding: 'utf8' });
  if (fx.status !== 0) { console.warn('ses efekti:', (fx.stderr || '').trim().split('\n').pop()); fs.copyFileSync(src, dst); }
}
const MOOD_SPEED = { calm: 0.88, uneasy: 0.84, whisper: 0.8, panic: 1.0, shock: 0.8 };
async function h3dVoice(ch, dir, srcBeats) {
  const voice = ch.horrorVoice || 'am_michael';
  const beats = [], lines = []; let t = 0;
  for (const b of srcBeats) {
    const audio = path.join(dir, `b${beats.length}.wav`);
    const mood = b.mood || 'calm';
    const raw = path.join(dir, `b${beats.length}_raw.wav`);
    await gemini.tts(b.line, raw, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice, speed: MOOD_SPEED[mood] || 0.86 });
    if (b.phone_text) {
      // telefona düşen mesajı Alex tedirgin, yavaş sesle okur: cümle + kısa sessizlik + mesaj
      const pr = path.join(dir, `b${beats.length}_msg_raw.wav`), pm = path.join(dir, `b${beats.length}_msg.wav`), lf = path.join(dir, `b${beats.length}_line.wav`);
      await gemini.tts(b.phone_text, pr, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice, speed: 0.78 });
      voiceFx(raw, lf, mood); voiceFx(pr, pm, 'uneasy');
      await run(['-y', '-i', lf, '-i', pm, '-filter_complex', '[0:a]aresample=48000,apad=pad_dur=0.6[a];[1:a]aresample=48000[b];[a][b]concat=n=2:v=0:a=1', audio]);
    } else voiceFx(raw, audio, mood);
    // sindire sindire: her cümleden sonra nefes payı, telefon mesajına okuma süresi, siluete ekstra bekleme
    const dur = Math.max(4.0, (await probe(audio)) + 1.7) + (b.phone_text ? 0.6 : 0) + (b.event === 'figure' ? 1.0 : 0);
    beats.push({ ...b, audio, dur }); lines.push({ start: t, end: t + dur, text: b.line }); t += dur;
  }
  return { beats, lines, t, voice };
}

async function h3dRender(dir, spec, lines, file, opt = {}) {
  fs.writeFileSync(path.join(dir, 'spec.json'), JSON.stringify(spec));
  const raw = path.join(dir, 'raw.mp4'), wav = path.join(dir, 'mix.wav');
  let r = spawnSync('node', [path.join(ROOT, 'tools/render3d.mjs'), path.join(dir, 'spec.json'), raw], { encoding: 'utf8', maxBuffer: 1e8 });
  if (r.status !== 0) throw new Error('3D render: ' + (r.stderr || r.stdout || '').trim().split('\n').slice(-3).join(' | '));
  console.log(r.stdout.trim().split('\n').pop());
  r = spawnSync(process.env.PYTHON_BIN || 'python3', [path.join(ROOT, 'server/tools/mix3d.py'), path.join(dir, 'spec.json'), wav], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('3D ses: ' + (r.stderr || '').trim().split('\n').slice(-2).join(' | '));
  await finishVideo({ video: raw, audio: wav, lines, dir, out: file, language: 'en', vertical: (spec.h || 1280) >= (spec.w || 720), bar: opt.bar ?? true });
}

async function horrorOne(ch, n, opt = {}) {
  const key = `${ch.id}_h`;
  const sf = path.join(ROOT, 'ci', `series_${key}.json`);
  const series = fs.existsSync(sf) ? JSON.parse(fs.readFileSync(sf, 'utf8')) : { ...(ch.horror || {}), episodes: [] };
  series.title ||= '3:17 AM'; series.hero ||= 'Alex';
  series.heroDesc ||= 'a 16-year-old home alone for the weekend';
  series.premise ||= 'Every night at 3:17 AM, Alex gets a message from an unknown number that knows exactly what is happening inside the house.';
  const last = series.episodes[series.episodes.length - 1];
  let oneShot = !!opt.oneShot;
  if (last && !last.picked) {
    const v = await readVote(ch, key, epTime(last));
    if (v) { last.picked = v; last.pickedBy = 'oy'; }
    else if ((last.waited || 0) >= H_MAXWAIT && !oneShot) { last.picked = Math.random() < 0.5 ? 'A' : 'B'; last.pickedBy = 'rastgele (oy gelmedi)'; }
    else if (!oneShot) { last.waited = (last.waited || 0) + 1; oneShot = true; }
    if (!opt.oneShot) console.log(`[${ch.id}] bölüm ${last.n} oyu: ${last.picked || 'yok'} ${last.pickedBy || `→ yedek hikâye (${last.waited}/${H_MAXWAIT})`}`);
  }
  if (oneShot) return horrorShortOne(ch, n, series, sf, key);
  const ep = await claude.horrorEpisode(ch, series);
  const epNo = series.episodes.length + 1;
  console.log(`[${ch.id}] 3D bölüm ${epNo}: ${ep.title}`);
  const dir = path.join(OUT, `tmp_${key}_${n}`); fs.mkdirSync(dir, { recursive: true });
  const { beats, lines, t, voice } = await h3dVoice(ch, dir, ep.beats);
  const callout = `${ep.choice.question} Comment A or B. Most votes decides part ${epNo + 1}.`;
  const ca = path.join(dir, 'choice.wav');
  await gemini.tts(callout, ca, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice, speed: 0.9 });
  const lb = beats[beats.length - 1];
  const cdur = Math.max(6, (await probe(ca)) + 2.0);
  beats.push({ kind: 'choice', set: lb.set, shot: 'wide', pose: lb.pose, event: 'none', question: ep.choice.question, a: ep.choice.a, b: ep.choice.b, audio: ca, dur: cdur });
  lines.push({ start: t, end: t + cdur, text: '' });
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  await h3dRender(dir, { series: series.title, episode: epNo, accent: ch.color || '#a26eff', clock: '3:17', w: 720, h: 1280, fps: 30, beats }, lines, file);
  const dur = t + cdur;
  fs.rmSync(dir, { recursive: true, force: true });
  series.episodes.push({ n: epNo, date: today, at: Date.now(), title: ep.title, summary: ep.summary, choice: { a: ep.choice.a, b: ep.choice.b } });
  fs.writeFileSync(sf, JSON.stringify(series, null, 1));
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${ep.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(ep), ch, CUR_FMT)}\n\nETİKETLER:\n${(ep.tags || []).join(', ')}\n\nSEÇİM: A) ${ep.choice.a}  /  B) ${ep.choice.b}\nOylar: yorumlara bak, sonra ntfy'deki düğmeye bas.\n\nSÜRE: ${dur.toFixed(1)} sn\n\nYÜKLERKEN: Kodla yapılmış low-poly 3D animasyon, gerçekçi değil; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(ep.title);
  await sendVideo(file, `${name}.mp4`, ch, ep, dur);
  const topic = process.env.NTFY_TOPIC;
  if (topic) {
    const act = (k) => ({ action: 'http', label: `${k} kazandı`, url: `${NTFY()}/${topic}-oy`, method: 'POST', body: `${key}:${k}`, clear: true });
    await fetch(NTFY(), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ topic, title: `JARVIS · ${series.title} bölüm ${epNo} oylaması`,
      message: `A) ${ep.choice.a}\nB) ${ep.choice.b}\n\nYorumlarda hangisi çoksa ona bas. Oy gelmezse sıradaki dizi günü yedek hikâye çıkar.`, tags: ['ballot_box'], actions: [act('A'), act('B')] }) }).catch(() => {});
  }
  return { title: ep.title, duration: dur, used: { photo: 0, svg: 0, card: 0 }, h3d: true };
}

// Yedek: tek bölümlük, sonu bağlanan bağımsız korku hikâyesi (dizi oy beklerken)
async function horrorShortOne(ch, n, series, sf, key) {
  const label = ch.horror?.anthology || 'NIGHT STORIES';
  const GENRES = ['korku / gerilim', 'gizem (çözülen bir sır)', 'bilim kurgu (gece gökyüzünde/ormanda açıklanamayan bir şey)', 'hayatta kalma (ormanda kaybolma, fırtına)', 'zaman döngüsü / tuhaf gerçeklik', 'yanlış numara / tuhaf telefon', 'duygusal, ürpertici ama iç ısıtan sonlu hikâye', 'şehir efsanesi'];
  const genre = GENRES[series.oneshots?.length % GENRES.length || 0];
  series.oneshots ||= [];
  const ep = await claude.horrorOneShot(ch, { label, seriesTitle: series.title, recentTitles: series.oneshots.slice(-15).map((o) => o.title), genre });
  ep.title = String(ep.title).replace(/\s*#shorts\s*$/i, '').trim() + ' #Shorts';
  console.log(`[${ch.id}] yedek korku hikâyesi: ${ep.title}`);
  const dir = path.join(OUT, `tmp_${key}1_${n}`); fs.mkdirSync(dir, { recursive: true });
  const outroText = 'Would you have done the same? Tell me in the comments.';
  const src = [...ep.beats, { set: ep.beats[ep.beats.length - 1].set, shot: 'wide', pose: ep.beats[ep.beats.length - 1].pose, event: 'none', line: outroText, phone_text: '' }];
  const { beats, lines, t } = await h3dVoice(ch, dir, src);
  const name = `${today}_${ch.id}_${n}`;
  const file = path.join(OUT, `${name}.mp4`);
  await h3dRender(dir, { series: label, episode: series.oneshots.length + 1, subtitle: 'A HORROR STORY', accent: ch.color || '#a26eff', clock: '3:00', w: 720, h: 1280, fps: 30, beats }, lines, file);
  fs.rmSync(dir, { recursive: true, force: true });
  series.oneshots.push({ date: today, title: ep.title, genre });
  fs.writeFileSync(sf, JSON.stringify(series, null, 1));
  const waiting = series.episodes[series.episodes.length - 1];
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${ep.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(ep), ch, CUR_FMT)}\n\nETİKETLER:\n${(ep.tags || []).join(', ')}\n\nTÜR: Tek bölümlük hikâye (${label}, ${genre}).${waiting && !waiting.picked ? ` ${series.title} bölüm ${waiting.n} hâlâ oy bekliyor: A) ${waiting.choice.a} / B) ${waiting.choice.b}` : ''}\n\nSÜRE: ${t.toFixed(1)} sn\n\nYÜKLERKEN: Kodla yapılmış low-poly 3D animasyon, gerçekçi değil; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(ep.title);
  await sendVideo(file, `${name}.mp4`, ch, ep, t);
  return { title: ep.title, duration: t, used: { photo: 0, svg: 0, card: 0 }, h3d: true };
}


// ---- TRUE STORIES: gerçek olay, 3D gündüz sahneleri, sonunda "bu olayın adı ne?" ----
async function trueStoryOne(ch, n) {
  const sf = path.join(ROOT, 'ci', `truestories_${ch.id}.json`);
  const done = fs.existsSync(sf) ? JSON.parse(fs.readFileSync(sf, 'utf8')) : { stories: [] };
  const plan = await claude.trueStory(ch, { recentAnswers: done.stories.slice(-40).map((x) => x.answer) });
  plan.title = String(plan.title).replace(/\s*#shorts\s*$/i, '').trim() + ' #Shorts';
  console.log(`[${ch.id}] TRUE STORY: ${plan.answer} (${plan.year}) — ${plan.title}`);
  const dir = path.join(OUT, `tmp_${ch.id}_ts_${n}`); fs.mkdirSync(dir, { recursive: true });
  const voice = ch.storyVoice || ch.horrorVoice || 'am_michael';
  const beats = [], lines = []; let t = 0;
  for (const b of plan.beats) {
    const audio = path.join(dir, `b${beats.length}.wav`), raw = path.join(dir, `b${beats.length}_raw.wav`);
    await gemini.tts(b.line, raw, { lang: 'en', edgeVoice: ch.edgeVoice, localVoice: voice, speed: TS_SPEED[b.tone] || 1.04 });
    voiceFx(raw, audio, b.tone || 'calm');
    const dur = Math.max(3.0, (await probe(audio)) + 0.5) + (b.kind === 'question' ? 2.6 : 0) + (b.kind === 'reveal' ? 1.2 : 0);
    beats.push({ ...b, audio, dur }); lines.push({ start: t, end: t + dur, text: b.line }); t += dur;
  }
  const name = `${today}_${ch.id}_${n}`, file = path.join(OUT, `${name}.mp4`);
  const spec = { mode: 'story', series: 'TRUE STORIES', accent: ch.storyAccent || '#ffb02e', w: 720, h: 1280, fps: 30, ss: 1.5, beats };
  await h3dRender(dir, spec, lines, file);
  fs.rmSync(dir, { recursive: true, force: true });
  done.stories.push({ date: today, answer: plan.answer, year: plan.year, title: plan.title });
  fs.writeFileSync(sf, JSON.stringify(done, null, 1));
  fs.writeFileSync(path.join(OUT, `${name}.txt`),
    `KANAL: ${ch.name} ${ch.handle || ''}\n\nBAŞLIK:\n${plan.title}\n\nAÇIKLAMA:\n${fixHashtags(await humanize(plan), ch, CUR_FMT)}\n\nETİKETLER:\n${(plan.tags || []).join(', ')}\n\nCEVAP (videonun sonunda gösteriliyor): ${plan.answer} (${plan.year}${plan.place ? ', ' + plan.place : ''})\n\nBİLGİLER:\n- ${(plan.facts || []).join('\n- ')}\n\nSÜRE: ${t.toFixed(1)} sn\n\nYÜKLERKEN: Kodla yapılmış low-poly 3D animasyon; 'Değiştirilmiş veya yapay içerik' sorusuna HAYIR diyebilirsin.\n`);
  (hist[ch.id] ||= []).push(plan.title);
  await sendVideo(file, `${name}.mp4`, ch, plan, t);
  return { title: plan.title, duration: t, used: { photo: 0, svg: 0, card: 0 }, h3d: true };
}

// GOAT: kullanılan istatistik grupları ci/goat_<kanal>.json'da tutulur (tekrar etmesin)
async function goatOne(ch, n) {
  const gf = path.join(ROOT, 'ci', `goat_${ch.id}.json`);
  const g = fs.existsSync(gf) ? JSON.parse(fs.readFileSync(gf, 'utf8')) : { sets: [] };
  const plan = await claude.goatBattle(ch, { recentTitles: (hist[ch.id] || []).filter((x) => /messi|ronaldo|goat/i.test(x)).slice(-20), recentSets: g.sets.slice(-8) });
  const r = await football3dOne(ch, n, { ...plan, voice: ch.goatVoice || 'am_puck' });
  g.sets.push(plan.statSet); fs.writeFileSync(gf, JSON.stringify(g, null, 1));
  return r;
}

// Hangi format? Kanalda formats: ["story","arcade"] varsa gün aşırı dönüşüm
function pickFormat(ch, n) {
  const f = ch.formats || ['story'];
  if (forceFormat === 'horror1' && f.includes('horror3d')) return 'horror1';
  if (forceFormat && f.includes(forceFormat)) return forceFormat;
  const day = Math.floor(Date.now() / 864e5);
  return f[(day + n - 1) % f.length];
}

const done = [], failed = [];
for (const ch of channels) {
  for (let n = 1; n <= Math.min(5, Number(process.env.COUNT) || ch.perDay || 1); n++) {
    try { const fmt = pickFormat(ch, n); CUR_FMT = fmt === 'story' ? 'story' : fmt; const r = fmt === 'arcade' ? await arcadeOne(ch, n) : fmt === 'rpg' ? await rpgOne(ch, n) : fmt === 'horror3d' ? await horrorOne(ch, n) : fmt === 'horror1' ? await horrorOne(ch, n, { oneShot: true }) : fmt === 'truestory' ? await trueStoryOne(ch, n) : fmt === 'goat' ? await goatOne(ch, n) : (fmt === 'story' && ch.storyStyle === '3d') ? await football3dOne(ch, n) : (fmt === 'story' && ch.storyStyle === 'pixel') ? await pixelStoryOne(ch, n) : await produceOne(ch, n); done.push(`${ch.name}: ${r.title} (${Math.round(r.duration)} sn${r.arcade ? ', piksel quiz' : r.rpg ? ', RPG bölümü' : r.h3d ? ', 3D gerilim bölümü' : r.f3d ? ', 3D futbol hikâyesi' : r.pixel ? ', piksel hikâye' : `, foto ${r.used.photo}/${r.used.photo + r.used.svg + r.used.card}`})`); }
    catch (e) { console.error(`[${ch.id}] HATA:`, e); failed.push(`${ch.name}: ${String(e.message || e).slice(0, 160)}`); }
  }
}
fs.writeFileSync(HIST, JSON.stringify(hist, null, 1));

if (done.length) await ntfy(`${done.length} video hazır`, `${done.join('\n')}\n\nGörsel kaynakları: NIM=${flux.status.nim || '-'} | Pollinations=${flux.status.pollinations || '-'}`, 4, ['movie_camera']);
if (failed.length) await ntfy('Üretim hatası', failed.join('\n'), 5, ['warning']);
console.log({ done, failed });
if (!done.length) process.exit(1);
