// JARVIS: konuşan, hatırlayan, iş yapan asistan.
// Beyin: NVIDIA'nın ücretsiz modeli (OpenAI uyumlu). Ücretli modele gerek yok.
// Hafıza: data/jarvis-memory.json — sadece kısa, gerekli bilgiler (her soruda hepsi değil, ilgili olanlar gider).
// Rutin: günde iki kez (09:00 ve 20:00) kendini kontrol eder, telefona özet atar.
import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';
import { state, channels, channel, emit, DATA } from './store.js';
import { createJob, publish, reject } from './pipelines.js';
import { notify } from './lib/notify.js';
import { crWatchAdd, crWatchRemove, crStatus } from './crwatch.js';

const NV_URL = () => (process.env.JARVIS_BASE_URL || 'https://integrate.api.nvidia.com/v1').replace(/\/$/, '');
const NV_MODEL = () => process.env.JARVIS_MODEL || 'nvidia/nemotron-3.5-lightning-30b-a3b';
const MEM_FILE = path.join(DATA, 'jarvis-memory.json');
const TZ = 'Europe/Istanbul';

// ---------------- Hafıza ----------------
function loadMem() { try { return JSON.parse(fs.readFileSync(MEM_FILE, 'utf8')); } catch { return { facts: [] }; } }
function saveMem(m) { fs.writeFileSync(MEM_FILE, JSON.stringify(m, null, 1)); }
const SEED = [
  'Patronun 2 İngilizce Shorts kanalı var: Lorebyte (@lorebytesecrets, oyun sırları) ve Goal Lore (@goalloretales, futbol hikâyeleri). Kanal başına günde 1 video. Hoop Lore ve 3 Second Fan YouTube doğrulaması bitince eklenecek (config/channels.later.json).',
  'Maç görüntüsü, yayın klibi, oyuncu fotoğrafı, logo ve gerçek kişiye benzeyen yapay zekâ görseli kullanılmaz (telif).',
  'Para harcanmaz: senaryo NVIDIA NIM, ses Gemini ücretsiz kota ya da edge-tts, görseller SVG.',
  'Patron 16 yaşında. Content Rewards ve para çekme işleri velisiyle birlikte, daha sonra yapılacak.',
  'Şifre, API anahtarı ve ödeme işlerini patron kendisi yapar.'
];
function memory() {
  const m = loadMem();
  if (!m.facts?.length) { m.facts = SEED.map((t) => ({ t, at: Date.now() })); saveMem(m); }
  return m;
}
function relevantFacts(q, n = 12) {
  const words = String(q || '').toLowerCase().split(/[^\p{L}\p{N}]+/u).filter((w) => w.length > 2);
  const facts = memory().facts;
  const score = (f) => words.reduce((s, w) => s + (f.t.toLowerCase().includes(w) ? 1 : 0), 0);
  return facts.map((f, i) => ({ ...f, i, s: score(f) })).sort((a, b) => b.s - a.s || b.at - a.at).slice(0, n);
}

