// Üretim hatları: her kanal "claude", "gemini" veya "upload" hattından birini kullanır.
import fs from 'node:fs';
import path from 'node:path';
import { state, channel, updateJob, log, recentTitles, newId, emit, MEDIA, INBOX, pruneMedia, freeBytes } from './store.js';
import * as claude from './lib/claude.js';
import * as gemini from './lib/gemini.js';
import { render, run, duration as probeDuration } from './lib/ffmpeg.js';
import * as youtube from './lib/youtube.js';
import { notify } from './lib/notify.js';
import * as routine from './lib/routine.js';
import { makeClips, probeInfo, resolveVod } from './clipper.js';

const MOCK = process.env.MOCK === '1';
const VIDEO_EXT = /\.(mp4|mov|mkv|webm|m4v)$/i;

// ---- kuyruk: aynı anda en fazla N iş (API limitlerine takılmamak için) ----
const MAX = Number(process.env.MAX_PARALLEL || 3);
let active = 0;
const queue = [];
export function enqueue(job) {
  queue.push(job);
  pump();
}
function pump() {
  while (active < MAX && queue.length) {
    const job = queue.shift();
    active++;
    runJob(job).finally(() => { active--; pump(); });
  }
}

export function createJob(channelId, { hint, url, count, mode, range } = {}) {
  const ch = channel(channelId);
  if (!ch) throw new Error('Kanal yok: ' + channelId);
  // Bir kanal hem kendi üretimini hem de klip işini alabilir (ör. Vice City Daily: haberler + GTA 6 yayın klipleri)
  const pipe = url && ch.clips ? 'clip' : ch.pipeline;
  const job = {
    id: newId(), channelId, pipeline: pipe, format: url && ch.clips ? 'short' : ch.format, hint: hint || null,
    status: 'queued', step: 'Sırada', createdAt: Date.now(), updatedAt: Date.now(), log: [],
    url: url || null, count: count || null, mode: mode || null, range: range || null
  };
  if (pipe === 'routine') {
    job.targetDate = targetDate();
    job.status = 'generating';
    job.step = 'Claude görevi başlatılıyor…';
  }
  // Klip işleri aynı anda tek tek çalışsın (küçük sunucu belleği): biri sürüyorsa sıraya al
  const clipBusy = pipe === 'clip' && state.jobs.some((j) => j.pipeline === 'clip' && j.status === 'generating');
  if (clipBusy) { job.status = 'waiting'; job.step = 'Sırada: önceki klip işi bitince başlar'; }
  state.jobs.push(job);
  if (state.jobs.length > 600) state.jobs.splice(0, state.jobs.length - 600);
  emit();
  if (pipe === 'routine') queueProduce(job, ch);
  else if (!clipBusy) enqueue(job);
  return job;
}

// Yarının tarihi (İstanbul saatiyle). Kanallar videoları ertesi güne hazırlar.
function targetDate() {
  const d = new Date(Date.now() + 864e5);
  return d.toLocaleDateString('en-CA', { timeZone: process.env.TZ || 'Europe/Istanbul' });
}

// Bilgisayar günlerce kapalı kalırsa hedef tarih geçmişte kalıyordu ("targetDate geçmişte kaldı") → yarına kaydır
export function freshTarget(job) {
  const today = new Date().toLocaleDateString('en-CA', { timeZone: process.env.TZ || 'Europe/Istanbul' });
  if (job.targetDate && job.targetDate <= today) { job.targetDate = targetDate(); job.updatedAt = Date.now(); }
  return job.targetDate;
}

async function runJob(job) {
  const ch = channel(job.channelId);
  try {
    updateJob(job, { status: 'generating', error: null });
    if (ch.pipeline === 'upload') await uploadOnly(job, ch);
    else if (job.pipeline === 'clip') await clipJob(job, ch);
    else await produce(job, ch);
  } catch (e) {
    console.error(`[${ch?.id}]`, e);
    updateJob(job, { status: 'failed', error: String(e.message || e).slice(0, 500) });
    notify(`❌ ${ch?.name}: üretim başarısız`, String(e.message || e).slice(0, 200), { jobId: job.id, tags: ['x'] });
  }
}

// ---- Claude / Gemini hattı: plan → görsel/klip → ses → montaj ----
async function produce(job, ch) {
  const vertical = job.format === 'short';
  const dir = path.join(MEDIA, job.id);
  fs.mkdirSync(dir, { recursive: true });
  const useVeo = ch.pipeline === 'gemini';
  const visuals = useVeo ? 'veo' : (ch.visuals || (process.env.GEMINI_API_KEY || MOCK ? 'imagen' : 'svg'));

  log(job, 'Senaryo yazılıyor…');
  const plan = await claude.planVideo(ch, {
    format: job.format,
    recentTitles: recentTitles(ch.id),
    hint: job.hint,
    visualMode: useVeo ? 'veo' : 'image',
    sceneCount: useVeo && vertical ? 3 : undefined
  });
  job.meta = { title: plan.title, description: plan.description, tags: plan.tags };
  job.scenes = plan.scenes.length;
  log(job, `Plan hazır: "${plan.title}" (${plan.scenes.length} sahne)`);

  const maxClips = ch.maxClips ?? (vertical ? 4 : 6);
  let done = 0;
  const scenes = await mapLimit(plan.scenes, 3, async (s, i) => {
    const out = { ...s };
    const base = path.join(dir, `s${String(i).padStart(3, '0')}`);
    const vprompt = `${s.visual_prompt}. ${ch.visualStyle || ''}`.trim();
    if (useVeo && i < maxClips) {
      out.clip = base + '.mp4';
      await gemini.clip(vprompt, out.clip, { vertical });
    } else if (visuals === 'svg' && !MOCK) {
      const svg = await claude.svgFrame(ch, s, { width: vertical ? 1080 : 1920, height: vertical ? 1920 : 1080, index: i });
      out.image = base + '.png';
      const sharp = (await import('sharp')).default;
      await sharp(Buffer.from(svg)).png().toFile(out.image);
    } else {
      out.image = base + '.png';
      await gemini.image(vprompt, out.image, { vertical });
    }
    if (s.narration?.trim()) {
      out.audio = base + '.wav';
      await gemini.tts(s.narration, out.audio, { style: ch.voiceStyle, lang: ch.language, edgeVoice: ch.edgeVoice });
    }
    done++;
    log(job, `Sahneler üretiliyor ${done}/${plan.scenes.length}`);
    return out;
  });

  log(job, 'Video birleştiriliyor…');
  const file = path.join(MEDIA, `${job.id}.mp4`);
  const r = await render(scenes, { vertical, dir, out: file, thumbText: vertical ? null : plan.thumbnail_text, language: ch.language });
  fs.rmSync(dir, { recursive: true, force: true });
  readyForReview(job, ch, { duration: r.duration });
}

// ---- Sadece paylaş hattı: hazır videoyu bul → Claude başlık yazsın → onay ----
async function uploadOnly(job, ch) {
  const inbox = path.join(INBOX, ch.id);
  fs.mkdirSync(inbox, { recursive: true });
  const files = fs.readdirSync(inbox).filter((f) => VIDEO_EXT.test(f))
    .map((f) => ({ f, t: fs.statSync(path.join(inbox, f)).mtimeMs })).sort((a, b) => a.t - b.t);
  if (files.length) {
    const src = path.join(inbox, files[0].f);
    return attachSource(job, src, files[0].f, { move: true });
  }
  if (ch.source === 'pc') {
    state.pcTasks.push({ id: newId(), jobId: job.id, channelId: ch.id, type: 'fetch', createdAt: Date.now() });
    updateJob(job, { status: 'waiting_pc', step: 'Bilgisayardan video bekleniyor' });
    return;
  }
  throw new Error('Paylaşılacak video yok. Panelden video yükle ya da bilgisayar ajanını aç.');
}

