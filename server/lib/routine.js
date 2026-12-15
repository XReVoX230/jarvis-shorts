// Claude görevleri köprüsü.
// KOMUTA, "KOMUTA Dağıtıcı" adlı Claude görevini API ile tetikler; dağıtıcı her kanalın kendi
// Claude görevini başlatır. Kanal görevi videoları üretir, kanalın GitHub reposuna
// komuta/<işNo>.json teslim dosyasıyla birlikte koyar. KOMUTA bu dosyayı okuyup onaya sunar.
const MOCK = process.env.MOCK === '1';

export const configured = () => !!(process.env.ROUTINE_URL && process.env.ROUTINE_TOKEN);

export async function fire(payload) {
  if (MOCK) return { claude_code_session_url: null, mock: true };
  if (!configured()) throw new Error('Claude bağlantısı kurulmamış (ROUTINE_URL / ROUTINE_TOKEN).');
  const text = `KOMUTA isteği (JSON):\n${JSON.stringify(payload, null, 2)}`;
  let last;
  for (let i = 0; i < 3; i++) {
    const r = await fetch(process.env.ROUTINE_URL, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${process.env.ROUTINE_TOKEN}`,
        'anthropic-version': '2023-06-01',
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ text })
    });
    if (r.ok) return r.json();
    last = `${r.status} ${(await r.text()).slice(0, 300)}`;
    if (![429, 500, 503].includes(r.status)) break;
    await new Promise((res) => setTimeout(res, 5000 * (i + 1)));
  }
  throw new Error('Claude görevi başlatılamadı: ' + last);
}

const OWNER = () => process.env.GITHUB_OWNER || '';
export const rawUrl = (repo, path, branch = 'main') =>
  `https://raw.githubusercontent.com/${OWNER()}/${repo}/${branch}/${path.split('/').map(encodeURIComponent).join('/')}`;

// Teslim dosyasını oku (yoksa null)
export async function readJson(repo, path, branch = 'main') {
  const r = await fetch(rawUrl(repo, path, branch) + `?t=${Date.now()}`, { headers: { 'Cache-Control': 'no-cache' } });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`GitHub ${r.status}`);
  try { return await r.json(); } catch { return null; }
}

export async function download(repo, path, dest, branch = 'main') {
  return downloadUrl(rawUrl(repo, path, branch), dest);
}
export async function downloadUrl(url, dest) {
  const fs = await import('node:fs');
  const { Readable } = await import('node:stream');
  const { pipeline } = await import('node:stream/promises');
  const r = await fetch(url + (url.includes('?') ? '&' : '?') + `t=${Date.now()}`);
  if (!r.ok) throw new Error(`Video indirilemedi (${r.status}): ${url}`);
  await pipeline(Readable.fromWeb(r.body), fs.createWriteStream(dest));
}