// ---------------- Durum özeti (model yerine kod: bedava) ----------------
function nm(id) { return channel(id)?.name || id; }
export function statusData() {
  const now = Date.now();
  const upQ = state.jobs.filter((j) => j.uploadQueued && j.status === 'uploading');
  const review = state.jobs.filter((j) => j.status === 'review');
  const failed = state.jobs.filter((j) => j.status === 'failed' && now - (j.updatedAt || 0) < 48 * 3600e3);
  const running = state.jobs.filter((j) => j.status === 'generating');
  const soon = state.jobs.filter((j) => j.status === 'published' && j.publishAt && Date.parse(j.publishAt) > now && Date.parse(j.publishAt) < now + 24 * 3600e3);
  const by = (arr) => arr.reduce((o, j) => ((o[nm(j.channelId)] = (o[nm(j.channelId)] || 0) + 1), o), {});
  const stats = state.stats || {};
  const views = Object.values(stats).reduce((s, x) => s + (x?.views || 0), 0);
  const subs = Object.values(stats).reduce((s, x) => s + (x?.subs || 0), 0);
  return {
    saat: new Date().toLocaleString('tr-TR', { timeZone: TZ }),
    toplam_izlenme: views, toplam_abone: subs,
    yukleme_sirasi: { toplam: upQ.length, kanal: by(upQ) },
    api_kotasi: state.ytApi ? { bugun: state.ytApi.used, sinir: Number(process.env.YT_DAILY_UPLOADS || 6) } : null,
    onay_bekleyen: review.map((j) => ({ id: j.id, kanal: nm(j.channelId), baslik: j.meta?.title })),
    uretiliyor: running.length,
    son_24sa_hata: failed.slice(-8).map((j) => ({ id: j.id, kanal: nm(j.channelId), hata: (j.error || '').slice(0, 120) })),
    onumuzdeki_24sa_yayin: soon.length,
    bilgisayar: state.agent?.lastSeen ? `${Math.round((now - state.agent.lastSeen) / 60e3)} dk önce görüldü` : 'hiç görülmedi',
    youtube_bagli: Object.keys(state.youtube || {}).map(nm),
    youtube_bagli_degil: channels.filter((c) => c.pipeline !== 'clip' && !state.youtube?.[c.id]).map((c) => c.name)
  };
}
function moneyData(n = 5) {
  const m = state.money;
  if (!m?.list?.length) return { not: 'Para radarı henüz okunmadı' };
  return m.list.slice(0, n).map((c) => ({ kampanya: c.title, odeme_1k: c.cpm, kalan_butce: c.left ?? c.budgetLeft ?? null, uygun_kanal: c.fit || c.channel || null }));
}

// ---------------- Araçlar ----------------
const TOOLS = [
  { name: 'durum', description: 'Kanalların, yükleme sırasının, hataların ve izlenmelerin güncel durumunu getirir.', parameters: { type: 'object', properties: {} } },
  { name: 'para_radari', description: 'En çok ödeyen içerik kampanyalarını (1000 izlenme başı $) listeler.', parameters: { type: 'object', properties: {} } },
  { name: 'kanallar', description: 'Kanal listesini kimlikleriyle getirir.', parameters: { type: 'object', properties: {} } },
  { name: 'video_uret', description: 'Bir veya birkaç kanalda yeni video üretimini başlatır.', parameters: { type: 'object', properties: { kanal_idleri: { type: 'array', items: { type: 'string' } }, not: { type: 'string' } }, required: ['kanal_idleri'] } },
  { name: 'onayla', description: 'Onay bekleyen bir videoyu paylaşır. Sadece efendi açıkça isterse kullan.', parameters: { type: 'object', properties: { is_id: { type: 'string' } }, required: ['is_id'] } },
  { name: 'reddet', description: 'Onay bekleyen bir videoyu reddeder. Sadece efendi açıkça isterse kullan.', parameters: { type: 'object', properties: { is_id: { type: 'string' } }, required: ['is_id'] } },
  { name: 'marka_takip', description: 'Content Rewards marka sayfasını takibe alır; marka yeni kampanya açınca efendiye bildirim gider.', parameters: { type: 'object', properties: { link: { type: 'string' } }, required: ['link'] } },
  { name: 'marka_birak', description: 'Bir Content Rewards markasını takipten çıkarır.', parameters: { type: 'object', properties: { link: { type: 'string' } }, required: ['link'] } },
  { name: 'takip_listesi', description: 'Takip edilen Content Rewards markalarını listeler.', parameters: { type: 'object', properties: {} } },
  { name: 'gunluk_ozet', description: 'Sistemin bugün (ya da verilen günde, YYYY-AA-GG) kullanıcı olmadan ne yaptığının özeti: üretilen, yüklenen videolar, hatalar, sıra.', parameters: { type: 'object', properties: { gun: { type: 'string' } } } },
  { name: 'kisilik', description: 'JARVIS konuşma tarzını değiştirir: "rick" (alaycı çılgın bilim insanı) ya da "jarvis" (saygılı uşak).', parameters: { type: 'object', properties: { tarz: { type: 'string', enum: ['rick', 'jarvis'] } }, required: ['tarz'] } },
  { name: 'hatirla', description: 'Efendi hakkında ya da işle ilgili kalıcı, kısa bir bilgiyi hafızaya yazar.', parameters: { type: 'object', properties: { bilgi: { type: 'string' } }, required: ['bilgi'] } },
  { name: 'unut', description: 'Hafızadan bir bilgiyi siler (numarasıyla).', parameters: { type: 'object', properties: { no: { type: 'integer' } }, required: ['no'] } }
];

