// Para radarı: Content Rewards'taki açık kampanyaları tarar, 1.000 izlenmeye
// MIN_CPM ve üstü ödeyenleri (ve havuz kampanyalarını) sıralar, kanallarla eşleştirir.
import { state, channels, save, emit } from './store.js';

export const MIN_CPM = Number(process.env.MIN_CPM) || 2;
const DISCOVER = 'https://contentrewards.com/c/discover';
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';

const money = (s) => {
  if (!s) return null;
  const m = String(s).replace(/,/g, '').match(/([\d.]+)\s*([KkMm])?/);
  if (!m) return null;
  return Number(m[1]) * (m[2] ? (/k/i.test(m[2]) ? 1e3 : 1e6) : 1);
};
const text = (html) => html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, ' ')
  .replace(/<[^>]+>/g, '\n').replace(/&amp;/g, '&').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&nbsp;/g, ' ')
  .split('\n').map((l) => l.trim()).filter(Boolean);

// Sayfadaki her kampanya kartını, kampanya linkinin etrafındaki metinden çıkar
export function parseDiscover(html) {
  const out = new Map();
  const re = /href="(?:https:\/\/contentrewards\.com)?\/c\/campaigns\/([0-9a-f-]{36})[^"]*"/g;
  let m; const hits = [];
  while ((m = re.exec(html))) hits.push({ id: m[1], i: m.index });
  for (let k = 0; k < hits.length; k++) {
    const { id, i } = hits[k];
    if (out.has(id)) continue;
    const end = hits.slice(k + 1).find((h) => h.id !== id)?.i ?? i + 6000;
    let chunk = html.slice(i, Math.min(end, i + 6000));
    chunk = chunk.slice(chunk.indexOf('>') + 1);
    const lines = text(chunk);
    const all = lines.join(' | ');
    const cpmM = all.match(/\$\s?([\d.]+)\s*\/\s*1K/i);
    const spentM = all.match(/\$\s?([\d.,]+[KkMm]?)\s*\/\s*\$\s?([\d.,]+[KkMm]?)/);
    const poolM = all.match(/\$\s?([\d.,]+[KkMm]?)\s*pool/i);
    // başlık: fiyat/oran olmayan, en uzun anlamlı satır
    const cands = lines.filter((l) => l.length > 6 && l.length < 140 && !/^\$|\/1K|^\d+[dwmy]|^\(|Verified$|^Clips?$|^CPM$|Loading/i.test(l));
    const title = cands.sort((a, b) => b.length - a.length)[0] || '';
    out.set(id, {
      id, url: `https://contentrewards.com/c/campaigns/${id}`, title,
      cpm: cpmM ? Number(cpmM[1]) : null,
      spent: spentM ? money(spentM[1]) : null, cap: spentM ? money(spentM[2]) : null,
      pool: poolM ? money(poolM[1]) : null
    });
  }
  return [...out.values()].map((c) => ({ ...c, left: c.cap != null && c.spent != null ? Math.max(0, c.cap - c.spent) : null }));
}

// Kampanyayı kanallarımızla eşleştir: yayıncı adı ya da konu (GTA vb.)
function match(c) {
  const t = c.title.toLowerCase();
  for (const ch of channels) {
    const names = Object.keys(ch.streamers || {});
    const hit = names.find((n) => n.length > 3 && t.includes(n.replace(/_$/, '')));
    if (hit) return { channel: ch.id, channelName: ch.name, why: hit };
  }
  if (/gta\s?(6|vi)/i.test(t)) return { channel: 'gta6', channelName: 'Vice City Daily', why: 'GTA 6' };
  if (/stream|twitch|kick|clip/i.test(t) || (c.categories || []).includes('Streamer')) return { channel: 'streams', channelName: 'Stream Moments Daily', why: 'yayın klibi' };
  return null;
}

