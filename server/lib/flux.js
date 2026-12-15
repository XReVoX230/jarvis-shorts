// Ücretsiz NVIDIA NIM görsel üretimi (FLUX.1-schnell). Erişim yoksa hata atar, çağıran SVG'ye düşer.
import fs from 'node:fs';

const URL_ = () => process.env.FLUX_URL || 'https://ai.api.nvidia.com/v1/genai/black-forest-labs/flux.1-schnell';
const STYLE = 'cinematic photograph, dramatic moody lighting, shallow depth of field, 35mm film look, high detail, vertical composition, no text, no letters, no logos, no watermark, faces not visible';
let disabled = false;

export const status = { nim: null, pollinations: null };

// NIM FLUX olmazsa Pollinations (anahtarsız, ~15 sn'de bir istek) denenir
export async function image(prompt, outPng, opts = {}) {
  try { await nimImage(prompt, outPng, opts); status.nim = 'ok'; return 'nim'; }
  catch (e) { status.nim = e.message.slice(0, 90); }
  if (process.env.POLLINATIONS !== '1') throw new Error(status.nim); // Pollinations filigran ekleyebiliyor: varsayılan kapalı
  await pollinations(prompt, outPng, opts); status.pollinations = 'ok'; return 'pollinations';
}

let lastPoll = 0, pollQueue = Promise.resolve(), pollDown = false;
function pollinations(prompt, outPng, { vertical = true, seed } = {}) {
  const job = pollQueue.then(async () => {
    if (pollDown) throw new Error('Pollinations bu çalıştırmada kapalı');
    let err;
    for (let i = 0; i < 3; i++) {
      const wait = lastPoll + 16000 - Date.now(); if (wait > 0) await new Promise((r) => setTimeout(r, wait));
      lastPoll = Date.now();
      const q = new URLSearchParams({ width: vertical ? '1080' : '1920', height: vertical ? '1920' : '1080', nologo: 'true', model: 'flux', seed: String((seed ?? 1) + i) });
      try {
        const r = await fetch(`https://image.pollinations.ai/prompt/${encodeURIComponent(`${prompt}. ${STYLE}`.slice(0, 700))}?${q}`, { signal: AbortSignal.timeout(90000) });
        const ct = r.headers.get('content-type') || '';
        if (r.ok && ct.startsWith('image/')) { fs.writeFileSync(outPng, Buffer.from(await r.arrayBuffer())); return; }
        err = new Error(`Pollinations ${r.status} ${ct}`);
        if ([401, 402, 403].includes(r.status)) { pollDown = true; break; }
      } catch (e) { err = e; }
    }
    status.pollinations = String(err?.message || err).slice(0, 90);
    throw err;
  });
  pollQueue = job.catch(() => {});
  return job;
}

async function nimImage(prompt, outPng, { vertical = true, seed } = {}) {
  if (disabled) throw new Error('NIM FLUX bu çalıştırmada kapalı');
  const body = { prompt: `${prompt}. ${STYLE}`.slice(0, 900), width: vertical ? 768 : 1344, height: vertical ? 1344 : 768, steps: 4, seed: seed ?? Math.floor(Math.random() * 1e9) };
  let lastErr;
  for (let i = 0; i < 3; i++) {
    const r = await fetch(URL_(), { method: 'POST', headers: { Authorization: `Bearer ${process.env.NVIDIA_API_KEY}`, Accept: 'application/json', 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (r.ok) {
      const j = await r.json();
      const a = j.artifacts?.[0] || j.data?.[0];
      const b64 = a?.base64 || a?.b64_json || j.image;
      if (a?.finishReason && a.finishReason !== 'SUCCESS') { lastErr = new Error('FLUX içerik filtresi: ' + a.finishReason); body.seed++; continue; }
      if (!b64) { lastErr = new Error('FLUX görsel döndürmedi'); continue; }
      fs.writeFileSync(outPng, Buffer.from(b64, 'base64'));
      return;
    }
    const t = (await r.text()).slice(0, 160);
    lastErr = new Error(`FLUX hatası ${r.status}: ${t}`);
    if ([401, 403, 404].includes(r.status)) { disabled = true; break; } // bu hesapta yok: bir daha deneme
    await new Promise((res) => setTimeout(res, 4000 * (i + 1)));
  }
  throw lastErr;
}
