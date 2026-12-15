// YouTube bağlantısı ve yükleme. Her kanal kendi Google girişiyle bağlanır.
import fs from 'node:fs';
import { google } from 'googleapis';
import { state, emit, channels, channel } from '../store.js';

const MOCK = process.env.MOCK === '1';
const SCOPES = [
  'https://www.googleapis.com/auth/youtube.upload',
  'https://www.googleapis.com/auth/youtube.readonly',
  'https://www.googleapis.com/auth/youtube' // playlist ekleme için (İman)
];

function oauth() {
  return new google.auth.OAuth2(
    process.env.YT_CLIENT_ID,
    process.env.YT_CLIENT_SECRET,
    `${(process.env.PUBLIC_URL || '').replace(/\/$/, '')}/oauth/callback`
  );
}

export function authUrl(channelId) {
  // FundingPips kaynakları için Milyoner hesabına Drive okuma izni (paylaşılan dosyaları giriş yapmış olarak indirmek)
  // '__drive': sadece Drive okuma (kişisel hesap; marka hesapları Drive kullanamaz)
  if (channelId === '__drive') return oauth().generateAuthUrl({ access_type: 'offline', prompt: 'consent select_account', scope: ['https://www.googleapis.com/auth/drive.readonly'], state: '__drive' });
  return oauth().generateAuthUrl({ access_type: 'offline', prompt: 'consent select_account', scope: SCOPES, state: channelId });
}

export async function finishAuth(channelId, code) {
  const o = oauth();
  const { tokens } = await o.getToken(code);
  if (channelId === '__drive') { state.driveAuth = { tokens, connectedAt: Date.now() }; emit(); return { ytTitle: 'Google Drive (FundingPips kaynakları)' }; }
  o.setCredentials(tokens);
  const yt = google.youtube({ version: 'v3', auth: o });
  const me = await yt.channels.list({ part: ['snippet'], mine: true });
  const c = me.data.items?.[0];
  // Doğru kanala yaz: seçilen YouTube kanalı hangi JARVIS kanalına aitse oraya kaydet.
  const owner = channels.find((x) => x.studioId && x.studioId === c?.id);
  const wanted = channel(channelId);
  if (!owner && wanted?.studioId) {
    throw new Error(`Yanlış kanal seçildi ("${c?.snippet?.title || '?'}"). "${wanted.name}" kanalını seçmelisin.`);
  }
  if (owner) channelId = owner.id;
  state.youtube[channelId] = {
    tokens,
    ytChannelId: c?.id,
    ytTitle: c?.snippet?.title,
    ytThumb: c?.snippet?.thumbnails?.default?.url,
    connectedAt: Date.now()
  };
  emit();
  return state.youtube[channelId];
}

export async function driveDownload(channelId, fileId, file) {
  const entry = state.driveAuth;
  if (!entry) throw new Error('Drive izni yok (Drive bağlanmalı)');
  const o = oauth(); o.setCredentials(entry.tokens);
  o.on('tokens', (t) => { entry.tokens = { ...entry.tokens, ...t }; emit(); });
  const drive = google.drive({ version: 'v3', auth: o });
  const meta = await drive.files.get({ fileId, fields: 'size,name', supportsAllDrives: true });
  if (Number(meta.data.size || 0) > 150e6) throw new Error('Dosya çok büyük');
  const r = await drive.files.get({ fileId, alt: 'media', supportsAllDrives: true, acknowledgeAbuse: true }, { responseType: 'stream' });
  await new Promise((res, rej) => { const w = fs.createWriteStream(file); r.data.on('error', rej).pipe(w).on('finish', res).on('error', rej); });
}

// Kanalın TÜM yüklemeleri: başlık, tarih, süre, izlenme, beğeni, yorum, gizlilik (analiz için)
export async function allUploads(channelId, max = 600) {
  const yt = clientFor(channelId);
  const ch = await yt.channels.list({ part: ['contentDetails', 'statistics'], mine: true });
  const pl = ch.data.items?.[0]?.contentDetails?.relatedPlaylists?.uploads;
  const ids = []; let page;
  do {
    const r = await yt.playlistItems.list({ part: ['contentDetails'], playlistId: pl, maxResults: 50, pageToken: page });
    for (const it of r.data.items || []) ids.push(it.contentDetails.videoId);
    page = r.data.nextPageToken;
  } while (page && ids.length < max);
  const out = [];
  for (let i = 0; i < ids.length; i += 50) {
    const r = await yt.videos.list({ part: ['snippet', 'statistics', 'contentDetails', 'status'], id: ids.slice(i, i + 50) });
    for (const v of r.data.items || []) out.push({ id: v.id, t: v.snippet.title, at: v.snippet.publishedAt, dur: v.contentDetails.duration,
      views: +v.statistics.viewCount || 0, likes: +v.statistics.likeCount || 0, comments: +v.statistics.commentCount || 0,
      priv: v.status.privacyStatus, kids: v.status.madeForKids, sched: v.status.publishAt || null, tags: (v.snippet.tags || []).length, desc: (v.snippet.description || '').length, lang: v.snippet.defaultAudioLanguage || null });
  }
  return { channel: ch.data.items?.[0]?.statistics, videos: out };
}

