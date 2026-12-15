// Kanal istatistikleri: YouTube'un herkese açık verisinden (yt-dlp, oturum gerekmez)
import { spawn } from 'node:child_process';
import { state, channels, save, emit } from './store.js';

const YTDLP = process.env.YTDLP_BIN || 'yt-dlp';
function flat(url) {
  return new Promise((resolve, reject) => {
    const p = spawn(YTDLP, ['--no-warnings', '--flat-playlist', '-J', '--playlist-items', '1-50', '--extractor-args', 'youtubetab:approximate_date', url]);
    let out = '', err = '';
    const t = setTimeout(() => { p.kill('SIGKILL'); reject(new Error('zaman aşımı')); }, 120_000);
    p.stdout.on('data', (d) => (out += d));
    p.stderr.on('data', (d) => (err = (err + d).slice(-1500)));
    p.on('close', (c) => { clearTimeout(t); c === 0 ? resolve(JSON.parse(out)) : reject(new Error(err.split('\n').filter((l) => /ERROR/.test(l)).pop() || 'okunamadı')); });
    p.on('error', (e) => { clearTimeout(t); reject(e); });
  });
}

async function apiStats(id) {
  const key = process.env.YOUTUBE_API_KEY;
  const r = await fetch(`https://www.googleapis.com/youtube/v3/channels?part=statistics&id=${id}&key=${key}`).then((x) => x.json());
  const s = r.items?.[0]?.statistics;
  return s ? { subs: Number(s.subscriberCount), totalViews: Number(s.viewCount), videoCount: Number(s.videoCount) } : null;
}

export async function refreshChannel(ch) {
  const base = `https://www.youtube.com/channel/${ch.studioId}`;
  const out = { at: Date.now(), subs: null, shorts: [], videos: [], error: null };
  for (const [tab, arr] of [['shorts', out.shorts], ['videos', out.videos]]) {
    try {
      const d = await flat(`${base}/${tab}`);
      if (d.channel_follower_count != null) out.subs = d.channel_follower_count;
      for (const e of d.entries || []) arr.push({ id: e.id, title: e.title, views: e.view_count ?? null, url: e.url || `https://youtu.be/${e.id}` });
    } catch (e) { if (!/does not have a .* tab/i.test(e.message)) out.error = e.message.slice(0, 200); }
  }
  if (process.env.YOUTUBE_API_KEY) { try { Object.assign(out, await apiStats(ch.studioId)); out.error = null; } catch {} }
  const all = [...out.shorts, ...out.videos];
  out.views = all.reduce((a, v) => a + (v.views || 0), 0);
  out.count = all.length;
  out.top = all.filter((v) => v.views != null).sort((a, b) => b.views - a.views)[0] || null;
  state.stats ||= {}; state.statsHistory ||= {};
  state.stats[ch.id] = out;
  const day = new Date(Date.now() + 3 * 3600e3).toISOString().slice(0, 10);
  const h = (state.statsHistory[ch.id] ||= []);
  const row = { d: day, subs: out.subs, views: out.views };
  if (h.at(-1)?.d === day) h[h.length - 1] = row; else h.push(row);
  if (h.length > 120) h.splice(0, h.length - 120);
  return out;
}

let running = false;
export async function refreshAll() {
  if (running) return; running = true;
  try { for (const ch of channels) if (ch.studioId) await refreshChannel(ch).catch(() => {}); save(); emit(); }
  finally { running = false; }
}
// Açılıştan 2 dk sonra ve her 6 saatte bir
setTimeout(() => refreshAll(), 120_000).unref();
setInterval(() => refreshAll(), 6 * 3600e3).unref();
