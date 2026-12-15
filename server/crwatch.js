// Content Rewards marka takibi: takip edilen markalar yeni kampanya açınca telefona bildirim.
import { state, emit } from './store.js';
import { notify } from './lib/notify.js';

const BASE = 'https://contentrewards.com';
state.crWatch ||= { brands: ['my-team-my-home'], seen: {}, last: 0, err: null };
const W = state.crWatch;

const UA = { 'User-Agent': 'Mozilla/5.0 (komuta watcher)', 'Accept': 'text/html' };
const slugOf = (s) => String(s || '').trim().replace(/^https?:\/\/[^/]+\//, '').replace(/[/?#].*$/, '').toLowerCase();

async function campaignInfo(id) {
  try {
    const h = await (await fetch(`${BASE}/c/campaigns/${id}`, { headers: UA })).text();
    const title = (h.match(/<title>([^<]*)<\/title>/) || [])[1]?.replace(/\s*\|\s*Content Rewards\s*$/, '') || 'Yeni kampanya';
    const desc = (h.match(/<meta[^>]+name="description"[^>]+content="([^"]*)"/) || h.match(/property="og:description"[^>]+content="([^"]*)"/) || [])[1] || '';
    const rate = (h.match(/\$\d[\d.,]*\s*(?:\/\s*(?:Post|1K)|per (?:post|1K))/i) || [])[0] || '';
    return { title, desc: desc.replace(/&amp;/g, '&').replace(/&#x27;|&#39;/g, "'").slice(0, 160), rate };
  } catch { return { title: 'Yeni kampanya', desc: '', rate: '' }; }
}

export async function crCheck({ silent = false } = {}) {
  W.last = Date.now(); W.err = null;
  for (const b of W.brands) {
    try {
      const r = await fetch(`${BASE}/${b}`, { headers: UA });
      if (!r.ok) throw new Error(`${b}: ${r.status}`);
      const ids = [...new Set((await r.text()).match(/campaigns\/[0-9a-f-]{36}/g) || [])].map((x) => x.split('/')[1]);
      const first = !W.seen[b];
      W.seen[b] ||= [];
      for (const id of ids) {
        if (W.seen[b].includes(id)) continue;
        W.seen[b].push(id);
        if (first || silent) continue;          // ilk taramada mevcutları sadece kaydet
        const c = await campaignInfo(id);
        notify(`💰 ${b}: yeni kampanya!`, `${c.title}${c.rate ? ' — ' + c.rate : ''}\n${c.desc}`, {
          priority: 5, tags: ['moneybag'],
          actions: [{ action: 'view', label: 'Kampanyayı aç', url: `${BASE}/c/campaigns/${id}` }]
        });
      }
    } catch (e) { W.err = String(e.message || e).slice(0, 200); }
  }
  emit();
  return crStatus();
}

export function crStatus() { return { brands: W.brands, seen: Object.fromEntries(Object.entries(W.seen).map(([k, v]) => [k, v.length])), last: W.last, err: W.err }; }

export async function crWatchAdd(input) {
  const b = slugOf(input);
  if (!b || b.startsWith('c/')) return { hata: 'Marka sayfası linki ver (contentrewards.com/<marka>)' };
  if (!W.brands.includes(b)) W.brands.push(b);
  await crCheck();                              // yeni markanın mevcut kampanyalarını sessizce kaydeder
  return { tamam: true, takip: W.brands };
}
export function crWatchRemove(input) { const b = slugOf(input); W.brands = W.brands.filter((x) => x !== b); delete W.seen[b]; emit(); return { tamam: true, takip: W.brands }; }

setTimeout(() => crCheck().catch(() => {}), 2 * 60e3);
setInterval(() => crCheck().catch(() => {}), 60 * 60e3);