// Video dosyası geldiğinde (telefondan, kutudan veya PC ajanından)
export async function attachSource(job, src, originalName, { move = false, notes } = {}) {
  const ch = channel(job.channelId);
  updateJob(job, { status: 'generating' });
  const file = path.join(MEDIA, `${job.id}.mp4`);
  log(job, 'Video hazırlanıyor…');
  if (/\.mp4$/i.test(src)) {
    if (move) fs.renameSync(src, file); else fs.copyFileSync(src, file);
  } else {
    await run(['-i', src, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', file]);
    if (move) fs.rmSync(src, { force: true });
  }
  await run(['-ss', '1', '-i', file, '-frames:v', '1', '-q:v', '3', file.replace(/\.mp4$/, '.jpg')]).catch(() => {});
  const duration = await probeDuration(file);
  log(job, 'Claude başlık ve açıklama yazıyor…');
  ch._recent = recentTitles(ch.id);
  const format = duration <= 180 && job.format === 'short' ? 'short' : job.format;
  job.meta = await claude.writeMetadata(ch, { fileName: originalName, format, notes });
  readyForReview(job, ch, { duration });
}

function readyForReview(job, ch, { duration }) {
  updateJob(job, {
    status: 'review', step: 'Onayını bekliyor', duration,
    video: `/media/${job.id}.mp4`, thumb: `/media/${job.id}.jpg`
  });
  notify(`🎬 JARVIS · ${ch.name}: video hazır`, `"${job.meta.title}" — paylaşılsın mı? Dokun ve karar ver.`, { jobId: job.id, priority: 4, tags: ['movie_camera'] });
}

// ---- Onay → YouTube ----
export async function publish(job, { title, description, tags, publishAt } = {}) {
  const ch = channel(job.channelId);
  if (job.status !== 'review') throw new Error('Bu video onay aşamasında değil');
  if (title) job.meta.title = title;
  if (description) job.meta.description = description;
  if (tags) job.meta.tags = tags;
  if (publishAt && new Date(publishAt).getTime() < Date.now() + 15 * 60_000) publishAt = null; // geçmiş saat → hemen
  if (ch.pipeline === 'clip' && !ch.studioId && !state.youtube[ch.id]) throw new Error('Klip kanalı henüz bağlanmadı. Kanalı açınca bana söyle, bağlayayım.');
  const ytBound = state.youtube[ch.id];
  if (ytBound && ch.studioId && ytBound.ytChannelId !== ch.studioId) delete state.youtube[ch.id]; // yanlış kanala bağlıysa asla oraya yükleme
  if (['routine', 'clip'].includes(ch.pipeline) && !state.youtube[ch.id]) return queueUpload(job, ch, publishAt);
  updateJob(job, { status: 'uploading', step: 'YouTube\'a yükleniyor 0%', approvedAt: Date.now() });
  try {
    const file = path.join(MEDIA, `${job.id}.mp4`);
    const { id } = await youtube.upload(ch.id, {
      file, thumb: file.replace(/\.mp4$/, '.jpg'), ...job.meta,
      privacy: ch.privacy, publishAt, language: ch.language,
      onProgress: (p) => { job.step = `YouTube'a yükleniyor ${p}%`; emit(); }
    });
    updateJob(job, {
      status: 'published', step: publishAt ? 'Zamanlandı' : 'Yayında', ytId: id,
      url: job.format === 'short' ? `https://youtube.com/shorts/${id}` : `https://youtu.be/${id}`,
      publishAt: publishAt || null, publishedAt: Date.now()
    });
    notify(`✅ ${ch.name}: yayında`, job.meta.title, { jobId: job.id, tags: ['white_check_mark'] });
    if (process.env.KEEP_PUBLISHED !== '1') setTimeout(() => cleanupMedia(job), 60_000);
  } catch (e) {
    updateJob(job, { status: 'review', step: 'Yükleme başarısız, tekrar dene', error: String(e.message || e).slice(0, 500) });
    throw e;
  }
}

export function reject(job) {
  updateJob(job, { status: 'rejected', step: 'Reddedildi' });
  cleanupMedia(job);
}

export function cleanupMedia(job) {
  const w = (job.videoUrl || '').match(/\/media\/(w_[\w.-]+)/)?.[1]; if (w) fs.rmSync(path.join(MEDIA, w), { force: true });
  for (const ext of ['.mp4', '.jpg']) fs.rmSync(path.join(MEDIA, job.id + ext), { force: true });
  fs.rmSync(path.join(MEDIA, job.id), { recursive: true, force: true });
}

async function mapLimit(items, limit, fn) {
  const out = new Array(items.length);
  let i = 0;
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (i < items.length) { const k = i++; out[k] = await fn(items[k], k); }
  }));
  return out;
}

// =====================================================================
// Claude görevi hattı
//  - Bulut kanalları: KOMUTA "Tetikleyici" görevini API ile başlatır, o üretir ve
//    videoları + teslim dosyasını komuta reposunun "teslim" dalına koyar.
//  - Bilgisayar gereken işler (YouTube'a yükleme, Gemini ile üretim): "KOMUTA İşçi"
//    görevi bilgisayarda saatte bir sırayı alır (/api/worker/*), yapar ve sonucu bildirir.
// =====================================================================
const findJob = (id) => state.jobs.find((j) => j.id === id);
export const DELIVERY = { repo: process.env.DELIVERY_REPO || 'baura-shorts-videos', branch: process.env.DELIVERY_BRANCH || 'teslim' };
let produceBuf = [], produceTimer = null;

// İman Işığı: videolar GitHub havuzunda hazır (iman/pool + iman/takvim.csv) — bilgisayar gerekmez
function csvParse(t) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f); rows.push(row); row = []; f = ''; } else if (c !== '\r') f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  return rows;
}
async function imanPool(job, ch) {
  const res = await fetch(routine.rawUrl(DELIVERY.repo, 'iman/takvim.csv', 'main') + `?t=${Date.now()}`);
  if (!res.ok) throw new Error('İman takvimi okunamadı (' + res.status + ')');
  const rows = csvParse(await res.text()).slice(1).filter((r) => r[9] === 'bekliyor');
  state.imanUsed ||= [];
  const used = new Set(state.imanUsed);
  let pick = rows.filter((r) => r[1] === job.targetDate && !used.has(r[0]));
  if (!pick.length) pick = rows.filter((r) => !used.has(r[0]) && r[1] >= job.targetDate).slice(0, ch.perDay || 5);
  if (!pick.length) throw new Error('İman havuzu bitti — yeni videolar eklenmeli');
  const day = job.targetDate, times = ['18:00', '18:30', '19:00', '20:00', '21:00'];
  const videos = pick.map((r, i) => {
    const t = r[1] === day ? r[2] : times[i % 5];
    const at = new Date(`${day}T${t.padStart(5, '0')}:00+03:00`);
    return {
      path: `iman/pool/${String(r[0]).padStart(4, '0')}_${r[8]}`, url: routine.rawUrl(DELIVERY.repo, `iman/pool/${String(r[0]).padStart(4, '0')}_${r[8]}`, 'main'),
      title: r[4], description: r[5], tags: (r[6] || '').split(',').map((x) => x.trim()).filter(Boolean),
      publishAt: at.getTime() > Date.now() + 30 * 60e3 ? at.toISOString().replace('.000Z', 'Z') : null,
      format: 'short', extra: { playlist: r[3], sira: r[0] }
    };
  });
  state.imanUsed.push(...pick.map((r) => r[0]));
  return { videos };
}