export function rank(list) {
  return list
    .filter((c) => (c.cpm != null && c.cpm >= MIN_CPM) || c.pool)
    .filter((c) => c.left == null || c.left > 150)
    .map((c) => {
      const m = match(c);
      // kabaca: 100 bin izlenmeden beklenen kazanç (komisyon %10 düşülmüş), kalan bütçeyle sınırlı
      const est = c.cpm ? Math.min(c.cpm * 100 * 0.9, c.capPerClip ?? Infinity, c.left ?? Infinity) : null;
      return { ...c, ...m, est, kind: c.pool ? 'pool' : 'cpm', action: m ? 'mevcut' : 'yeni' };
    })
    .sort((a, b) => (b.cpm || 0) * Math.min(b.left || 5000, 5000) - (a.cpm || 0) * Math.min(a.left || 5000, 5000));
}

// Content Rewards'ın kendi keşif API'si (sayfanın kullandığı JSON)
const API = 'https://contentrewards.com/api/campaign/campaigns/discover?collapseGroups=true&limit=50&view=summary&sortBy=trending';
export function fromApi(c) {
  const yt = (c.payouts || []).find((p) => p.platform === 'youtube') || (c.payouts || [])[0] || {};
  const pool = c.payoutType === 'pool' ? (c.group?.summary?.pool?.budgetCents ?? c.budgetCents) : null;
  const budget = c.group?.summary?.budgetCents ?? c.budgetCents;
  const spent = c.group?.summary?.budgetSpentCents ?? c.metrics?.budgetSpentCents ?? 0;
  return {
    id: c.id, url: `https://contentrewards.com/c/campaigns/${c.id}`,
    title: c.group?.name || c.name, org: c.organizationName,
    cpm: c.payoutType === 'cpm' ? (yt.rateCents ?? c.primaryPayoutCents ?? 0) / 100 : null,
    capPerClip: yt.maxPayoutCents ? yt.maxPayoutCents / 100 : null,
    minPerClip: yt.minPayoutCents ? yt.minPayoutCents / 100 : null,
    pool: pool != null ? pool / 100 : null,
    cap: budget != null ? budget / 100 : null, spent: spent / 100,
    left: budget != null ? Math.max(0, (budget - spent) / 100) : null,
    youtube: (c.platforms || []).includes('youtube'),
    application: !!c.requiresApplication,
    creators: c.group?.summary?.creatorCount ?? c.metrics?.creatorCount ?? null,
    categories: (c.categories || []).map((x) => x.name),
    desc: String(c.description || '').slice(0, 280)
  };
}

let busy = false;
export async function refreshMoney() {
  if (busy) return state.money; busy = true;
  try {
    const seen = new Map(); let cursor = null, status = 0;
    for (let page = 0; page < 6; page++) {
      const r = await fetch(API + (cursor ? '&cursor=' + encodeURIComponent(cursor) : ''), { headers: { 'User-Agent': UA, 'Accept': 'application/json' } });
      status = r.status; if (!r.ok) break;
      const j = await r.json();
      for (const c of j.data || []) if (c.status !== 'ended') seen.set(c.id, fromApi(c));
      cursor = j.pagination?.nextCursor; if (!cursor || !(j.data || []).length) break;
    }
    let list = [...seen.values()];
    if (!list.length) { // yedek: HTML sayfası
      const r = await fetch(DISCOVER, { headers: { 'User-Agent': UA, 'Accept': 'text/html' } });
      list = parseDiscover(await r.text()).map((c) => ({ ...c, youtube: true }));
    }
    list = list.filter((c) => c.youtube !== false);
    state.money = { at: Date.now(), status, total: list.length, min: MIN_CPM, list: rank(list).slice(0, 40), error: list.length ? null : `Kampanya okunamadı (HTTP ${status})` };
  } catch (e) {
    state.money = { ...(state.money || {}), at: Date.now(), error: e.message };
  } finally { busy = false; save(); emit(); }
  return state.money;
}
setTimeout(() => refreshMoney(), 90_000).unref();
setInterval(() => refreshMoney(), 3 * 3600e3).unref();