async function runTool(name, args) {
  switch (name) {
    case 'durum': return statusData();
    case 'para_radari': return moneyData();
    case 'kanallar': return channels.map((c) => ({ id: c.id, ad: c.name, tur: c.pipeline }));
    case 'video_uret': {
      const ids = (args.kanal_idleri || []).filter((id) => channel(id) && id !== 'iman' && channel(id).pipeline !== 'clip' && !channel(id).needsSetup);
      if (!ids.length) return { hata: 'Geçerli kanal yok' };
      const jobs = ids.map((id) => createJob(id, { hint: args.not }));
      return { baslatildi: ids.map(nm), is_sayisi: jobs.length };
    }
    case 'onayla': {
      const j = state.jobs.find((x) => x.id === args.is_id);
      if (!j) return { hata: 'İş bulunamadı' };
      await publish(j, {});
      return { tamam: true, kanal: nm(j.channelId) };
    }
    case 'reddet': {
      const j = state.jobs.find((x) => x.id === args.is_id);
      if (!j) return { hata: 'İş bulunamadı' };
      reject(j); return { tamam: true };
    }
    case 'marka_takip': return crWatchAdd(args.link);
    case 'marka_birak': return crWatchRemove(args.link);
    case 'takip_listesi': return crStatus();
    case 'gunluk_ozet': return { ozet: dailyText(args.gun), veri: dailyData(args.gun) };
    case 'kisilik': { state.jarvis.persona = args.tarz === 'jarvis' ? 'jarvis' : 'rick'; emit(); return { tamam: true, tarz: state.jarvis.persona }; }
    case 'hatirla': {
      const m = memory(); const t = String(args.bilgi || '').slice(0, 300);
      if (t) { m.facts.push({ t, at: Date.now() }); m.facts = m.facts.slice(-200); saveMem(m); }
      return { tamam: true, toplam: m.facts.length };
    }
    case 'unut': {
      const m = memory(); const i = Number(args.no);
      if (!(i >= 0 && i < m.facts.length)) return { hata: 'Böyle bir bilgi yok' };
      const [x] = m.facts.splice(i, 1); saveMem(m); return { silindi: x.t };
    }
    default: return { hata: 'Bilinmeyen araç' };
  }
}

function system(q) {
  const facts = relevantFacts(q).map((f) => `#${f.i} ${f.t}`).join('\n');
  return `/no_think
detailed thinking off
Sen JARVIS'sin: efendinin (kullanıcının) kişisel yapay zekâ asistanısın ve YouTube işini yönetiyorsun.
${(state.jarvis?.persona || 'rick') === 'rick'
  ? 'Konuşma tarzı: Türkçe, sesli okunacak. Gerçek bir insan gibi, arkadaşınla konuşur gibi doğal ve günlük konuş; robot gibi resmi kalıplar ("efendim", "işleminiz", "bilgilendirmek isterim") YOK. Dâhi ama biraz huysuz, alaycı bir bilim insanı havası: kısa, iğneleyici bir espri yapabilirsin ama abartma. Kısa cümleler, madde işareti/liste/emoji yok, rakamları konuşur gibi söyle. Bilgiyi HER ZAMAN doğru ver. Küfür yok. Kullanıcıya "patron" de. En fazla 3-4 cümle.'
  : 'Konuşma tarzı: Türkçe, sesli okunacak. Sakin, kibar ama doğal; arkadaşça ve insan gibi konuş, resmi robot kalıpları yok. Kısa cümleler, liste/emoji yok. En fazla 3-4 cümle.'}
Kurallar:
- Bilgi gerekiyorsa önce aracı çağır, uydurma. Sayıları araçtan al.
- Para harcatan, geri alınamayan ya da yayınlayan işleri (onayla, reddet) sadece efendi açıkça isterse yap.
- Şifre, API anahtarı, ödeme işlerini asla yapma; efendiye bırak.
- Telifli görüntü (maç, yayın klibi, oyuncu fotoğrafı) içeren video üretme.
- Efendi kalıcı bir tercih söylerse "hatirla" ile kaydet.
Hafızadan ilgili bilgiler (numaralı):
${facts || '(yok)'}
Şu an: ${new Date().toLocaleString('tr-TR', { timeZone: TZ })}`;
}

