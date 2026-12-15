import os from 'node:os';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn } from 'node:child_process';
import express from 'express';
import { state, channels, channel, listeners, emit, newId, ROOT, MEDIA, DATA, save, freeBytes } from './store.js';
import { createJob, publish, reject, attachSource, enqueue, workerQueue, workerReport, cleanupMedia, autoShare, autoShareOn, importManifest, rescheduleChannel, freshTarget } from './pipelines.js';
import * as youtube from './lib/youtube.js';
import * as auth from './auth.js';
import * as routine from './lib/routine.js';
import { notify } from './lib/notify.js';
import * as stats from './stats.js';
import { refreshMoney } from './money.js';
import { speak, ttsInfo } from './tts.js';
import { renderUgc, ugcState } from './ugc.js';
import { gameRoutes } from './game.js';

const MOCK = process.env.MOCK === '1';
const AGENT_TOKEN = process.env.AGENT_TOKEN || '';

const app = express();
app.disable('x-powered-by');
app.use(express.json({ limit: '1mb' }));
// Panel başka bir adresten (ör. telefona eklenen kısayol) açılırsa da çalışsın
app.use((req, res, next) => {
  res.set({ 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Authorization, Content-Type, x-filename, x-notes', 'Access-Control-Allow-Methods': 'GET, POST, PATCH, DELETE' });
  if (req.method === 'OPTIONS') return res.status(204).end();
  next();
});

const safeEq = (a, b) => {
  const x = Buffer.from(String(a || '')), y = Buffer.from(String(b || ''));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
};
const tokenOf = auth.tokenOf;
const requireAuth = (req, res, next) =>
  auth.sessionValid(tokenOf(req)) || (MOCK && tokenOf(req) === 'demo') ? next() : res.status(401).json({ error: 'Yetkisiz' });
const agentAuth = (req, res, next) => (AGENT_TOKEN && safeEq(tokenOf(req), AGENT_TOKEN) ? next() : res.status(401).json({ error: 'Yetkisiz' }));
const agentOrUser = (req, res, next) => (AGENT_TOKEN && safeEq(tokenOf(req), AGENT_TOKEN) ? next() : requireAuth(req, res, next));
const wrap = (fn) => (req, res) => Promise.resolve(fn(req, res)).catch((e) => res.status(400).json({ error: e.message }));

// ---------- Panel ----------
auth.routes(app);
gameRoutes(app);
app.get('/oyun', (req, res) => res.sendFile(path.join(ROOT, 'public', 'oyun.html')));
app.get('/masaustu', (req, res) => res.sendFile(path.join(ROOT, 'public', 'masaustu.html')));
app.use(express.static(path.join(ROOT, 'public'), { index: 'index.html' }));

function snapshot() {
  const pcOnline = Date.now() - (state.agent.lastSeen || 0) < 45_000;
  return {
    mock: MOCK,
    serverTime: Date.now(),
    pc: { online: pcOnline, name: state.agent.name, lastSeen: state.agent.lastSeen },
    auto: process.env.AUTO_GENERATE_AT || null,
    ntfy: process.env.NTFY_TOPIC ? { server: (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, ''), topic: process.env.NTFY_TOPIC } : null,
    autoShare: autoShareOn(),
    claudeLinked: routine.configured() || MOCK,
    channels: channels.map((c) => ({
      id: c.id, name: c.name, color: c.color, pipeline: c.pipeline, clips: !!c.clips, format: c.format, source: c.source || null, perDay: c.perDay || null, needsSetup: !!c.needsSetup, linked: !!(c.studioId || state.youtube[c.id]),
      youtube: state.youtube[c.id] ? { title: state.youtube[c.id].ytTitle, thumb: state.youtube[c.id].ytThumb } : (MOCK || c.pipeline === 'routine' ? { title: c.name, via: 'claude' } : null)
    })),
    jobs: state.jobs.filter((j) => j.status !== 'delivered').slice(-150).map(({ log, ...j }) => ({ ...j, log: (log || []).slice(-8) }))
  };
}

app.get('/api/state', requireAuth, (req, res) => res.json(snapshot()));

// Canlı güncellemeler (panel otomatik yenilenir)
app.get('/api/events', requireAuth, (req, res) => {
  res.set({ 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache', Connection: 'keep-alive', 'X-Accel-Buffering': 'no' });
  res.flushHeaders();
  let pending = false;
  const send = () => {
    if (pending) return;
    pending = true;
    setTimeout(() => { pending = false; res.write(`data: ${JSON.stringify(snapshot())}\n\n`); }, 300);
  };
  send();
  listeners.add(send);
  const ping = setInterval(() => res.write(': ping\n\n'), 20_000);
  req.on('close', () => { listeners.delete(send); clearInterval(ping); });
});

// TEK TUŞ: tüm (ya da seçili) kanallarda üretimi başlat
app.post('/api/generate', requireAuth, wrap((req, res) => {
  const ids = (req.body?.channelIds?.length ? req.body.channelIds : channels.map((c) => c.id)).filter((id) => !channel(id)?.needsSetup && channel(id)?.pipeline !== 'clip');
  const hints = req.body?.hints || {};
  const jobs = ids.map((id) => createJob(id, { hint: hints[id] || req.body?.hint }));
  res.json({ jobs: jobs.map((j) => j.id) });
}));

const findJob = (id) => {
  const j = state.jobs.find((x) => x.id === id);
  if (!j) throw new Error('İş bulunamadı');
  return j;
};

app.post('/api/jobs/:id/approve', requireAuth, wrap(async (req, res) => {
  const job = findJob(req.params.id);
  publish(job, req.body || {}).catch((e) => console.error('Yükleme hatası', e.message));
  res.json({ ok: true });
}));
app.post('/api/jobs/:id/reject', agentOrUser, wrap((req, res) => { reject(findJob(req.params.id)); res.json({ ok: true }); }));
app.post('/api/jobs/:id/regenerate', requireAuth, wrap((req, res) => {
  const old = findJob(req.params.id);
  if (old.status === 'review') reject(old);
  const hint = old.parentId
    ? `Sadece 1 video üret: reddedilen "${old.meta?.title || ''}" videosunun yerine, aynı saat (${old.publishAt || 'önerilen'}) için farklı bir konu.`
    : req.body?.hint || old.hint;
  const job = createJob(old.channelId, { hint });
  res.json({ job: job.id });
}));
app.patch('/api/jobs/:id', requireAuth, wrap((req, res) => {
  const job = findJob(req.params.id);
  job.meta ||= {};
  for (const k of ['title', 'description', 'tags']) if (req.body?.[k] != null) job.meta[k] = req.body[k];
  emit();
  res.json({ ok: true });
}));
app.delete('/api/jobs/:id', agentOrUser, wrap((req, res) => {
  const i = state.jobs.findIndex((j) => j.id === req.params.id);
  if (i >= 0 && !['generating', 'uploading'].includes(state.jobs[i].status)) state.jobs.splice(i, 1);
  emit();
  res.json({ ok: true });
}));

app.post('/api/settings', requireAuth, wrap((req, res) => {
  state.settings ||= {};
  if (typeof req.body?.autoShare === 'boolean') {
    state.settings.autoShare = req.body.autoShare;
    if (req.body.autoShare) { for (const j of state.jobs) delete j.autoTried; autoShare(); }
  }
  save(); emit();
  res.json({ ok: true, settings: state.settings });
}));

// Dosyalar: sunucuda duran tüm videolar (klipler dahil), telefondan izle/kaydet
// ---- Merkez: takvim, kontrol, istatistik ----
app.get('/api/center', agentOrUser, (req, res) => {
  const now = Date.now();
  const kids = state.jobs.filter((j) => j.parentId || j.pipeline === 'clip');
  const schedule = kids.filter((j) => j.publishAt && ['review', 'uploading', 'published'].includes(j.status))
    .filter((j) => { const t = Date.parse(j.publishAt); return t > now - 36 * 3600e3 && t < now + 9 * 86400e3; })
    .map((j) => ({ id: j.id, ch: j.channelId, st: j.status, at: j.publishAt, title: j.meta?.title || '', fmt: j.format, url: j.youtubeUrl || j.url || null, thumb: j.thumb || null,
      editable: j.status !== 'published' && !(j.uploadTakenAt && now - j.uploadTakenAt < 3 * 3600e3) }))
    .sort((a, b) => Date.parse(a.at) - Date.parse(b.at));
  const by = (arr) => arr.reduce((o, j) => ((o[j.channelId] = (o[j.channelId] || 0) + 1), o), {});
  const upQ = state.jobs.filter((j) => j.uploadQueued && j.status === 'uploading');
  const prQ = state.jobs.filter((j) => j.pcQueued && j.status === 'generating');
  const lock = state.workerLock && now - state.workerLock < 2 * 3600e3 ? state.workerLock : null;
  res.json({
    schedule,
    control: {
      pcLastSeen: state.agent.lastSeen || 0, workerBusySince: lock,
      uploads: { total: upQ.length, taken: upQ.filter((j) => j.uploadTakenAt && now - j.uploadTakenAt < 3 * 3600e3).length, byCh: by(upQ) },
      produce: { total: prQ.length, byCh: by(prQ) },
      running: state.jobs.filter((j) => j.status === 'generating' && !j.pcQueued).map((j) => ({ id: j.id, ch: j.channelId, step: j.step, at: j.updatedAt })),
      waiting: state.jobs.filter((j) => j.status === 'waiting').map((j) => ({ id: j.id, ch: j.channelId, step: j.step })),
      failed: state.jobs.filter((j) => j.status === 'failed' && now - (j.updatedAt || 0) < 48 * 3600e3).slice(-15).reverse()
        .map((j) => ({ id: j.id, ch: j.channelId, err: (j.error || '').slice(0, 160), at: j.updatedAt, title: j.meta?.title || '' }))
    },
    stats: state.stats || {}, history: state.statsHistory || {}
  });
});
app.get('/api/crwatch', agentOrUser, wrap(async (req, res) => {
  const m = await import('./crwatch.js');
  if (req.query.add) return res.json(await m.crWatchAdd(req.query.add));
  if (req.query.remove) return res.json(m.crWatchRemove(req.query.remove));
  res.json(req.query.run ? await m.crCheck() : m.crStatus());
}));
app.post('/api/jobs/:id/retry', agentOrUser, wrap((req, res) => {
  const j = findJob(req.params.id);
  const ch = channel(j.channelId);
  if (j.status !== 'failed') throw new Error('Bu iş başarısız değil');
  if (j.uploadQueued || j.parentId && j.pipeline !== 'clip' || (j.parentId && j.pipeline === 'clip')) {
    Object.assign(j, { status: 'review', error: null, step: 'Tekrar paylaşılacak', autoTried: false, uploadQueued: false, uploadTakenAt: null });
    autoShare();
  } else if (ch?.runner === 'pc') {
    Object.assign(j, { status: 'generating', pcQueued: true, pcTakenAt: null, error: null, step: 'Bilgisayar sırasında (tekrar)' }); freshTarget(j);
  } else if (ch?.pipeline === 'clip' || ch?.pipeline === 'routine') {
    const nj = createJob(ch.id, { url: j.url, mode: j.mode, range: j.range, count: j.count });
    j.step = 'Tekrar denendi'; return res.json({ ok: true, id: nj.id });
  }
  j.updatedAt = Date.now(); emit(); res.json({ ok: true });
}));
app.post('/api/control/unlock', requireAuth, (req, res) => { state.workerLock = null; emit(); res.json({ ok: true }); });
app.post('/api/stats/refresh', requireAuth, (req, res) => { stats.refreshAll(); res.json({ ok: true }); });
app.post('/api/jobs/:id/when', requireAuth, wrap((req, res) => {
  const j = findJob(req.params.id);
  if (j.status === 'published') throw new Error('Bu video zaten yüklendi; saatini YouTube Studio\'dan değiştir');
  if (j.uploadTakenAt && Date.now() - j.uploadTakenAt < 3 * 3600e3) throw new Error('Bu video şu an yükleniyor, birazdan dene');
  const t = Date.parse(req.body?.at);
  if (!t || t < Date.now() + 10 * 60e3) throw new Error('En az 10 dakika sonrası bir saat seç');
  j.publishAt = new Date(t).toISOString(); j.updatedAt = Date.now(); emit(); res.json({ ok: true });
}));
app.post('/api/notify-test', requireAuth, wrap(async (req, res) => {
  await notify('🤖 JARVIS', 'Bildirimler çalışıyor. Bundan sonra her işi buradan haber vereceğim.', { tags: ['robot'] });
  res.json({ ok: true });
}));
app.get('/api/files', requireAuth, (req, res) => {
  const out = [];
  for (const j of state.jobs) {
    const f = path.join(MEDIA, `${j.id}.mp4`);
    let st; try { st = fs.statSync(f); } catch { continue; }
    const parent = j.parentId ? state.jobs.find((x) => x.id === j.parentId) : null;
    const ch = channel(j.channelId);
    const src = parent?.sourceUrl || j.sourceUrl || parent?.url || '';
    let folder = ch?.name || 'Diğer', platform = '';
    if (j.pipeline === 'clip') {
      platform = /twitch\.tv/.test(src) ? 'Twitch' : /kick\.com/.test(src) ? 'Kick' : /youtu/.test(src) ? 'YouTube' : '';
      folder = parent?.uploader || (j.meta?.description || '').match(/\(([^)]+)\)\n/)?.[1] || (platform ? platform + ' klipleri' : 'Klipler');
    }
    out.push({
      id: j.id, channelId: j.channelId, status: j.status, title: j.meta?.title || '', duration: j.duration || null,
      folder, platform, clip: j.pipeline === 'clip', range: j.clipRange || null, groupAt: parent?.createdAt || j.createdAt,
      group: j.parentId || j.id, groupTitle: parent?.meta?.title || parent?.url || '', source: src || null,
      size: st.size, createdAt: j.createdAt, video: `/media/${j.id}.mp4`, thumb: fs.existsSync(f.replace(/\.mp4$/, '.jpg')) ? `/media/${j.id}.jpg` : null
    });
  }
  res.json({ files: out.sort((a, b) => b.createdAt - a.createdAt) });
});
app.delete('/api/files/:id', requireAuth, wrap((req, res) => {
  const j = findJob(req.params.id);
  if (!j) throw new Error('Dosya yok');
  if (['generating', 'uploading'].includes(j.status)) throw new Error('Bu video şu an işleniyor');
  cleanupMedia(j);
  if (j.status === 'review') { j.status = 'rejected'; j.step = 'Silindi'; j.updatedAt = Date.now(); }
  emit();
  res.json({ ok: true });
}));

// Klip: link ver, en güçlü anları kessin
app.post('/api/clip', agentOrUser, wrap((req, res) => {
  const url = String(req.body?.url || '').trim();
  if (!/^https?:\/\/\S+$/.test(url)) throw new Error('Geçerli bir link yapıştır');
  const ch = channels.find((c) => (c.pipeline === 'clip' || c.clips) && (!req.body?.channelId || c.id === req.body.channelId));
  if (!ch) throw new Error('Klip kanalı tanımlı değil');
  const sec = (t) => String(t).trim().split(':').reduce((a, b) => a * 60 + Number(b), 0);
  let range = null;
  if (req.body?.range) {
    const m = String(req.body.range).match(/^\s*([\d:]+)\s*[-–]\s*([\d:]+)\s*$/);
    if (!m) throw new Error('Aralığı şöyle yaz: 1:20:00-2:45:00');
    range = [sec(m[1]), sec(m[2])];
    if (!(range[1] > range[0])) throw new Error('Aralığın sonu başından büyük olmalı');
  }
  const job = createJob(ch.id, { url, range, mode: ['long', 'both'].includes(req.body?.mode) ? req.body.mode : null, count: Math.min(20, Math.max(1, Number(req.body?.count) || 15)) });
  res.json({ job: job.id });
}));

// Telefondan hazır video yükle ("sadece paylaş" kanalları için)
app.post('/api/channels/:id/upload', requireAuth, wrap(async (req, res) => {
  const ch = channel(req.params.id);
  if (!ch) throw new Error('Kanal yok');
  const name = decodeURIComponent(req.headers['x-filename'] || 'video.mp4').replace(/[^\w.\- ]/g, '_');
  const tmp = path.join(DATA, `up_${newId()}_${name}`);
  await streamTo(req, tmp);
  const job = { id: newId(), channelId: ch.id, pipeline: 'upload', format: ch.format, status: 'generating', step: 'Video alındı', createdAt: Date.now(), updatedAt: Date.now(), log: [] };
  state.jobs.push(job);
  emit();
  attachSource(job, tmp, name, { move: true, notes: req.headers['x-notes'] ? decodeURIComponent(req.headers['x-notes']) : '' })
    .catch((e) => { job.status = 'failed'; job.error = e.message; emit(); });
  res.json({ job: job.id });
}));

// Video ve kapakları sadece şifreyle göster
const mediaAuth = (req, res, next) => (AGENT_TOKEN && safeEq(req.query.wt, AGENT_TOKEN) ? next() : requireAuth(req, res, next));
// İşçi, bilgisayardaki videoyu doğrudan sunucuya yükler (GitHub gerekmez)
app.put('/api/worker/file', agentAuth, (req, res) => {
  const name = 'w_' + String(req.query.name || Date.now()).replace(/[^\w.-]/g, '_').slice(0, 80);
  if (!/\.(mp4|mov|webm)$/i.test(name)) return res.status(400).json({ error: 'sadece video' });
  const part = req.query.part != null ? Number(req.query.part) : null, total = Number(req.query.total || 0);
  const dest = path.join(MEDIA, name) + (part != null ? '.part' : '');
  const out = fs.createWriteStream(dest, { flags: part > 0 ? 'a' : 'w' });
  let bytes = 0;
  req.on('data', (c) => { bytes += c.length; if (bytes > 450e6) { req.destroy(); out.destroy(); fs.rmSync(dest, { force: true }); } });
  req.pipe(out);
  out.on('finish', () => {
    if (part == null && bytes < 1000) { fs.rmSync(dest, { force: true }); return res.status(400).json({ error: 'dosya boş' }); }
    if (part != null && part < total - 1) return res.json({ ok: true, part, total, partBytes: bytes });
    if (part != null) fs.renameSync(dest, path.join(MEDIA, name));
    const base = (process.env.PUBLIC_URL || '').replace(/\/$/, '');
    res.json({ ok: true, bytes, url: `${base}/media/${name}?wt=${encodeURIComponent(process.env.AGENT_TOKEN || '')}` });
  });
  out.on('error', (e) => res.status(500).json({ error: e.code === 'ENOSPC' ? 'Sunucu diski dolu' : e.message }));
});
// Geçici paylaşım linki (ör. TikTok'a tarayıcıdan yüklemek için): 30 dk geçerli, CORS açık
const PUB = new Map();
app.post('/api/pub/:file', requireAuth, (req, res) => {
  const code = crypto.randomBytes(12).toString('hex');
  PUB.set(code, { file: path.basename(req.params.file), exp: Date.now() + 30 * 60e3 });
  res.json({ url: `${(process.env.PUBLIC_URL || '').replace(/\/$/, '')}/pub/${code}` });
});
app.get('/pub/:code', (req, res) => {
  const p = PUB.get(req.params.code);
  res.set('Access-Control-Allow-Origin', '*');
  if (!p || p.exp < Date.now()) return res.status(404).end();
  const f = path.join(MEDIA, p.file);
  if (!fs.existsSync(f)) return res.status(404).end();
  res.sendFile(f);
});
app.get('/media/:file', mediaAuth, (req, res) => {
  let f = path.join(MEDIA, path.basename(req.params.file));
  if (!fs.existsSync(f)) f = path.join(process.env.CLIP_TMP || '/tmp', 'media-overflow', path.basename(req.params.file));
  if (!fs.existsSync(f)) return res.status(404).end();
  res.sendFile(f);
});

// ---------- YouTube bağlantısı ----------
app.get('/api/youtube/connect/:id', requireAuth, (req, res) => {
  if (!channel(req.params.id) && req.params.id !== '__drive') return res.status(404).send('Kanal yok');
  res.redirect(youtube.authUrl(req.params.id));
});
app.get('/oauth/callback', async (req, res) => {
  try {
    const info = await youtube.finishAuth(req.query.state, req.query.code);
    res.send(page(`✅ Bağlandı: <b>${escapeHtml(info.ytTitle || '')}</b><br><br><a href="/">Panele dön</a>`));
  } catch (e) {
    res.status(400).send(page(`❌ Bağlanamadı: ${escapeHtml(e.message)}<br><br><a href="/">Panele dön</a>`));
  }
});

// ---------- KOMUTA İşçi (bilgisayardaki Claude görevi) ----------
app.get('/api/worker/queue', agentAuth, (req, res) => {
  state.agent.lastSeen = Date.now(); state.agent.name = 'Claude İşçi';
  res.json(workerQueue({ take: req.query.peek !== '1', only: ['upload', 'produce'].includes(req.query.only) ? req.query.only : null }));
});
// JARVIS sohbet ve hafıza
app.post('/api/jarvis/chat', requireAuth, express.json(), wrap(async (req, res) => {
  const { chat } = await import('./jarvis.js');
  res.json(await chat(req.body?.messages || []));
}));
app.get('/api/jarvis/daily', requireAuth, wrap(async (req, res) => {
  const m = await import('./jarvis.js');
  res.json({ text: m.dailyText(req.query.day), data: m.dailyData(req.query.day) });
}));
app.post('/api/jarvis/persona', requireAuth, express.json(), wrap(async (req, res) => {
  const { state, emit } = await import('./store.js');
  state.jarvis ||= {}; state.jarvis.persona = req.body?.persona === 'jarvis' ? 'jarvis' : 'rick'; emit();
  res.json({ persona: state.jarvis.persona });
}));
app.get('/api/jarvis/memory', requireAuth, wrap(async (req, res) => {
  const { memoryList } = await import('./jarvis.js');
  res.json(memoryList());
}));
// JARVIS'in telefondan Evet/Hayır cevabı (bildirim butonu). Kimlik: tek kullanımlık rastgele soru kimliği.
app.post('/api/jarvis/answer/:id/:ans', wrap(async (req, res) => {
  const { answer } = await import('./jarvis.js');
  res.json({ ok: true, sonuc: await answer(req.params.id, req.params.ans === 'evet' ? 'evet' : 'hayir') });
}));
// YouTube API yükleyici durumu / elle tetikle
app.get('/api/worker/ytapi', agentAuth, wrap(async (req, res) => {
  const { ytApiDrain, ytApiInfo } = await import('./pipelines.js');
  if (req.query.run === '1') await ytApiDrain();
  res.json({ ...ytApiInfo, quota: state.ytApi || null, connected: Object.keys(state.youtube || {}), done: (state.ytApiDone || []).slice(-30), totalJobs: state.jobs.length });
}));
// Teşhis: yt-dlp'yi sunucuda doğrudan dene
app.get('/api/worker/ytdlp', agentAuth, (req, res) => {
  const args = String(req.query.args || '-g -f worst').split(' ').filter(Boolean);
  const p = spawn(process.env.YTDLP_BIN || 'yt-dlp', [...args, String(req.query.url || '')]);
  let out = '', err = '';
  const t = setTimeout(() => p.kill('SIGKILL'), 90_000);
  p.stdout.on('data', (d) => (out = (out + d).slice(-4000)));
  p.stderr.on('data', (d) => (err = (err + d).slice(-4000)));
  p.on('close', (code) => { clearTimeout(t); res.json({ code, out, err }); });
});
// Teşhis: konuşmayı yazıya dökme testi
app.get('/api/worker/whisper', agentAuth, wrap(async (req, res) => {
  const { transcribe, lastTranscribeErr } = await import('./clipper.js');
  const wav = '/tmp/whisper_test.wav';
  await new Promise((r) => { const p = spawn('ffmpeg', ['-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=3', wav]); p.on('close', r); });
  const t0 = Date.now();
  const out = await transcribe(wav, { t: 3 });
  const m = await import('./clipper.js');
  res.json({ ms: Date.now() - t0, out, err: m.lastTranscribeErr, before: lastTranscribeErr });
}));
// JARVIS sesi
app.get('/api/analyze/:ch', agentOrUser, wrap(async (req, res) => {
  const d = await youtube.allUploads(req.params.ch);
  const apiIds = new Set((state.ytApiDone || []).map((x) => x.jobId));
  const jobs = state.jobs.filter((j) => j.channelId === req.params.ch && j.url).map((j) => ({ id: (j.url.match(/(?:shorts\/|v=)([\w-]{11})/) || [])[1], via: j.pipeline === 'iman-special' ? 'özel' : apiIds.has(j.id) ? 'api' : 'studio', pipe: j.pipeline }));
  res.json({ ...d, jobs });
}));
app.get('/api/tts/info', agentOrUser, (req, res) => res.json({ gemini: !!process.env.GEMINI_API_KEY, model: process.env.GEMINI_TTS_MODEL || null, voiceEnv: process.env.GEMINI_TTS_VOICE || null, lastError: ttsInfo.geminiErr }));
app.post('/api/tts', agentOrUser, express.json(), wrap(async (req, res) => {
  const f = await speak(req.body?.text, { fx: req.body?.fx !== false, voice: req.body?.voice });
  res.type('audio/mpeg').sendFile(f);
}));
// Uzun UGC videosu üretimi
app.post('/api/worker/ugc/:name/render', agentOrUser, (req, res) => {
  const n = req.params.name.replace(/[^\w-]/g, '');
  if (ugcState[n]?.status === 'running') return res.json(ugcState[n]);
  renderUgc(n); res.json({ ok: true, started: n });
});
// Hazır UGC videosunu YouTube kuyruğuna en öne koy (kota açılınca ilk o yüklenir)
app.post('/api/worker/ugc/:name/publish', agentAuth, express.json(), wrap((req, res) => {
  const n = req.params.name.replace(/[^\w-]/g, '');
  const src = path.join(MEDIA, `w_ugc_${n}.mp4`);
  if (!fs.existsSync(src)) throw new Error('video yok');
  const { channelId, title, description, tags, publishAt } = req.body || {};
  const ch = channel(channelId); if (!ch) throw new Error('kanal yok');
  const id = newId();
  fs.copyFileSync(src, path.join(MEDIA, `${id}.mp4`));
  const at = publishAt ? new Date(publishAt) : new Date(Date.now() + 40 * 60e3);
  const job = { id, channelId: ch.id, pipeline: 'ugc', format: 'long', status: 'uploading', step: "YouTube'a yüklenecek", createdAt: Date.now(), updatedAt: Date.now(), log: [],
    localMedia: true, uploadQueued: true, approvedAt: Date.now(), publishAt: at.toISOString(), targetDate: at.toISOString().slice(0, 10), video: `/media/${id}.mp4`,
    meta: { title: String(title).slice(0, 100), description: String(description || '').slice(0, 4900), tags: Array.isArray(tags) ? tags.slice(0, 15) : [] },
    extra: { fixedAt: true, ugc: n } };
  state.jobs.push(job); emit();
  res.json({ ok: true, id, publishAt: job.publishAt });
}));
app.get('/api/worker/ugc/:name', agentOrUser, (req, res) => res.json(ugcState[req.params.name.replace(/[^\w-]/g, '')] || { status: 'yok' }));
// Para radarı (Content Rewards)
app.get('/api/money', agentOrUser, wrap(async (req, res) => {
  if (!state.money || req.query.refresh === '1' || Date.now() - (state.money.at || 0) > 6 * 3600e3) await refreshMoney();
  res.json(state.money || {});
}));
app.get('/api/worker/money-raw', agentAuth, (req, res) => res.type('text/plain').send(state.moneyRawHead || ''));
// Teşhis: son işlerin özeti (işçi/bakım için)
app.get('/api/worker/jobs', agentAuth, (req, res) => {
  const list = req.query.ch ? state.jobs.filter((j) => j.channelId === req.query.ch) : state.jobs;
  res.json(list.slice(-(Number(req.query.n) || 80)).map((j) => ({ id: j.id, ch: j.channelId, st: j.status, step: j.step, err: j.error || null, parent: j.parentId || null, id: j.id, td: j.targetDate || null,
    pc: !!j.pcQueued, up: !!j.uploadQueued, at: j.publishAt || null, t: j.meta?.title?.slice(0, 50) || null, upd: new Date(j.updatedAt || 0).toISOString().slice(5, 16),
    taken: (j.pcTakenAt || j.uploadTakenAt) ? new Date(j.pcTakenAt || j.uploadTakenAt).toISOString().slice(5, 16) : null })));
});
// Teşhis: disk durumu
app.get('/api/worker/disk', agentAuth, (req, res) => {
  const f = (p) => { try { const s = fs.statfsSync(p); return { free: Math.round(s.bavail * s.bsize / 1e6), total: Math.round(s.blocks * s.bsize / 1e6) }; } catch (e) { return e.message; } };
  res.json({ data: f(path.dirname(MEDIA)), tmp: f(os.tmpdir()), root: f('/') });
});
// Bakım: başarısız bilgisayar işini tekrar sıraya al
app.get('/api/worker/disk', agentAuth, (req, res) => res.json({ freeMB: Math.round(freeBytes() / 1e6) }));
app.post('/api/worker/import', agentAuth, express.json({ limit: '2mb' }), wrap(async (req, res) => {
  const { channelId, targetDate, manifest } = req.body || {};
  res.json({ ok: true, id: await importManifest(channelId, targetDate, manifest) });
}));
app.post('/api/worker/reschedule', agentAuth, express.json(), (req, res) => res.json({ ok: true, n: rescheduleChannel(req.body?.channelId, req.body || {}) }));
app.post('/api/worker/requeue', agentAuth, (req, res) => {
  const j = state.jobs.find((x) => x.id === req.body?.jobId);
  if (!j) return res.status(404).json({ error: 'iş yok' });
  if (j.pipeline === 'clip' && !j.parentId) { Object.assign(j, { status: 'waiting', error: null, step: 'Tekrar sırada', createdAt: 1 }); emit(); return res.json({ ok: true }); }
  if (j.parentId) { Object.assign(j, { status: 'review', error: null, autoTried: false, uploadQueued: false, uploadTakenAt: null, step: 'Tekrar paylaşılacak' }); autoShare(); emit(); return res.json({ ok: true }); }
  Object.assign(j, { pcQueued: true, status: 'generating', error: null, step: 'Bilgisayar sırasında', pcTakenAt: null, updatedAt: Date.now() });
  if (req.body.targetDate) j.targetDate = req.body.targetDate;
  emit(); res.json({ ok: true });
});
app.post('/api/worker/report', agentAuth, wrap(async (req, res) => { await workerReport(req.body || {}); res.json({ ok: true }); }));

// ---------- Bilgisayar ajanı ----------
app.post('/agent/poll', agentAuth, (req, res) => {
  state.agent.lastSeen = Date.now();
  state.agent.name = req.body?.name || 'Bilgisayar';
  const tasks = state.pcTasks.filter((t) => !t.takenAt);
  for (const t of tasks) t.takenAt = Date.now();
  // 10 dakikada bitmeyen işleri tekrar sun
  for (const t of state.pcTasks) if (t.takenAt && Date.now() - t.takenAt > 10 * 60_000) t.takenAt = null;
  emit();
  res.json({ tasks });
});
app.post('/agent/upload/:jobId', agentAuth, wrap(async (req, res) => {
  const job = findJob(req.params.jobId);
  const name = decodeURIComponent(req.headers['x-filename'] || 'video.mp4').replace(/[^\w.\- ]/g, '_');
  const tmp = path.join(DATA, `pc_${newId()}_${name}`);
  await streamTo(req, tmp);
  state.pcTasks = state.pcTasks.filter((t) => t.jobId !== job.id);
  attachSource(job, tmp, name, { move: true, notes: req.headers['x-notes'] ? decodeURIComponent(req.headers['x-notes']) : '' })
    .catch((e) => { job.status = 'failed'; job.error = e.message; emit(); });
  res.json({ ok: true });
}));
app.post('/agent/fail/:jobId', agentAuth, wrap((req, res) => {
  const job = findJob(req.params.jobId);
  state.pcTasks = state.pcTasks.filter((t) => t.jobId !== job.id);
  job.status = 'failed';
  job.error = 'Bilgisayar: ' + (req.body?.error || 'bilinmeyen hata');
  emit();
  res.json({ ok: true });
}));

// ---------- Otomatik günlük üretim (isteğe bağlı) ----------
// AUTO_GENERATE_AT=09:00 → her gün o saatte tüm kanallarda üretir; paylaşmadan önce yine sorar.
let lastAutoDay = null;
setInterval(() => {
  const at = process.env.AUTO_GENERATE_AT;
  if (!at) return;
  const now = new Date();
  const hm = now.toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit', timeZone: process.env.TZ || 'Europe/Istanbul' });
  const day = now.toLocaleDateString('tr-TR', { timeZone: process.env.TZ || 'Europe/Istanbul' });
  if (hm === at && lastAutoDay !== day) {
    lastAutoDay = day;
    for (const c of channels) if (!c.needsSetup && c.pipeline !== 'clip') createJob(c.id);
  }
}, 20_000);

// Yeniden başlatmada sırada bekleyen işleri devam ettir
for (const j of state.jobs) if (j.status === 'queued') enqueue(j);

function streamTo(req, file) {
  return new Promise((resolve, reject) => {
    const w = fs.createWriteStream(file);
    req.pipe(w);
    w.on('finish', resolve);
    w.on('error', reject);
    req.on('error', reject);
  });
}
const escapeHtml = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const page = (body) => `<!doctype html><meta name=viewport content="width=device-width"><body style="background:#07070a;color:#fff;font:18px system-ui;padding:40px;text-align:center">${body}</body>`;

const port = Number(process.env.PORT || 8080);
app.listen(port, () => {
  console.log(`\n  ⚡ KOMUTA çalışıyor → http://localhost:${port}${MOCK ? '   (DEMO MODU: ilk açılışta kendi PIN\'ini belirle)' : ''}\n`);
});
