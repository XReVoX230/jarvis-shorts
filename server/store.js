// Basit, dosya tabanlı veri deposu. Ek veritabanı kurmaya gerek yok.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const DATA = path.join(ROOT, 'data');
export const MEDIA = path.join(DATA, 'media');
export const INBOX = path.join(DATA, 'inbox');
for (const d of [DATA, MEDIA, INBOX]) fs.mkdirSync(d, { recursive: true });

const STATE_FILE = path.join(DATA, 'state.json');

function loadChannels() {
  const own = path.join(ROOT, 'config', 'channels.json');
  const example = path.join(ROOT, 'config', 'channels.example.json');
  return JSON.parse(fs.readFileSync(fs.existsSync(own) ? own : example, 'utf8'));
}

const empty = { jobs: [], youtube: {}, agent: { lastSeen: 0, name: null }, pcTasks: [] };
export const state = fs.existsSync(STATE_FILE)
  ? { ...empty, ...JSON.parse(fs.readFileSync(STATE_FILE, 'utf8')) }
  : structuredClone(empty);
export const channels = loadChannels();

// Sunucu yeniden başladığında yarıda kalan işleri hata olarak işaretle
for (const j of state.jobs) {
  // Bilgisayar işçisini bekleyen yükleme yeniden başlatmadan etkilenmez
  if (j.uploadQueued && j.status === 'failed' && /Sunucu yeniden başladı/.test(j.error || '')) { j.status = 'uploading'; j.error = null; j.step = 'Bilgisayarda yüklenmeyi bekliyor'; }
  // İndirilirken yarıda kalan önizleme: videoyu onaya/otomatik paylaşıma bırak
  if (j.parentId && j.status === 'generating' && j.step === 'Video indiriliyor…') { j.status = 'review'; j.step = 'Önizleme yok'; }
  if (['generating', 'uploading'].includes(j.status) && j.pipeline !== 'routine' && !j.uploadQueued) {
    j.status = 'failed';
    j.error = 'Sunucu yeniden başladı, iş yarıda kaldı. "Yeniden üret" ile tekrar dene.';
  }
}

// ---- Disk koruması: disk dolarsa en eski videoları sil, sunucu asla çökmesin ----
export const freeBytes = () => { try { const s = fs.statfsSync(DATA); return s.bavail * s.bsize; } catch { return Infinity; } };
const MIN_FREE = (Number(process.env.MIN_FREE_MB) || 80) * 1e6;
const KEEP_FREE = (Number(process.env.KEEP_FREE_MB) || 160) * 1e6;
export function pruneMedia(force = false, target = KEEP_FREE) {
  if (!force && freeBytes() > MIN_FREE) return 0;
  const byId = new Map(state.jobs.map((j) => [j.id, j]));
  // GitHub'dan gelen videoların diskteki kopyası sadece önizleme: yükleme GitHub linkinden yapılır, silinebilir
  const rank = (j) => (!j ? 0 : ['published', 'rejected', 'failed'].includes(j.status) ? 1 : (j.pipeline === 'routine' && (j.repoPath || j.videoUrl)) ? 2 : j.status === 'review' ? 3 : 9);
  let files = [];
  for (const d of [INBOX]) for (const f of fs.readdirSync(d)) files.push({ p: path.join(d, f), r: 0, t: 0 });
  for (const f of fs.readdirSync(DATA)) if (f.startsWith('up_')) files.push({ p: path.join(DATA, f), r: 0, t: 0 });
  for (const f of fs.readdirSync(MEDIA)) {
    if (f.startsWith('w_')) { try { if (Date.now() - fs.statSync(path.join(MEDIA, f)).mtimeMs < 3 * 86400e3) continue; } catch { continue; } }
    const j = byId.get(f.replace(/\.(mp4|jpg)$/, ''));
    files.push({ p: path.join(MEDIA, f), r: rank(j), t: j?.createdAt || 0, j });
  }
  files = files.filter((f) => f.r < 9).sort((a, b) => a.r - b.r || a.t - b.t);
  let n = 0;
  for (const f of files) {
    if (freeBytes() > target) break;
    try { fs.rmSync(f.p, { recursive: true, force: true }); n++; } catch {}
    if (f.j && f.p.endsWith('.mp4')) { f.j.video = null; f.j.mediaPruned = true; }
  }
  if (n) console.warn(`Disk doluydu: ${n} eski dosya silindi`);
  return n;
}
pruneMedia();
setInterval(() => { pruneMedia(); }, 5 * 60e3).unref();

let saveTimer = null;
function flush() {
  const tmp = STATE_FILE + '.tmp';
  const body = JSON.stringify(state);
  try { fs.writeFileSync(tmp, body); }
  catch (e) {
    if (e.code !== 'ENOSPC') { console.error('kayıt', e.message); return; }
    pruneMedia(true);
    try { fs.writeFileSync(tmp, body); } catch (e2) { console.error('kayıt yapılamadı', e2.message); return; }
  }
  fs.renameSync(tmp, STATE_FILE);
}
export function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(flush, 150);
}
// Kapanırken (ör. yeni sürüm yüklenirken) son durumu mutlaka yaz
for (const sig of ['SIGTERM', 'SIGINT']) process.on(sig, () => { try { clearTimeout(saveTimer); flush(); } finally { process.exit(0); } });

export const listeners = new Set();
export function emit() {
  save();
  for (const fn of listeners) fn();
}

export function newId() {
  return crypto.randomBytes(6).toString('hex');
}

export function channel(id) {
  return channels.find((c) => c.id === id);
}

export function updateJob(job, patch) {
  Object.assign(job, patch, { updatedAt: Date.now() });
  emit();
}

export function log(job, msg) {
  job.log = job.log || [];
  job.log.push({ t: Date.now(), msg });
  if (job.log.length > 60) job.log.shift();
  job.step = msg;
  job.updatedAt = Date.now();
  emit();
}

export function recentTitles(channelId, n = 30) {
  return state.jobs
    .filter((j) => j.channelId === channelId && j.meta?.title && j.status !== 'rejected')
    .slice(-n)
    .map((j) => j.meta.title);
}