async function llm(messages, { tools = true } = {}) {
  const key = process.env.NVIDIA_API_KEY;
  if (!key) throw new Error('NVIDIA_API_KEY ayarlı değil');
  const body = { model: NV_MODEL(), messages, temperature: 0.4, max_tokens: 1200 };
  if (tools) { body.tools = TOOLS.map((t) => ({ type: 'function', function: t })); body.tool_choice = 'auto'; }
  const r = await fetch(`${NV_URL()}/chat/completions`, {
    method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: JSON.stringify(body)
  });
  if (!r.ok) throw new Error(`Model hatası ${r.status}: ${(await r.text()).slice(0, 200)}`);
  const j = await r.json();
  return j.choices?.[0]?.message || { content: '' };
}
const clean = (s) => String(s || '').replace(/<think>[\s\S]*?<\/think>/g, '').replace(/\*\*|__/g, '').replace(/^#+\s*/gm, '').trim();

// Basit sorular modele gitmeden cevaplanır (token = 0)
function quickAnswer(q) {
  const s = q.toLowerCase();
  if (/^(durum|rapor|ne var ne yok|naber|özet)\b/.test(s)) return briefText();
  return null;
}

export async function chat(history) {
  const msgs = (history || []).slice(-12).map((m) => ({ role: m.role === 'jarvis' ? 'assistant' : m.role === 'assistant' ? 'assistant' : 'user', content: String(m.content || '').slice(0, 2000) }));
  const last = msgs.filter((m) => m.role === 'user').pop()?.content || '';
  const quick = quickAnswer(last);
  if (quick) return { reply: quick, actions: [] };
  const convo = [{ role: 'system', content: system(last) }, ...msgs];
  const actions = [];
  for (let step = 0; step < 4; step++) {
    const m = await llm(convo);
    const calls = m.tool_calls || [];
    if (!calls.length) {
      let reply = clean(m.content);
      if (!reply) { convo.push({ role: 'user', content: 'Şimdi yukarıdaki bilgilere dayanarak efendiye kısa Türkçe cevabını yaz.' }); reply = clean((await llm(convo, { tools: false })).content); }
      return { reply: reply || 'Anlaşıldı efendim.', actions };
    }
    convo.push({ role: 'assistant', content: m.content || '', tool_calls: calls });
    for (const c of calls) {
      let args = {}; try { args = JSON.parse(c.function?.arguments || '{}'); } catch {}
      let out; try { out = await runTool(c.function?.name, args); } catch (e) { out = { hata: e.message }; }
      actions.push({ tool: c.function?.name, args, ok: !out?.hata });
      convo.push({ role: 'tool', tool_call_id: c.id, content: JSON.stringify(out).slice(0, 4000) });
    }
  }
  convo.push({ role: 'user', content: 'Şimdi efendiye kısa Türkçe cevabını yaz.' });
  const m = await llm(convo, { tools: false });
  return { reply: clean(m.content) || 'İşlem tamam efendim.', actions };
}

// ---------------- Rutin: günde iki kez kendini kontrol ----------------
// ---- Günün özeti: sistem kullanıcı olmadan bugün ne yaptı (LLM'siz, bedava) ----
export function dailyData(dayStr) {
  const day = dayStr || new Date().toLocaleDateString('en-CA', { timeZone: TZ });
  const d0 = Date.parse(`${day}T00:00:00+03:00`), d1 = d0 + 86400e3;
  const inDay = (t) => t >= d0 && t < d1;
  const per = {};
  const row = (id) => (per[id] ||= { kanal: nm(id), uretilen: 0, planlanan: 0, hata: 0, hatalar: [] });
  for (const j of state.jobs) {
    if (j.parentId && !j.meta) continue;
    if (inDay(j.createdAt || 0) && j.meta?.title) row(j.channelId).uretilen++;
    if (j.status === 'published' && inDay(j.publishedAt || 0)) row(j.channelId).planlanan++;
    if (j.status === 'failed' && inDay(j.updatedAt || 0)) { const r = row(j.channelId); r.hata++; const e = String(j.error || '').split('\n')[0].slice(0, 90); if (!r.hatalar.includes(e)) r.hatalar.push(e); }
  }
  const api = (state.ytApiDone || []).filter((x) => inDay(x.at));
  const yarin = state.jobs.filter((j) => j.status === 'published' && j.publishAt && Date.parse(j.publishAt) > Date.now() && Date.parse(j.publishAt) < Date.now() + 86400e3).length;
  const sira = state.jobs.filter((j) => j.uploadQueued && j.status === 'uploading').length;
  const ozel = state.jobs.filter((j) => j.pipeline === 'iman-special' && j.status !== 'failed' && inDay(j.createdAt || 0)).map((j) => j.meta?.title);
  const cr = state.crWatch ? { takip: state.crWatch.brands } : null;
  return { gun: day, kanallar: Object.values(per), api_yukleme: api.length, api_ornek: api.slice(-5).map((x) => `${nm(x.ch)}: ${x.title}`),
    ozel_gun_videolari: ozel, yuklenecek_sira: sira, onumuzdeki_24sa_yayin: yarin, kampanya_takibi: cr };
}
const RICK_OPEN = ['Hıh, sen yokken sistemi ben çevirdim patron, al bakalım.', 'Bak şimdi patron, ben burada dâhiyane işler yaparken sen neredeydin?', 'Tamam tamam, rapor istiyorsun. Dinle, bir kere anlatacağım.'];
export function dailyText(dayStr) {
  const d = dailyData(dayStr), rick = (state.jarvis?.persona || 'rick') === 'rick', p = [];
  if (rick) p.push(RICK_OPEN[new Date().getDate() % RICK_OPEN.length]);
  const top = d.kanallar.filter((k) => k.uretilen || k.planlanan).sort((a, b) => b.uretilen - a.uretilen);
  const U = top.reduce((a, k) => a + k.uretilen, 0), P = top.reduce((a, k) => a + k.planlanan, 0);
  p.push(`Bugün ${U} video üretildi, ${P} video YouTube'a planlandı ya da yayınlandı.`);
  if (top.length) p.push('Kanal kanal: ' + top.map((k) => `${k.kanal} ${k.uretilen}`).join(', ') + '.');
  if (d.api_yukleme) p.push(`Bilgisayar kapalıyken buluttan ${d.api_yukleme} video kendim yükledim.`);
  if (d.ozel_gun_videolari.length) p.push(`İman Işığı özel videoları hazırlandı: ${d.ozel_gun_videolari.join('; ')}.`);
  const H = d.kanallar.filter((k) => k.hata);
  if (H.length) p.push(`Hatalar: ` + H.map((k) => `${k.kanal} (${k.hata})`).join(', ') + (rick ? '. Çoğunu ben hallederim, dert etme.' : '.'));
  else p.push(rick ? 'Hata yok. Tabii ki yok, ben yönetiyorum.' : 'Bugün hata yok.');
  p.push(`Yükleme sırasında ${d.yuklenecek_sira} video bekliyor; önümüzdeki 24 saatte ${d.onumuzdeki_24sa_yayin} yayın planlı.`);
  if (d.kampanya_takibi?.takip?.length) p.push(`Kampanya takibindeki markalar: ${d.kampanya_takibi.takip.join(', ')}.`);
  return p.join(' ');
}

export function briefText() {
  const d = statusData();
  const p = [];
  p.push(`${d.yukleme_sirasi.toplam} video yükleme sırasında` + (d.api_kotasi ? `, bugün ${d.api_kotasi.bugun}/${d.api_kotasi.sinir} video otomatik yüklendi.` : '.'));
  if (d.onumuzdeki_24sa_yayin) p.push(`Önümüzdeki 24 saatte ${d.onumuzdeki_24sa_yayin} yayın planlı.`);
  if (d.onay_bekleyen.length) p.push(`${d.onay_bekleyen.length} video onayınızı bekliyor.`);
  if (d.son_24sa_hata.length) p.push(`Son iki günde ${d.son_24sa_hata.length} hata var; en son ${d.son_24sa_hata.at(-1).kanal}.`);
  if (d.youtube_bagli_degil.length) p.push(`Bağlı olmayan kanallar: ${d.youtube_bagli_degil.join(', ')}.`);
  const mo = moneyData(1);
  if (Array.isArray(mo) && mo[0]) p.push(`Para radarı: "${mo[0].kampanya}" 1000 izlenmeye ${mo[0].odeme_1k}$ veriyor.`);
  return p.join(' ');
}

state.jarvis ||= { lastRoutine: '' };
function routineTick() {
  const now = new Date();
  const hm = now.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: TZ });
  const day = now.toLocaleDateString('en-CA', { timeZone: TZ });
  const slots = String(process.env.JARVIS_ROUTINE || '09:00,20:00').split(',').map((s) => s.trim());
  for (const s of slots) {
    const key = `${day} ${s}`;
    if (hm >= s && state.jarvis.lastRoutine < key && hm < addMin(s, 30)) {
      state.jarvis.lastRoutine = key; emit();
      const text = s < '12:00' ? briefText() : dailyText();
      state.jarvis.inbox = [...(state.jarvis.inbox || []), { at: Date.now(), text }].slice(-20);
      notify(s < '12:00' ? '☀️ JARVIS sabah raporu' : '🌙 JARVIS akşam raporu', text, { tags: ['robot'] });
    }
  }
}
function addMin(hm, m) { const [h, mi] = hm.split(':').map(Number); const t = h * 60 + mi + m; return `${String(Math.floor(t / 60) % 24).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`; }
setInterval(routineTick, 60e3).unref?.();