// Viral öğrenme: kanalın en çok / en az izlenen son videoları üreticiye örnek olarak gider
function winners(chId) {
  const st = state.stats?.[chId]; if (!st) return null;
  const all = [...(st.shorts || []), ...(st.videos || [])].filter((v) => v.views != null).slice(0, 50);
  if (all.length < 6) return null;
  const s = [...all].sort((a, b) => b.views - a.views);
  return { best: s.slice(0, 5).map((v) => `${v.views} izlenme: ${v.title}`), worst: s.slice(-3).map((v) => `${v.views} izlenme: ${v.title}`),
    note: 'En iyilerin konu/başlık/hook kalıbını yeni varyasyonlarla tekrarla; en kötülerin kalıbından kaçın. Birebir kopyalama.' };
}

function queueProduce(job, ch) {
  freshTarget(job);
  if (ch.source === 'pool') {
    updateJob(job, { step: 'Havuzdan alınıyor…' });
    imanPool(job, ch).then((m) => deliver(job, m)).catch((e) => updateJob(job, { status: 'failed', error: e.message }));
    return;
  }
  if (ch.runner === 'pc') {
    updateJob(job, { pcQueued: true, step: 'Bilgisayar sırasında (saatte bir kontrol edilir)' });
    return;
  }
  produceBuf.push({ jobId: job.id, channel: ch.id, channelName: ch.name, repo: ch.repo, targetDate: job.targetDate, hint: job.hint || null, ...(ch.instructions ? { instructions: ch.instructions } : {}), ...(winners(ch.id) ? { performance: winners(ch.id) } : {}) });
  clearTimeout(produceTimer);
  produceTimer = setTimeout(flushProduce, 2500);
}

async function flushProduce() {
  const jobs = produceBuf; produceBuf = [];
  if (!jobs.length) return;
  try {
    const r = await routine.fire({
      action: 'produce',
      deliver: { repo: `${process.env.GITHUB_OWNER || ''}/${DELIVERY.repo}`, branch: DELIVERY.branch, manifest: 'teslim/<jobId>.json', videos: 'teslim/<targetDate>/<channel>/' },
      jobs
    });
    for (const j of jobs) {
      const job = findJob(j.jobId);
      if (job) updateJob(job, { step: 'Claude üretiyor… (15-60 dk sürebilir)', session: r.claude_code_session_url || null, firedAt: Date.now() });
    }
    if (MOCK) for (const j of jobs) setTimeout(() => mockDeliver(findJob(j.jobId)), 4000 + Math.random() * 6000);
  } catch (e) {
    for (const j of jobs) { const job = findJob(j.jobId); if (job) updateJob(job, { status: 'failed', error: e.message }); }
  }
}

function queueUpload(job, ch, publishAt) {
  updateJob(job, {
    status: 'uploading', step: 'Yükleme sırasında (bilgisayar açıkken saatte bir yüklenir)',
    approvedAt: Date.now(), publishAt: publishAt || null, error: null, uploadQueued: true, uploadTakenAt: null
  });
  if (MOCK) setTimeout(() => applyUploadResult({ results: [{ jobId: job.id, status: publishAt ? 'scheduled' : 'published', url: 'https://youtube.com' }] }), 5000);
}

// ---- İşçi (bilgisayardaki Claude görevi) için sıra ----
const LOCK_MS = 2 * 3600e3, TAKE_MS = 3 * 3600e3;
state.workerLock ||= null;

export function workerQueue({ take = true, only = null } = {}) {
  const now = Date.now();
  if (take) {
    if (state.workerLock && now - state.workerLock < LOCK_MS) return { busy: true, note: 'Başka bir işçi turu sürüyor' };
  }
  const produce = only === 'upload' ? [] : state.jobs.filter((j) => j.pcQueued && j.status === 'generating' && (!j.pcTakenAt || now - j.pcTakenAt > TAKE_MS))
    .map((j) => { const ch = channel(j.channelId); return { jobId: j.id, channel: ch.id, channelName: ch.name, targetDate: freshTarget(j), hint: j.hint || null, ...(ch.instructions ? { instructions: ch.instructions } : {}), ...(winners(ch.id) ? { performance: winners(ch.id) } : {}) }; });
  const pending = only === 'produce' ? [] : state.jobs.filter((j) => j.uploadQueued && j.status === 'uploading' && !j.localMedia && (!j.uploadTakenAt || now - j.uploadTakenAt > TAKE_MS));
  const uploads = [];
  const perRunCount = {};
  for (const j of [...pending]) {
    const ch = channel(j.channelId);
    if (ch.perRun) {
      perRunCount[ch.id] = (perRunCount[ch.id] || 0) + 1;
      if (perRunCount[ch.id] > ch.perRun) { pending.splice(pending.indexOf(j), 1); continue; }
    }
    let u = uploads.find((x) => x.channel === ch.id);
    if (!u) uploads.push(u = { channel: ch.id, channelName: ch.name, studioChannelId: ch.studioId || null, items: [] });
    u.items.push({
      jobId: j.id, title: j.meta.title, description: j.meta.description, tags: j.meta.tags || [],
      publishAt: j.publishAt, format: j.format, videoUrl: j.pipeline === 'clip' ? `${(process.env.PUBLIC_URL || '').replace(/\/$/, '')}/media/${j.id}.mp4?wt=${encodeURIComponent(process.env.AGENT_TOKEN || '')}` : (j.videoUrl || routine.rawUrl(DELIVERY.repo, j.repoPath, DELIVERY.branch)),
      extra: j.extra || null
    });
  }
  // Content Rewards: yayına çıkmış (planlanan saati geçmiş) ve henüz gönderilmemiş klip linkleri
  const crSubmit = only === 'produce' ? [] : state.jobs.filter((j) => {
    const ch = channel(j.channelId);
    if (!ch?.campaigns || j.status !== 'published' || !j.url || j.crSubmittedAt || (j.crTries || 0) >= 3) return false;
    // Kampanya kuralı: yayından sonraki 30 dk içinde gönderilmeli
    const live = j.publishAt ? Math.max(new Date(j.publishAt).getTime(), j.publishedAt || 0) : (j.publishedAt || 0);
    return live + 2 * 60e3 < now && now - live < 28 * 60e3;
  }).map((j) => {
    const ch = channel(j.channelId), p = findJob(j.parentId);
    const who = String(p?.uploader || '').toLowerCase();
    const camp = ch.campaigns[who] || null;
    return camp ? { jobId: j.id, url: j.url, campaignUrl: camp, title: j.meta?.title } : null;
  }).filter(Boolean);
  const reschedule = only === 'produce' ? [] : state.jobs.filter((j) => j.needsResched && j.status === 'published' && j.url)
    .map((j) => ({ jobId: j.id, channel: j.channelId, studioChannelId: channel(j.channelId)?.studioId || null, url: j.url, title: j.meta?.title, publishAt: j.publishAt }));
  if (take && (produce.length || uploads.length || crSubmit.length || reschedule.length)) {
    state.workerLock = now;
    for (const p of produce) { const j = findJob(p.jobId); j.pcTakenAt = now; j.step = 'Bilgisayarda üretiliyor…'; }
    for (const j of pending) { j.uploadTakenAt = now; j.step = "Claude YouTube'a yüklüyor…"; }
    for (const c of crSubmit) { const j = findJob(c.jobId); j.crTries = (j.crTries || 0) + 1; }
    emit();
  }
  return { busy: false, produce, uploads, crSubmit, reschedule, report: '/api/worker/report' };
}

export async function workerReport(body) {
  if (body.kind === 'done') { state.workerLock = null; emit(); return; }
  if (body.kind === 'upload') return applyUploadResult(body);
  if (body.kind === 'reschedule') {
    for (const r of body.results || []) { const j = findJob(r.jobId); if (j && r.ok) updateJob(j, { needsResched: false, step: 'Planlandı' }); else if (j) log(j, 'Saat değiştirilemedi: ' + (r.error || '')); }
    return;
  }
  if (body.kind === 'crsubmit') {
    for (const r of body.results || []) { const j = findJob(r.jobId); if (j && r.ok) updateJob(j, { crSubmittedAt: Date.now(), step: 'Kampanyaya gönderildi' }); else if (j) log(j, 'Kampanyaya gönderilemedi: ' + (r.error || '')); }
    return;
  }
  if (body.kind === 'produce') {
    const job = findJob(body.jobId);
    if (!job) throw new Error('İş yok');
    return deliver(job, body.manifest || body);
  }
  throw new Error('Bilinmeyen rapor');
}

