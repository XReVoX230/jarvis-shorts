// Günlük TS2 senaryo paketi: sıradaki fikri seç, senaryo yaz, hook puanla, cfg + yükleme metni yaz.
// Ses (Kokoro) + WhisperX aynı workflow'da sonradan çalışır. Animasyonu JARVIS Blender'da yapar.
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';
import { ts2Script } from '../server/lib/claude.js';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const IF = path.join(ROOT, 'ci/ts2_fikirler.json');
const ideas = JSON.parse(fs.readFileSync(IF, 'utf8'));
const only = process.argv[2] || '';
const idea = ideas.find((x) => !x.done && (!only || x.channel === only));
if (!idea) { console.log('Sırada fikir yok'); fs.writeFileSync(process.env.GITHUB_OUTPUT || '/dev/null', 'cfg=\n', { flag: 'a' }); process.exit(0); }
const score = (h) => JSON.parse(spawnSync('python3', [path.join(ROOT, 'server/tools/hookscore/hookscore.py'), '--json', '--hook', h], { encoding: 'utf8' }).stdout)[0];
let best = null, fb = '';
for (let i = 0; i < 4; i++) {
  let s;
  try { s = await ts2Script(idea, { channel: idea.channel === 'goallore' ? 'Goal Lore' : 'Lorebyte', feedback: fb }); }
  catch (e) { console.log(`deneme ${i + 1}: cevap bozuk, atlandı (${String(e.message).slice(0, 80)})`); continue; }
  if (!Array.isArray(s.beats) || s.beats.length < 6) { fb = 'Need 8-10 beats.'; continue; }
  const words = s.beats.join(' ').split(/\s+/).length;
  const h = score(s.beats[0]);
  console.log(`deneme ${i + 1}: hook ${h.verdict} (${h.band}) | ${words} kelime | ${s.beats[0]}`);
  const val = h.verdict - (words > 135 || words < 80 ? 15 : 0);
  if (!best || val > best.val) best = { ...s, h, words, val };
  if (h.verdict >= 62 && words >= 80 && words <= 135) break;
  const weak = Object.entries(h.properties).sort((a, b) => a[1] - b[1])[0][0];
  fb = `Hook scored ${h.verdict}/100, weakest: ${weak}. Use "You/your", a concrete number, a stakes word (never/before/stop) and a question. ${words > 135 ? 'Too long, cut words.' : words < 80 ? 'Too short.' : ''}`;
}
if (!best) { console.log('Bugün geçerli senaryo çıkmadı, fikir sırada kalıyor'); fs.writeFileSync(process.env.GITHUB_OUTPUT || '/dev/null', 'cfg=\n', { flag: 'a' }); process.exit(0); }
best.title = best.title || idea.title; best.description = best.description || '';
const id = idea.id, cfg = `ci/ts2_${id}.json`;
fs.writeFileSync(path.join(ROOT, cfg), JSON.stringify({ id: `ts2-${id}`, voice: idea.voice || 'am_michael', speed: 1.05, tempo: 1.07, beats: best.beats }, null, 0));
fs.writeFileSync(path.join(ROOT, `ci/ts2_${id}-yukleme.txt`), `KANAL: ${idea.channel}\n\nBAŞLIK:\n${best.title}\n\nAÇIKLAMA:\n${best.description}\n\n#shorts #truestory ${idea.channel === 'goallore' ? '#football #footballhistory' : '#history #mystery'}\n\nHOOK PUANI: ${best.h.verdict} (${best.h.band}) | ${best.words} kelime\n\nSAHNE FİKİRLERİ:\n${(best.visuals || []).map((v, i) => `${i + 1}. ${v}`).join('\n')}\n\n⚠️ Bilgileri JARVIS animasyondan önce kontrol edecek.\n`);
idea.done = new Date().toISOString().slice(0, 10); idea.cfg = cfg;
fs.writeFileSync(IF, JSON.stringify(ideas, null, 1));
fs.writeFileSync(process.env.GITHUB_OUTPUT || '/dev/null', `cfg=${cfg}\ntitle=${best.title.replace(/\n/g, ' ')}\nhook=${best.h.verdict}\n`, { flag: 'a' });
console.log('Paket:', cfg, best.title);
