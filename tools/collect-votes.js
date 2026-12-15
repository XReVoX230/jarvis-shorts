// Oy toplayıcı (3 saatte bir): 1) ntfy düğme oyları (ntfy ~12 saat saklar)  2) YouTube yorumlarında A/B sayımı (yt-dlp)
// Sonuç ci/votes.json: { key: { v, t, src, a, b } }. Düğme oyu yorum sayımından önceliklidir.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
const file = 'ci/votes.json';
const votes = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : {};
const channels = JSON.parse(fs.readFileSync('config/channels.json', 'utf8'));
const epTime = (e) => e?.at || (e?.date ? Date.parse(`${e.date}T00:00:00+03:00`) : 0);

// 1) ntfy düğmeleri
const topic = process.env.NTFY_TOPIC;
if (topic) try {
  const server = (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
  const r = await fetch(`${server}/${topic}-oy/json?poll=1&since=all`, { signal: AbortSignal.timeout(20000) });
  for (const l of (await r.text()).trim().split('\n').filter(Boolean)) {
    let m; try { m = JSON.parse(l); } catch { continue; }
    const k = /^([\w-]+):([AB])$/.exec(String(m?.message || '').trim());
    if (m?.event !== 'message' || !k) continue;
    const t = m.time * 1000;
    if (!votes[k[1]] || votes[k[1]].src !== 'buton' || votes[k[1]].t < t) votes[k[1]] = { v: k[2], t, src: 'buton' };
  }
} catch (e) { console.warn('ntfy okunamadı:', e.message); }

if (process.argv[2] === '--test') { for (const t of process.argv.slice(3)) console.log(JSON.stringify(t), votePick(t, { a: 'Run outside', b: 'Stay hidden' })); process.exit(0); }

// 2) YouTube yorumları: oy bekleyen her dizinin son bölümünü kanal RSS'inde bul, yorumlardaki A/B'leri say
// "A", "b!!", "Option A", "I pick B", "(A)", "A) run" ya da seçeneğin kendisi ("run outside") → oy; "a lot of fear" → oy değil
export function votePick(txt, choice = {}) {
  const t = String(txt).trim();
  let m = /^(?:option|choice|i\s*(?:pick|choose|vote(?:\s*for)?)|team|go)\s*\(?([ab])\b/i.exec(t)
    || /^\(?([ab])\)?(?:\s*[!.):,\-]|\s*$|\s+(?:\d|[^\w\s]))/i.exec(t);
  if (m) return m[1].toUpperCase();
  const low = norm(t), ha = choice.a && low.includes(norm(choice.a)), hb = choice.b && low.includes(norm(choice.b));
  if (ha && !hb) return 'A'; if (hb && !ha) return 'B';
  // seçeneğin ilk kelimesi de sayılır ("run" -> Run outside, "stay" -> Stay hidden), iki seçenekte farklıysa
  const wa = norm(choice.a || '').split(' ')[0], wb = norm(choice.b || '').split(' ')[0];
  if (wa && wb && wa !== wb) { const words = low.split(' '); const ia = words.includes(wa), ib = words.includes(wb); if (ia && !ib) return 'A'; if (ib && !ia) return 'B'; }
  return null;
}
function norm(s) { return String(s).replace(/#\w+/g, '').replace(/[^\w:]+/g, ' ').trim().toLowerCase(); }
for (const sf of fs.readdirSync('ci').filter((f) => /^series_.+\.json$/.test(f))) {
  const key = sf.slice(7, -5);
  const ch = channels.find((c) => key === c.id || key.startsWith(c.id + '_'));
  const series = JSON.parse(fs.readFileSync(path.join('ci', sf), 'utf8'));
  const last = (series.episodes || []).at(-1);
  if (!ch?.youtubeId || !last || last.picked) continue;
  const since = epTime(last);
  if (votes[key]?.src === 'buton' && votes[key].t >= since) continue;
  try {
    const xml = await (await fetch(`https://www.youtube.com/feeds/videos.xml?channel_id=${ch.youtubeId}`, { signal: AbortSignal.timeout(20000) })).text();
    const want = norm(last.title);
    const entry = [...xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)].map((m) => ({
      id: /<yt:videoId>([^<]+)/.exec(m[1])?.[1], title: /<title>([^<]+)/.exec(m[1])?.[1] || '', pub: Date.parse(/<published>([^<]+)/.exec(m[1])?.[1] || 0)
    })).find((e) => e.id && (norm(e.title) === want || norm(e.title).startsWith(want.slice(0, 20))));
    if (!entry) { console.log(`[${key}] video kanalda bulunamadı: ${last.title}`); continue; }
    const out = `/tmp/c_${key}`;
    const r = spawnSync('yt-dlp', ['--skip-download', '--write-comments', '--no-warnings', '--extractor-args', 'youtube:max_comments=300,all,100;comment_sort=new', '-o', out, `https://www.youtube.com/shorts/${entry.id}`], { encoding: 'utf8', timeout: 180000 });
    const info = fs.existsSync(out + '.info.json') ? JSON.parse(fs.readFileSync(out + '.info.json', 'utf8')) : null;
    if (!info) { console.log(`[${key}] yorumlar okunamadı: ${(r.stderr || '').trim().split('\n').pop()}`); continue; }
    let a = 0, b = 0; const seen = new Set();
    for (const c of info.comments || []) {
      if (c.author_is_uploader || seen.has(c.author_id)) continue;
      const txt = String(c.text || '').trim();
      const pick = votePick(txt, last.choice);
      if (!pick) continue;
      seen.add(c.author_id); pick === 'A' ? a++ : b++;
    }
    console.log(`[${key}] ${entry.id} yorum sayımı: A=${a} B=${b} (${(info.comments || []).length} yorum)`);
    if (a !== b) votes[key] = { v: a > b ? 'A' : 'B', t: Date.now(), src: 'yorum', a, b };
  } catch (e) { console.warn(`[${key}] yorum kontrolü hata:`, e.message); }
}
fs.mkdirSync('ci', { recursive: true });
fs.writeFileSync(file, JSON.stringify(votes, null, 1) + '\n');
console.log(JSON.stringify(votes));