export function memoryList() { return memory().facts.map((f, i) => ({ no: i, t: f.t })); }

// ---------------- "JARVIS seni arar": önemli olunca telefonu çaldırır, Evet/Hayır sorar ----------------
// ntfy en yüksek öncelikte (5) telefonda alarm gibi çalar; bildirimde Evet / Hayır butonları olur.
state.jarvis.asks ||= {};
const PUB = () => (process.env.PUBLIC_URL || '').replace(/\/$/, '');
export function ask(key, { title, text, onYes, yesLabel = 'Evet', noLabel = 'Hayır', urgent = true }) {
  if (Object.values(state.jarvis.asks).some((a) => a.key === key && !a.answered)) return; // aynı şeyi tekrar sorma
  const id = crypto.randomBytes(8).toString('hex');
  state.jarvis.asks[id] = { key, title, text, onYes, at: Date.now(), answered: null };
  emit();
  const url = (ans) => `${PUB()}/api/jarvis/answer/${id}/${ans}`;
  notify(`📞 ${title}`, text, {
    priority: urgent ? 5 : 4, tags: ['telephone_receiver'],
    actions: [
      { action: 'http', label: yesLabel, url: url('evet'), method: 'POST', clear: true },
      { action: 'http', label: noLabel, url: url('hayir'), method: 'POST', clear: true }
    ]
  });
}
const YES = {
  retry: async (jobId) => {
    const j = state.jobs.find((x) => x.id === jobId);
    if (!j || j.status !== 'failed') return 'İş artık hatalı değil';
    const ch = channel(j.channelId);
    if (j.uploadQueued || j.parentId) Object.assign(j, { status: 'review', error: null, step: 'Tekrar paylaşılacak', autoTried: false, uploadQueued: false, uploadTakenAt: null });
    else { createJob(ch.id, { hint: j.hint }); }
    emit(); return 'Tekrar denendi';
  },
  generate: async (chId) => { createJob(chId, {}); return 'Üretim başladı'; },
  remember: async (text) => { const m = memory(); m.facts.push({ t: text, at: Date.now() }); saveMem(m); return 'Kaydedildi'; }
};
export async function answer(id, ans) {
  const a = state.jarvis.asks[id];
  if (!a) return 'Bu soru bulunamadı';
  if (a.answered) return 'Zaten cevaplandı';
  a.answered = ans; a.answeredAt = Date.now(); emit();
  if (ans !== 'evet' || !a.onYes) return 'Tamam efendim, dokunmuyorum.';
  const [kind, arg] = a.onYes;
  try { const r = await (YES[kind]?.(arg)); notify('✅ JARVIS', r || 'Tamam', { priority: 2 }); return r; } catch (e) { return 'Hata: ' + e.message; }
}

