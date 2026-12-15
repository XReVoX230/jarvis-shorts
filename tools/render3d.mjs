// 3D gerilim bölümünü kare kare çizer (headless Chrome + WebGL/SwiftShader) ve sessiz MP4 yazar.
// Kullanım: node tools/render3d.mjs spec.json out.mp4
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [specPath, outPath] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const FPS = spec.fps || 30;
let pw;
try { pw = await import(process.env.PLAYWRIGHT_PATH || 'playwright'); } catch { pw = await import('playwright'); }
const chromium = pw.chromium || pw.default?.chromium;
const browser = await chromium.launch({ headless: true, executablePath: process.env.CHROME_PATH || undefined,
  args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: spec.w || 720, height: spec.h || 1280 } });
page.on('console', (m) => { if (m.type() === 'error') console.error('[sayfa]', m.text()); });
page.on('pageerror', (e) => console.error('[sayfa hata]', e.message));
await page.goto(pathToFileURL(path.join(ROOT, 'server/tools/scene3d/index.html')).href);
const total = await page.evaluate((s) => window.setup(s), spec);
const n = Math.ceil(total * FPS);
const ff = spawn('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-vf', ((spec.w || 720) > (spec.h || 1280) ? 'scale=1920:1080' : 'scale=1080:1920') + ':flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', String(FPS), outPath], { stdio: ['pipe', 'inherit', 'inherit'] });
const t0 = Date.now();
for (let i = 0; i < n; i++) {
  const url = await page.evaluate((t) => window.renderFrame(t), i / FPS);
  const buf = Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
  if (i % 150 === 0) console.log(`3D kare ${i}/${n} (${((Date.now() - t0) / 1000).toFixed(0)} sn)`);
}
ff.stdin.end();
await new Promise((r, j) => ff.on('close', (c) => (c ? j(new Error('ffmpeg 3D ' + c)) : r())));
await browser.close();
console.log(JSON.stringify({ duration: total, frames: n, seconds: (Date.now() - t0) / 1000 }));