// Bir kanalın sıradaki/planlı Shorts'larını sık aralıklarla yeniden planla
export function rescheduleChannel(channelId, { every = 30, start = null } = {}) {
  const now = Date.now();
  const list = state.jobs.filter((j) => j.channelId === channelId && j.parentId && j.format !== 'long' &&
    (j.status === 'uploading' || (j.status === 'published' && j.publishAt && new Date(j.publishAt).getTime() > now)))
    .sort((a, b) => new Date(a.publishAt || 0) - new Date(b.publishAt || 0));
  let t = start ? new Date(start).getTime() : Math.ceil((now + 20 * 60e3) / (15 * 60e3)) * 15 * 60e3;
  for (const j of list) {
    const at = new Date(t).toISOString().replace('.000Z', 'Z');
    const onYT = j.status === 'published' || (j.status === 'uploading' && j.uploadTakenAt);
    updateJob(j, { publishAt: at, needsResched: onYT ? true : j.needsResched || false });
    t += every * 60e3;
  }
  return list.length;
}

// Teslim dosyası gelince videoları indir ve onaya sun
// Hazır videoları (GitHub'da) doğrudan JARVIS'e ekle: üretim görevi tetiklenmez
export async function importManifest(channelId, targetDate, manifest) {
  const ch = channel(channelId);
  if (!ch) throw new Error('Kanal yok: ' + channelId);
  const job = { id: newId(), channelId, pipeline: ch.pipeline, format: ch.format, hint: null, status: 'generating', step: 'İçe aktarılıyor…',
    createdAt: Date.now(), updatedAt: Date.now(), log: [], targetDate: targetDate || null };
  state.jobs.push(job); emit();
  await deliver(job, manifest);
  return job.id;
}

async function deliver(parent, manifest) {
  const ch = channel(parent.channelId);
  if (manifest.status === 'failed' || !manifest.videos?.length) {
    updateJob(parent, { status: 'failed', error: manifest.error || 'Claude video teslim etmedi', pcQueued: false });
    notify(`❌ ${ch.name}: üretim başarısız`, manifest.error || '', { jobId: parent.id });
    return;
  }
  updateJob(parent, { status: 'delivered', step: `${manifest.videos.length} video teslim edildi`, pcQueued: false });
  for (const v of manifest.videos) {
    const job = {
      id: newId(), parentId: parent.id, channelId: ch.id, pipeline: 'routine', format: v.format || ch.format,
      status: 'generating', step: 'Video indiriliyor…', createdAt: Date.now(), updatedAt: Date.now(), log: [],
      repoPath: v.path, videoUrl: v.url || null, publishAt: v.publishAt || null, extra: v.extra || (v.studio_track ? { studio_track: v.studio_track } : null),
      meta: enrichMeta(ch.id, { title: v.title || '', description: v.description || '', tags: v.tags || [] })
    };
    state.jobs.push(job);
    emit();
    try {
      pruneMedia();
      const file = path.join(MEDIA, `${job.id}.mp4`);
      if (MOCK) await run(['-f', 'lavfi', '-i', `testsrc2=s=${job.format === 'short' ? '540x960' : '960x540'}:d=4`, '-f', 'lavfi', '-i', 'sine=d=4', '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', file]);
      else if (job.videoUrl) await routine.downloadUrl(job.videoUrl, file);
      else await routine.download(DELIVERY.repo, v.path, file, DELIVERY.branch);
      await run(['-ss', '1', '-i', file, '-frames:v', '1', '-q:v', '3', file.replace(/\.mp4$/, '.jpg')]).catch(() => {});
      const duration = await probeDuration(file).catch(() => null);
      updateJob(job, { status: 'review', step: 'Onayını bekliyor', duration, video: `/media/${job.id}.mp4`, thumb: `/media/${job.id}.jpg` });
    } catch (e) {
      updateJob(job, { status: 'review', step: 'Önizleme indirilemedi', error: e.message });
    }
  }
  if (autoShareOn()) { autoShare(); notify(`🎬 JARVIS · ${ch.name}: ${manifest.videos.length} video hazır`, 'Otomatik paylaşıma alındı, saatinde yüklenecek.', { jobId: parent.id, tags: ['movie_camera'] }); }
  else notify(`🎬 JARVIS · ${ch.name}: ${manifest.videos.length} video hazır`, 'Paylaşılsın mı? Dokun ve karar ver.', { jobId: parent.id, priority: 4, tags: ['movie_camera'] });
}

function applyUploadResult(result) {
  const byCh = {};
  for (const r of result.results || []) {
    const j = findJob(r.jobId);
    if (!j || j.status !== 'uploading') continue;
    if (r.status === 'failed') updateJob(j, { status: 'review', step: 'Yükleme başarısız', error: r.error || 'Claude yükleyemedi', uploadQueued: false });
    else {
      updateJob(j, { status: 'published', step: r.status === 'scheduled' ? 'Planlandı' : 'Yayında', url: r.url || null, publishedAt: Date.now(), uploadQueued: false });
      cleanupMedia(j);
      byCh[j.channelId] = (byCh[j.channelId] || 0) + 1;
    }
  }
  for (const [id, n] of Object.entries(byCh)) notify(`✅ ${channel(id).name}: ${n} video planlandı`, result.note || '', { tags: ['white_check_mark'] });
}

// GitHub'daki teslim dosyalarını düzenli kontrol et (bulut üretimi)
async function poll() {
  if (MOCK) return;
  const now = Date.now();
  for (const j of state.jobs) {
    const base = j.pipeline === 'routine' && !j.parentId && j.firedAt && !j.pcQueued;
    // başarısız bildirilen iş sonradan (tekrar denemede) teslim edilirse yakala
    const retry = base && j.status === 'failed' && now - j.firedAt < 12 * 3600e3;
    if (!(base && (j.status === 'generating' || retry))) continue;
    try {
      if (retry) {
        const m = await routine.readJson(DELIVERY.repo, `teslim/${j.id}.json`, DELIVERY.branch);
        if (m && m.status !== 'failed' && m.videos?.length) await deliver(j, m);
        continue;
      }
      if (now - j.firedAt > 4 * 3600e3) { updateJob(j, { status: 'failed', error: 'Claude 4 saatte teslim etmedi' }); continue; }
      let m = await routine.readJson(DELIVERY.repo, `teslim/${j.id}.json`, DELIVERY.branch);
      const ch = channel(j.channelId);
      if (!m && ch?.repo) { // eski protokol: kanalın kendi reposu
        m = await routine.readJson(ch.repo, `komuta/${j.id}.json`);
        if (m?.videos) for (const v of m.videos) v.url ||= routine.rawUrl(ch.repo, v.path);
      }
      if (m) await deliver(j, m);
    } catch (e) { console.warn('poll', j.channelId, e.message); }
  }
}
// Otomatik paylaş: onaya düşen kanal videolarını beklemeden önerilen saate planla
export const autoShareOn = () => state.settings?.autoShare !== false;
const LONG_LIMIT = 20 * 60; // 20 dk üstü (ör. 40 dk'lık İman videosu) her zaman elle onay ister
export function autoShare() {
  if (!autoShareOn()) return;
  for (const j of state.jobs) {
    const okPipe = j.pipeline === 'routine' || (j.pipeline === 'clip' && (j.format === 'long' || j.autoClip)); // Eray uzun kesitleri de otomatik
    if (j.status !== 'review' || !okPipe || !j.parentId || j.autoTried) continue;
    if (j.step === 'Video indiriliyor…') continue;
    if (j.duration && j.duration > LONG_LIMIT) continue;
    j.autoTried = true;
    publish(j, { publishAt: j.publishAt || undefined })
      .then(() => log(j, 'Otomatik paylaşıma alındı'))
      .catch((e) => console.warn('autoShare', j.id, e.message));
  }
}
setInterval(autoShare, 30_000);
setInterval(poll, 45_000);
setTimeout(poll, 5000);