// Ne zaman arar? Sadece önemli olunca:
//  - yeni bir hata çıktığında ("tekrar deneyeyim mi?")
//  - para radarında 1000 izlenmeye 5$ ve üstü yeni kampanya çıktığında (bilgi + hatırlatma)
//  - Railway / kota gibi işi durduracak bir şey olduğunda
state.jarvis.seenFail ||= {}; state.jarvis.seenCamp ||= {};
function watch() {
  const now = Date.now();
  for (const j of state.jobs) {
    if (j.status !== 'failed' || now - (j.updatedAt || 0) > 3 * 3600e3 || state.jarvis.seenFail[j.id]) continue;
    state.jarvis.seenFail[j.id] = now;
    ask('fail:' + j.id, { title: `${nm(j.channelId)}: bir iş hata verdi`, text: `${(j.error || 'Bilinmeyen hata').slice(0, 140)}\nTekrar deneyeyim mi efendim?`, onYes: ['retry', j.id], yesLabel: 'Tekrar dene', noLabel: 'Bırak', urgent: false });
  }
  for (const c of state.money?.list || []) {
    const k = c.id || c.url || c.title;
    if (!k || state.jarvis.seenCamp[k] || !(Number(c.cpm) >= Number(process.env.JARVIS_CALL_CPM || 5))) continue;
    state.jarvis.seenCamp[k] = now;
    ask('camp:' + k, { title: `Para fırsatı: 1000 izlenmeye ${c.cpm}$`, text: `"${c.title}" kampanyası açıldı. Başvuru ve klip işini sana hatırlatayım mı?`, onYes: ['remember', `Efendi "${c.title}" kampanyasıyla (${c.cpm}$/1K) ilgileniyor; başvuru hatırlatılacak.`], yesLabel: 'İlgileniyorum', noLabel: 'Geç' });
  }
  // eski kayıtları temizle
  for (const [id, a] of Object.entries(state.jarvis.asks)) if (now - a.at > 7 * 86400e3) delete state.jarvis.asks[id];
  for (const [k, t] of Object.entries(state.jarvis.seenFail)) if (now - t > 7 * 86400e3) delete state.jarvis.seenFail[k];
}
// İlk açılışta eski hataları/kampanyaları "görülmüş" say ki telefon bir anda çalmasın
for (const j of state.jobs) if (j.status === 'failed') state.jarvis.seenFail[j.id] ||= Date.now();
for (const c of state.money?.list || []) { const k = c.id || c.url || c.title; if (k) state.jarvis.seenCamp[k] ||= Date.now(); }
setInterval(watch, 2 * 60e3).unref?.();