function clientFor(channelId) {
  const entry = state.youtube[channelId];
  if (!entry) throw new Error('Bu kanal YouTube hesabına bağlı değil. Panelden "YouTube bağla"ya bas.');
  const o = oauth();
  o.setCredentials(entry.tokens);
  o.on('tokens', (t) => { entry.tokens = { ...entry.tokens, ...t }; emit(); });
  return google.youtube({ version: 'v3', auth: o });
}

export async function upload(channelId, { file, thumb, title, description, tags, privacy, publishAt, language, onProgress, paid }) {
  if (MOCK) {
    for (let p = 0; p <= 100; p += 25) { onProgress?.(p); await new Promise((r) => setTimeout(r, 400)); }
    return { id: 'demo' + Math.random().toString(36).slice(2, 8) };
  }
  const yt = clientFor(channelId);
  const size = fs.statSync(file).size;
  const status = {
    privacyStatus: publishAt ? 'private' : (privacy || 'public'),
    selfDeclaredMadeForKids: false,
    containsSyntheticMedia: true // YouTube'un yapay zekâ içerik beyanı
  };
  if (publishAt) status.publishAt = new Date(publishAt).toISOString();
  const res = await yt.videos.insert(
    {
      part: paid ? ['snippet', 'status', 'paidProductPlacementDetails'] : ['snippet', 'status'],
      requestBody: {
        ...(paid ? { paidProductPlacementDetails: { hasPaidProductPlacement: true } } : {}),
        snippet: {
          title: title.slice(0, 100),
          description: description.slice(0, 4900),
          tags: (tags || []).slice(0, 30),
          categoryId: '22',
          defaultLanguage: language || 'tr',
          defaultAudioLanguage: language || 'tr'
        },
        status
      },
      media: { body: fs.createReadStream(file) }
    },
    { onUploadProgress: (e) => onProgress?.(Math.round((e.bytesRead / size) * 100)) }
  );
  const id = res.data.id;
  if (thumb && fs.existsSync(thumb)) {
    // Kapak yükleme doğrulanmış kanal ister; olmazsa sessizce geç
    try { await yt.thumbnails.set({ videoId: id, media: { body: fs.createReadStream(thumb) } }); } catch {}
  }
  return { id };
}

// Videoyu adı verilen playliste ekle; playlist yoksa oluştur. Hata verirse yükleme bozulmaz.
export async function addToPlaylist(channelId, videoId, name) {
  if (MOCK || !name) return null;
  const yt = clientFor(channelId);
  state.ytPlaylists ||= {}; const cache = (state.ytPlaylists[channelId] ||= {});
  let pid = cache[name];
  if (!pid) {
    let page;
    do {
      const r = await yt.playlists.list({ part: ['snippet'], mine: true, maxResults: 50, pageToken: page });
      const hit = r.data.items?.find((p) => p.snippet?.title?.trim().toLowerCase() === name.trim().toLowerCase());
      if (hit) pid = hit.id; page = r.data.nextPageToken;
    } while (!pid && page);
    if (!pid) {
      const r = await yt.playlists.insert({ part: ['snippet', 'status'], requestBody: { snippet: { title: name.slice(0, 150) }, status: { privacyStatus: 'public' } } });
      pid = r.data.id;
    }
    cache[name] = pid; emit();
  }
  await yt.playlistItems.insert({ part: ['snippet'], requestBody: { snippet: { playlistId: pid, resourceId: { kind: 'youtube#video', videoId } } } });
  return pid;
}

// Açılışta: yanlış JARVIS kanalına kaydedilmiş bağlantıları doğru kanala taşı.
(function fixBindings() {
  let changed = false;
  for (const [id, e] of Object.entries(state.youtube || {})) {
    const ch = channel(id);
    if (!ch?.studioId || !e?.ytChannelId || e.ytChannelId === ch.studioId) continue;
    const owner = channels.find((x) => x.studioId === e.ytChannelId);
    if (owner && !state.youtube[owner.id]) state.youtube[owner.id] = e;
    delete state.youtube[id];
    changed = true;
  }
  if (changed) emit();
})();