// ---- demo modu için sahte teslimler ----
function mockDeliver(job) {
  if (!job) return;
  const ch = channel(job.channelId);
  const n = ch.perDay || 2;
  deliver(job, {
    status: 'ready',
    videos: Array.from({ length: n }, (_, i) => ({
      path: `teslim/${job.targetDate}/${ch.id}/demo_${i + 1}.mp4`,
      title: `[DEMO] ${ch.name} video ${i + 1}`,
      description: 'Demo açıklama #shorts',
      publishAt: `${job.targetDate}T${String(12 + i * 3).padStart(2, '0')}:00:00+03:00`,
      format: ch.format
    }))
  });
}

// ---- Klip hattı: linkten en güçlü anları kes (altyazısız, dikey) ----
// Shorts için yayın saatleri (İstanbul): bir sonraki uygun dilimlerden başlayarak
function shortSlots(n, ch) {
  const H = ch?.slotHours || [12, 15, 18, 21, 23], out = [];
  const used = new Set(state.jobs.filter((j) => j.pipeline === 'clip' && j.publishAt && (!ch || j.channelId === ch.id)).map((j) => new Date(j.publishAt).getTime()));
  const now = Date.now() + 40 * 60e3;
  for (let d = 0; out.length < n && d < 10; d++) {
    const day = new Date(Date.now() + 3 * 3600e3 + d * 86400e3).toISOString().slice(0, 10);
    for (const h of H) { const t = new Date(`${day}T${String(h).padStart(2, '0')}:00:00+03:00`); if (t.getTime() > now && !used.has(t.getTime()) && out.length < n) out.push(t.toISOString().replace('.000Z', 'Z')); }
  }
  return out;
}
// Eray kanalı açıklamaları: güzel metin + bölümler + hashtag
const cap = (x) => x ? x[0].toLocaleUpperCase('tr-TR') + x.slice(1) : x;
const hhmmss = (t) => { t = Math.round(t); const h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = String(t % 60).padStart(2, '0'); return h ? `${h}:${String(m).padStart(2, '0')}:${s}` : `${m}:${s}`; };
function clipTags(title) {
  const t = (title || '').toLowerCase(), extra = [];
  if (/gta ?(vi|6)/.test(t)) extra.push('#gta6', '#gtavi'); else if (/gta/.test(t)) extra.push('#gta', '#gtarp');
  if (/\bcs|counter/.test(t)) extra.push('#cs2', '#counterstrike');
  if (/valorant/.test(t)) extra.push('#valorant');
  if (/minecraft/.test(t)) extra.push('#minecraft');
  return extra;
}
function longDesc(r, parts, partNo) {
  const who = cap(r.uploader || 'Eray');
  const clean = longTitle(r).replace(/^[^|]*\| /, '').replace(/ - En İyi Anlar$/, '');
  let acc = 0;
  const ch = (parts || []).map((p, k) => { const line = `${hhmmss(acc)} ${k === 0 ? 'Başlangıç' : `${k + 1}. an`} (yayında ${hhmmss(p[0])})`; acc += p[1] - p[0]; return line; });
  return [
    `${who}'ın yayınından en komik, en efsane ve en çok konuşulan anlar bir arada! 😂🔥`,
    `${clean}${partNo ? ` – Bölüm ${partNo}` : ''}`,
    '',
    ch.length ? '⏱️ Bölümler' : '', ...ch, ch.length ? '' : null,
    '🔴 Canlı yayınlar: https://kick.com/eray',
    '🔔 Abone ol, bildirimleri aç, yeni kesitleri kaçırma!',
    '',
    'Bu bir hayran kanalıdır; yayın içerikleri Eray Can Özkenar\'a aittir.',
    '',
    ['#eray', '#eraykesit', '#erayklip', '#kick', '#kesit', '#komikanlar', '#yayınkesitleri', ...clipTags(r.title)].join(' ')
  ].filter((x) => x !== null).join('\n');
}
function shortDesc(r) {
  return [`${cap(r.uploader || 'Eray')}'ın yayınından efsane bir an 😂 Uzun versiyonu kanalda!`, '🔴 https://kick.com/eray', '',
    ['#eray', '#eraykesit', '#kick', '#shorts', '#komik', '#keşfet', ...clipTags(r.title)].join(' ')].join('\n');
}
// Kanal bazlı açıklama güzelleştirme (üretici kısa yazsa da hep dolu ve hashtag'li olsun)
const BAURA_TAGS = '#hamambocegi #hamamböceği #yapayzeka #ai #komedi #mizah #skeç #komik #keşfet #keşfetteyiz #türkiye #shorts';
function enrichMeta(chId, m) {
  if (chId === 'baura' && !/Abone ol/.test(m.description || '')) {
    const joke = (m.description || '').replace(/#\S+/g, '').trim();
    m.description = [joke || 'Hamam böceğinin bugünkü hali 😂', '',
      '🪳 Her gün yeni hamam böceği skeçleri! Gülmek için abone ol, bildirimleri aç.',
      '💬 En sevdiğin replik hangisi? Yorumlara yaz, arkadaşını etiketle!', '', BAURA_TAGS].join('\n');
    if (!m.tags?.length) m.tags = ['hamam böceği', 'yapay zeka', 'komedi', 'mizah', 'skeç', 'komik videolar', 'ai video', 'shorts'];
  }
  return m;
}
function longTitle(r) {
  const clean = (r.title || '').replace(/![\w-]+/g, ' ').replace(/YAYIN İZLE|Yayın İzle|yayın izle/g, ' ').replace(/\b(mp4|hd|1080p|720p|kick)\b/gi, ' ').replace(/(^|\s)[.\-–,:;]+(?=\s|$)/g, ' ').replace(/[|_]+/g, ' ').replace(/\s+/g, ' ').trim();
  const who = (r.uploader || 'Yayın').toUpperCase();
  return `${who} | ${clean || 'Yayın'} - En İyi Anlar`.slice(0, 100);
}
async function clipJob(job, ch) {
  if (!job.url) throw new Error('Link yok');
  if (/twitch\.tv\/[A-Za-z0-9_]+\/?(\?.*)?$/.test(job.url) && !/\/videos\//.test(job.url)) {
    log(job, 'Kanalın son yayını bulunuyor…');
    updateJob(job, { url: await resolveVod(job.url) });
  }
  pruneMedia();
  // Çalışma klasörü kalıcı diskte değil, geniş geçici diskte (ham görüntü ve parçalar orada)
  const dir = path.join(process.env.CLIP_TMP || '/tmp', `clip_${job.id}`);
  const long = job.mode === 'long' || job.mode === 'both';
  // Uzun yayın: 3 saatlik bölümlere ayır; bölümler sırayla, bir önceki yüklenince başlar (küçük disk)
  const PART = 3 * 3600;
  if (job.mode === 'both' && !job.range && !job.partOf) {
    log(job, 'Yayın süresi kontrol ediliyor…');
    const { duration } = await probeInfo(job.url);
    if (duration > PART * 1.2) {
      const n = Math.ceil(duration / PART);
      job.range = [0, PART]; job.partNo = 1; job.partTotal = n;
      for (let k = 1; k < n; k++) {
        state.jobs.push({ id: newId(), channelId: ch.id, pipeline: 'clip', status: 'waiting', step: `Bölüm ${k + 1}/${n}: önceki bölüm yüklenince başlar`,
          url: job.url, mode: 'both', range: [k * PART, Math.min((k + 1) * PART, duration)], partOf: job.id, partNo: k + 1, partTotal: n,
          createdAt: Date.now() + k, updatedAt: Date.now(), log: [], meta: {} });
      }
      emit();
    }
  }
  let r;
  const vid = (u) => String(u || '').replace(/[?#].*$/, '');
  const exclude = state.jobs.filter((j) => j.parentId && j.channelId === ch.id && j.clipRange && ['published', 'uploading', 'review'].includes(j.status) && state.jobs.some((p) => p.id === j.parentId && vid(p.url) === vid(job.url))).map((j) => j.clipRange);
  try { r = await makeClips(job.url, { dir, long, exclude, shorts: job.mode === 'both' ? 5 : 0, range: job.range, count: long ? 7 : (job.count || ch.clipCount || 5), clipLen: long ? 90 : (ch.clipSeconds || 45), hook: ch.lang === 'en' ? (i, up, sp) => enHook(ch, up, i, sp) : null, lang: ch.lang === 'en' ? 'en' : null, onStep: (m) => { if (job.status === 'rejected') throw new Error('İptal edildi'); log(job, m); } }); }
  catch (e) { fs.rmSync(dir, { recursive: true, force: true }); throw e; }
  if (!r.clips.length) throw new Error('Uygun an bulunamadı');
  updateJob(job, { status: 'delivered', step: `${r.clips.length} klip çıkarıldı`, meta: { title: r.title }, uploader: r.uploader || '', sourceUrl: r.webpage });
  let n = 0, sn = 0;
  const en = ch.lang === 'en';
  const slots = shortSlots(en ? r.clips.length : 5, ch);
  // Aralıklı yayın (ör. 40 dk'da bir): kanalın en son planlı klibinden sonra sırala
  let nextAt = 0;
  if (ch.spacingMin) {
    const last = Math.max(0, ...state.jobs.filter((j) => j.channelId === ch.id && j.parentId && j.publishAt && ['review', 'uploading', 'published'].includes(j.status)).map((j) => new Date(j.publishAt).getTime()));
    nextAt = Math.max(Date.now() + 20 * 60e3, last + ch.spacingMin * 60e3);
  }
  const spaced = () => { if (!nextAt) return null; const at = new Date(Math.ceil(nextAt / 60e3) * 60e3).toISOString().replace('.000Z', 'Z'); nextAt += ch.spacingMin * 60e3; return at; };
  for (const c of r.clips) {
    n++;
    const isLong = r.long && !c.short;
    const id = newId();
    // Kalıcı disk doluysa geçici büyük diske koy (yeniden başlatmada silinir ama yüklenene kadar yeter)
    const big = fs.statSync(c.file).size + 60e6 > freeBytes();
    const mdir = big ? path.join(process.env.CLIP_TMP || '/tmp', 'media-overflow') : MEDIA;
    fs.mkdirSync(mdir, { recursive: true });
    const file = path.join(mdir, `${id}.mp4`);
    fs.copyFileSync(c.file, file); fs.rmSync(c.file, { force: true });
    await run(['-ss', '1', '-i', file, '-frames:v', '1', '-q:v', '3', file.replace(/\.mp4$/, '.jpg')]).catch(() => {});
    const src = r.uploader ? ` (${r.uploader})` : '';
    state.jobs.push({
      id, parentId: job.id, channelId: ch.id, pipeline: 'clip', format: isLong ? 'long' : 'short', status: 'review', autoClip: !!(r.long && c.short) || en, publishAt: ch.spacingMin && !isLong ? spaced() : en && ch.publishNow ? null : c.short ? slots[sn++] || null : en ? slots[n - 1] || null : null, step: 'Onayını bekliyor',
      createdAt: Date.now(), updatedAt: Date.now(), log: [], duration: c.duration,
      video: `/media/${id}.mp4`, thumb: `/media/${id}.jpg`, sourceUrl: r.webpage, clipRange: [c.start, c.end], parts: c.parts || null,
      meta: isLong ? {
        title: job.partTotal > 1 ? `${longTitle(r).replace(/ - En İyi Anlar$/, '')} - Bölüm ${job.partNo}`.slice(0, 100) : longTitle(r),
        description: longDesc(r, c.parts, job.partTotal > 1 ? job.partNo : null),
        tags: ['eray', 'eray kesit', 'eray kick', 'kick yayın kesitleri', 'komik anlar', 'eray komik anlar', ...clipTags(r.title).map((x) => x.slice(1))]
      } : en ? enMeta(ch, r, n, c.speech) : {
        title: c.short ? `${longTitle(r).replace(/ - En İyi Anlar$/, '').slice(0, 70)} | Kesit ${(job.partNo ? (job.partNo - 1) * 5 : 0) + sn} 😂 #shorts` : `${r.title.slice(0, 80)} #${n} #shorts`,
        description: r.long ? shortDesc(r) : `Kaynak: ${r.webpage}${src}\n\n#shorts #klip`,
        tags: ['klip', 'shorts']
      }
    });
  }
  fs.rmSync(dir, { recursive: true, force: true });
  emit();
  notify(r.long ? `🎞️ Uzun kesit videosu hazır${sn ? ` + ${sn} Shorts` : ''}` : `✂️ ${r.clips.length} klip hazır`, r.title, { jobId: job.id, priority: 4 });
}

// İngilizce klip kanalları (Content Rewards kampanyaları): başlık/açıklama
const EN_HOOKS = ['Lost It 😂', 'Did NOT Expect This 😳', 'Couldn\'t Stop Laughing 😂', 'Most Chaotic Moment 🤯', 'Reaction Was INSANE 😱',
  'Went Too Far 💀', 'Can\'t Believe This Happened 😂', 'This Was Unreal 🔥', 'Chat Went Crazy 😂', 'Wasn\'t Ready For This 💀', 'Instant Regret 😭', 'Clutched It 🔥'];
// Klipte söylenen en vurucu cümleyi bul (başlık ve video üstü yazı için)
const SWEAR = /\b(f+u+c+k+\w*|shit\w*|bitch\w*|n+i+g+\w*|retard\w*|cunt|dick\w*|pussy|whore|slut)\b/gi;
const PUNCH = /\b(no way|what|why|bro|dude|oh my god|omg|holy|wait|insane|crazy|run|help|stop|dead|cops?|police|bruh|look|yo+|let's go|lets go|nah|hell)\b/i;
export function bestQuote(speech) {
  const segs = (speech?.segments || []).map((s) => s.t);
  const parts = [];
  for (const t of segs) for (const p of String(t).split(/(?<=[.!?])\s+/)) parts.push(p.trim());
  let best = null, bestScore = -1;
  for (let p of parts) {
    p = p.replace(/^[-–—,\s]+|[,\s]+$/g, '').replace(SWEAR, (w) => w[0] + '*'.repeat(Math.max(1, w.length - 1)));
    const words = p.split(/\s+/).filter(Boolean);
    if (words.length < 2 || words.length > 9 || p.length > 55) continue;
    if (/^(thank you|you|okay|ok|yeah|um+|uh+)\.?$/i.test(p)) continue;
    let sc = 0;
    if (/!/.test(p)) sc += 3;
    if (/\?/.test(p)) sc += 2;
    if (PUNCH.test(p)) sc += 2;
    if (words.length >= 3 && words.length <= 7) sc += 2;
    if (/[A-Z]{3,}/.test(p)) sc += 1;
    if (sc > bestScore) { bestScore = sc; best = p; }
  }
  if (!best || bestScore < 4) return null;
  best = best.replace(/[.,]+$/, '');
  return best.charAt(0).toUpperCase() + best.slice(1);
}
// Videonun üstündeki yazı: "XQC" + söylediği cümle (yoksa kanca), emoji yok, 2 satır
function enHook(ch, uploader, i, speech) {
  const who = (ch.streamers || {})[String(uploader || '').toLowerCase()] || uploader || '';
  const q = bestQuote(speech);
  const h = q && q.length <= 22 ? `"${q}"` : EN_HOOKS[i % EN_HOOKS.length].replace(/[^\x20-\x7E]/g, '').trim();
  return `${who.toUpperCase()}\n${h.toUpperCase()}`;
}
function enMeta(ch, r, n, speech) {
  const who = (ch.streamers || {})[String(r.uploader || '').toLowerCase()] || r.uploader || 'Streamer';
  const q = bestQuote(speech);
  const emo = ['😂', '😳', '💀', '🤯', '😱', '🔥'][(n - 1) % 6];
  const hook = q ? `"${q}" ${emo}` : EN_HOOKS[(n - 1) % EN_HOOKS.length];
  const tags = (ch.clipTags || ['streamer', 'clips', 'twitch', 'funny']).concat(String(who).toLowerCase().replace(/\s+/g, ''));
  return {
    title: (q ? `${who}: ${hook} | ${(ch.titlePrefix || '').replace(/:\s*$/, '') || 'Stream'} #shorts` : `${ch.titlePrefix || ''}${who} ${hook} #shorts`).replace(/\s+\|\s+Stream #shorts$/, ' #shorts').slice(0, 100),
    description: [q ? `${who}: "${q}" 🎮` : `${who} live stream moment 🎮`, ch.clipNote || '', '', `🔔 Subscribe to ${ch.name} for daily streamer clips!`, '',
      ['#shorts', '#' + String(who).toLowerCase().replace(/\W+/g, ''), ...((ch.streamerTags || {})[String(who).toLowerCase()] || []), ...(ch.clipHashtags || ['#streamer', '#clips', '#twitch', '#funny', '#gaming'])].join(' ')].filter((x, i) => x || i !== 1).join('\n'),
    tags
  };
}

// Eski biçimli uzun kesit başlıklarını düzelt
for (const j of state.jobs) {
  if (j.pipeline === 'clip' && j.format === 'long' && /en komik anlar \|/.test(j.meta?.title || '')) {
    const p = state.jobs.find((x) => x.id === j.parentId);
    if (p) j.meta.title = longTitle({ title: p.meta?.title, uploader: p.uploader });
  }
}

// Bitmiş 1080p uzun video + 5 Short kalıcı diskte ~300 MB tutar
const NEED = (Number(process.env.CLIP_NEED_MB) || 330) * 1e6;
// Bekleyen klip bölümlerini sırayla başlat: önceki bölümün videoları yüklenip silinince
setInterval(() => {
  const clips = state.jobs.filter((j) => j.pipeline === 'clip');
  // sadece işlenen bir klip ya da yüklenmeyi bekleyen UZUN video (diskte büyük yer) varsa bekle
  if (clips.some((j) => j.status === 'generating')) return;
  const longPending = clips.some((j) => j.parentId && j.format === 'long' && ['uploading', 'review'].includes(j.status));
  const next = clips.filter((j) => j.status === 'waiting' && !(longPending && ['long', 'both'].includes(j.mode))).sort((a, b) => a.createdAt - b.createdAt)[0];
  const need = next && ['long', 'both'].includes(next.mode) ? NEED : 0;
  if (next && freeBytes() < need) { pruneMedia(true, need + 20e6); if (freeBytes() < need) { if (!/Disk/.test(next.step)) updateJob(next, { step: 'Disk yetmiyor: Railway diski büyütülünce başlayacak' }); return; } }
  if (next) { updateJob(next, { status: 'generating', step: next.partNo ? `Bölüm ${next.partNo}/${next.partTotal} başlıyor…` : 'Başlıyor…' }); enqueue(next); }
}, 60_000).unref();

// Yeniden başlatmada geçici diskteki dosyası silinen klipler: yüklenemez, iptal
setTimeout(() => {
  for (const j of state.jobs) if (j.pipeline === 'clip' && j.parentId && ['uploading', 'review'].includes(j.status) &&
    !fs.existsSync(path.join(MEDIA, `${j.id}.mp4`)) && !fs.existsSync(path.join(process.env.CLIP_TMP || '/tmp', 'media-overflow', `${j.id}.mp4`)))
    updateJob(j, { status: 'rejected', step: 'Dosya kayboldu (sunucu yeniden başladı)', uploadQueued: false });
}, 5000);
// İngilizce klip kanalında bekleyen işler daha çok kesit çıkarsın
for (const j of state.jobs) if (j.status === 'waiting' && j.channelId === 'streams' && (j.count || 0) < 12) j.count = 12;
// Aynı başlıklı eski Shorts'ları numarala
{
  const seen = {};
  for (const j of state.jobs) {
    if (j.channelId !== 'klip' && j.pipeline === 'clip' && / \| Kesit \d+ 😂 #shorts$/.test(j.meta?.title || '') && channel(j.channelId)?.lang === 'en') j.meta.title = j.meta.title.replace(/ \| Kesit \d+ 😂 #shorts$/, ' 😂 #shorts');
    if (j.channelId === 'klip' && j.pipeline === 'clip' && j.autoClip && / 😂 #shorts$/.test(j.meta?.title || '') && !/Kesit \d+/.test(j.meta.title)) {
      seen[j.parentId] = (seen[j.parentId] || 0) + 1;
      j.meta.title = j.meta.title.replace(/ 😂 #shorts$/, ` | Kesit ${seen[j.parentId]} 😂 #shorts`);
    }
  }
}

// Henüz yüklenmemiş Eray videolarının açıklamalarını yeni kalıba çevir
for (const j of state.jobs) {
  if (j.pipeline !== 'clip' || !j.parentId || !['review', 'uploading'].includes(j.status)) continue;
  const p = state.jobs.find((x) => x.id === j.parentId); if (!p) continue;
  const r = { title: p.meta?.title, uploader: p.uploader };
  if (j.format === 'long' && /^(Eray|eray) yayınından en iyi anlar|Kaynak:/.test(j.meta?.description || '')) { j.meta.description = longDesc(r, j.parts, p.partTotal > 1 ? p.partNo : null); j.meta.tags = ['eray', 'eray kesit', 'eray kick', 'kick yayın kesitleri', 'komik anlar', ...clipTags(r.title).map((x) => x.slice(1))]; }
  if (j.autoClip && /^Kaynak:/.test(j.meta?.description || '')) j.meta.description = shortDesc(r);
}

// Sırada bekleyen Baura videolarının açıklamalarını da güzelleştir
for (const j of state.jobs) if (j.channelId === 'baura' && j.parentId && ['review', 'uploading'].includes(j.status) && j.meta) j.meta = enrichMeta('baura', j.meta);

// Açılışta: bilgisayar sırasında bekleyen İman işlerini havuzdan üret
setTimeout(() => {
  for (const j of state.jobs.filter((x) => x.status === 'generating' && channel(x.channelId)?.source === 'pool' && !x.parentId)) {
    updateJob(j, { pcQueued: false, pcTakenAt: null });
    queueProduce(j, channel(j.channelId));
  }
}, 20e3);

// =====================================================================
// YouTube API ile otomatik yükleme (PC gerekmez)
// Bağlı kanalların sırasındaki videoları sunucu kendisi yükler.
// Günlük kota: YT_DAILY_UPLOADS (varsayılan 6 ≈ 10.000 birim / 1.600).
// Studio'ya özel adım isteyen (ör. Flag müziği) videolar PC sırasında kalır.
// =====================================================================
// Günde 5 video kanalı boğuyordu (izlenme 800 → 100). Günde 2: en iyi saatler.
const IMAN_SLOTS = (process.env.IMAN_SLOTS || '18:00,21:00').split(',');
state.ytApi ||= { day: '', used: 0, stopUntil: 0, last: {} };

function ptDay(t = Date.now()) { // YouTube kotası Pasifik gece yarısında sıfırlanır
  return new Date(t - 8 * 3600e3).toISOString().slice(0, 10);
}
function istanbul(dateStr, hm) { return new Date(`${dateStr}T${hm}:00+03:00`).getTime(); }

function nextSlot(ch, wanted, fixed = false) {
  const now = Date.now(), min = now + 30 * 60e3;
  const busy = state.jobs.filter((j) => j.channelId === ch.id && j.status === 'published' && j.publishAt && new Date(j.publishAt).getTime() > now)
    .map((j) => new Date(j.publishAt).getTime());
  if (fixed && wanted > min) return wanted; // özel gün / mukabele: saati sabit
  if (ch.id === 'iman') { // sadece 18:00-21:00 arası 5 saat
    for (let d = 0; d < 30; d++) {
      const day = new Date(now + 3 * 3600e3 + d * 86400e3).toISOString().slice(0, 10);
      for (const hm of IMAN_SLOTS) { const t = istanbul(day, hm); if (t > min && !busy.includes(t)) return t; }
    }
  }
  if (wanted && wanted > min && !busy.includes(wanted)) return wanted;
  const gap = Math.round(24 * 60 / Math.max(1, ch.perDay || 4)) * 60e3;
  let t = Math.max(min, ...busy.map((b) => b + gap), state.ytApi.last[ch.id] ? state.ytApi.last[ch.id] + gap : 0);
  return Math.ceil(t / 300e3) * 300e3;
}

let ytDraining = false;
export const ytApiInfo = { lastRun: 0, lastReason: '' };
state.ytApiDone ||= [];
const rankUp = (j, q) => {
  if (!j.extra?.fixedAt) return 2;
  const soon = Date.parse(j.publishAt) - Date.now() < 3 * 86400e3;
  if (soon) return 0;
  return (q.distDay === q.day && (q.distN || 0) >= 1) ? 3 : 1;
};
export async function ytApiDrain() {
  ytApiInfo.lastRun = Date.now();
  if (MOCK) return (ytApiInfo.lastReason = 'mock');
  if (ytDraining) return (ytApiInfo.lastReason = 'busy');
  if (!process.env.YT_CLIENT_ID) return (ytApiInfo.lastReason = 'no client id');
  const q = state.ytApi ||= { day: '', used: 0, stopUntil: 0, last: {} };
  q.last ||= {};
  if (q.day !== ptDay()) { q.day = ptDay(); q.used = 0; }
  const limit = Number(process.env.YT_DAILY_UPLOADS || 6);
  if (q.used >= limit) return (ytApiInfo.lastReason = `kota doldu ${q.used}/${limit}`);
  if (Date.now() < q.stopUntil) return (ytApiInfo.lastReason = 'kota hatası, bekleniyor');
  const job = state.jobs
    .filter((j) => j.uploadQueued && j.status === 'uploading' && state.youtube[j.channelId] && !j.extra?.studio_track && (!j.uploadTakenAt || Date.now() - j.uploadTakenAt > 3 * 3600e3) && (!j.ytApiFailAt || Date.now() - j.ytApiFailAt > 3600e3))
    // tarihi sabit (kandil, Cuma, mukabele) videolar önce: yayın saati en yakın olan ilk
    // 3 günden yakın sabit tarihliler en önde; uzak olanlar (Ramazan cüzleri) günde en fazla 1 tane öne geçer
    .sort((a, b) => rankUp(a, q) - rankUp(b, q) || (a.extra?.fixedAt && b.extra?.fixedAt ? Date.parse(a.publishAt) - Date.parse(b.publishAt) : 0) || (a.approvedAt || 0) - (b.approvedAt || 0))[0];
  if (!job) return (ytApiInfo.lastReason = 'uygun iş yok');
  if (rankUp(job, q) === 1 && job.extra?.fixedAt) { if (q.distDay !== q.day) { q.distDay = q.day; q.distN = 0; } q.distN = (q.distN || 0) + 1; }
  const ch = channel(job.channelId);
  if (ch.studioId && state.youtube[ch.id].ytChannelId !== ch.studioId) return (ytApiInfo.lastReason = 'kanal eşleşmedi ' + ch.id);
  ytApiInfo.lastReason = 'yükleniyor ' + ch.id;
  ytDraining = true;
  const file = path.join(MEDIA, `api_${job.id}.mp4`);
  try {
    updateJob(job, { step: "YouTube API ile yükleniyor…", uploadTakenAt: Date.now() });
    const src = (job.pipeline === 'clip' || job.localMedia) ? path.join(MEDIA, `${job.id}.mp4`) : null;
    if (src && fs.existsSync(src)) fs.copyFileSync(src, file);
    else {
      const url = job.videoUrl || routine.rawUrl(DELIVERY.repo, job.repoPath, DELIVERY.branch);
      const r = await fetch(url);
      if (!r.ok) throw new Error(`Video indirilemedi (${r.status})`);
      fs.writeFileSync(file, Buffer.from(await r.arrayBuffer()));
    }
    const wanted = job.publishAt ? new Date(job.publishAt).getTime() : 0;
    const when = nextSlot(ch, wanted, !!job.extra?.fixedAt);
    const meta = { ...job.meta };
    if (ch.id === 'iman' && !job.extra?.fixedAt && meta.description && meta.description.length > 600) {
      // 2000+ karakterlik etiket yığını açıklamalar spam gibi görünüyor; ilk paragraf + 3 etiket
      const first = meta.description.split(/\n\s*\n/)[0].slice(0, 400);
      meta.description = `${first}\n\n#dua #kuran #shorts`;
    }
    const { id } = await youtube.upload(ch.id, { file, ...meta, privacy: ch.privacy, publishAt: new Date(when).toISOString(), language: ch.language });
    q.used++; q.last[ch.id] = when;
    if (job.extra?.playlist) {
      try { await youtube.addToPlaylist(ch.id, id, job.extra.playlist); job.playlistOk = true; }
      catch (e) { job.playlistErr = String(e.message || e).slice(0, 160); console.error(`playlist ${ch.id}: ${job.playlistErr}`); }
    }
    applyUploadResult({ results: [{ jobId: job.id, status: 'scheduled', url: job.format === 'long' ? `https://youtu.be/${id}` : `https://youtube.com/shorts/${id}` }], note: 'API ile otomatik' });
    updateJob(job, { ytId: id, publishAt: new Date(when).toISOString() });
    state.ytApiDone = [...(state.ytApiDone || []), { at: Date.now(), ch: ch.id, jobId: job.id, title: job.meta?.title, ytId: id, publishAt: new Date(when).toISOString() }].slice(-200);
    ytApiInfo.lastReason = 'tamam ' + ch.id;
  } catch (e) {
    const msg = String(e.message || e);
    ytApiInfo.lastReason = 'hata: ' + msg.slice(0, 200);
    if (/quota|rateLimit|uploadLimitExceeded/i.test(msg)) q.stopUntil = Date.now() + 6 * 3600e3;
    updateJob(job, { step: 'Yükleme sırasında (API denemesi başarısız, tekrar denenecek)', uploadTakenAt: null, ytApiFailAt: Date.now(), error: msg.slice(0, 300) });
    console.error(`YouTube API yükleme hatası ${ch.id}: ${msg}`);
  } finally {
    fs.rmSync(file, { force: true });
    ytDraining = false;
    emit();
  }
}
setInterval(() => ytApiDrain().catch((e) => { ytApiInfo.lastReason = 'çöktü: ' + e.message; }), 5 * 60e3);
setTimeout(() => ytApiDrain().catch((e) => { ytApiInfo.lastReason = 'çöktü: ' + e.message; }), 60e3);
