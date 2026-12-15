#!/usr/bin/env node
// KOMUTA bilgisayar ajanı
// Bilgisayarında çalışır, sunucuya bağlanır. Telefondan "üret" dediğinde
// sıradaki hazır videoyu klasörden alır ya da kendi programını çalıştırır ve sonucu gönderir.
// Ek paket gerekmez:  node agent/pc-agent.js
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Readable } from 'node:stream';
import { spawn } from 'node:child_process';

const here = path.dirname(fileURLToPath(import.meta.url));
const cfgPath = process.argv[2] || path.join(here, 'agent.config.json');
if (!fs.existsSync(cfgPath)) {
  console.error(`Ayar dosyası yok: ${cfgPath}\nagent.config.example.json dosyasını agent.config.json olarak kopyalayıp doldur.`);
  process.exit(1);
}
const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
const server = cfg.server.replace(/\/$/, '');
const H = { Authorization: `Bearer ${cfg.token}` };
const VIDEO_EXT = /\.(mp4|mov|mkv|webm|m4v)$/i;
const busy = new Set();

const say = (...a) => console.log(new Date().toLocaleTimeString('tr-TR'), ...a);

async function poll() {
  try {
    const r = await fetch(`${server}/agent/poll`, {
      method: 'POST', headers: { ...H, 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: cfg.name || os.hostname() })
    });
    if (r.status === 401) { say('❌ Şifre (token) yanlış'); return; }
    const { tasks } = await r.json();
    for (const t of tasks) if (!busy.has(t.id)) { busy.add(t.id); handle(t).finally(() => busy.delete(t.id)); }
  } catch (e) {
    say('Sunucuya ulaşılamadı:', e.message);
  }
}

async function handle(task) {
  const c = cfg.channels?.[task.channelId];
  say(`▶ ${task.channelId}: görev geldi`);
  try {
    if (!c) throw new Error(`agent.config.json içinde "${task.channelId}" kanalı tanımlı değil`);
    let file, notes = '';
    if (c.command) {
      file = await runCommand(c, task);
    } else if (c.folder) {
      file = nextFile(c.folder);
      if (!file) throw new Error(`Klasörde paylaşılacak video kalmadı: ${c.folder}`);
      const side = file.replace(/\.[^.]+$/, '.txt'); // videonun yanına not bırakabilirsin
      if (fs.existsSync(side)) notes = fs.readFileSync(side, 'utf8').slice(0, 2000);
    } else throw new Error('Kanal için "folder" ya da "command" ayarı gerekli');

    say(`⬆ ${path.basename(file)} gönderiliyor…`);
    const r = await fetch(`${server}/agent/upload/${task.jobId}`, {
      method: 'POST',
      headers: { ...H, 'Content-Type': 'application/octet-stream', 'x-filename': encodeURIComponent(path.basename(file)), 'x-notes': encodeURIComponent(notes) },
      body: Readable.toWeb(fs.createReadStream(file)),
      duplex: 'half'
    });
    if (!r.ok) throw new Error('Yükleme reddedildi: ' + (await r.text()));
    if (c.folder && !c.command) {
      const done = c.doneFolder || path.join(c.folder, 'gonderildi');
      fs.mkdirSync(done, { recursive: true });
      fs.renameSync(file, path.join(done, path.basename(file)));
      const side = file.replace(/\.[^.]+$/, '.txt');
      if (fs.existsSync(side)) fs.renameSync(side, path.join(done, path.basename(side)));
    }
    say(`✅ ${task.channelId}: gönderildi, onay telefonda`);
  } catch (e) {
    say(`❌ ${task.channelId}:`, e.message);
    await fetch(`${server}/agent/fail/${task.jobId}`, {
      method: 'POST', headers: { ...H, 'Content-Type': 'application/json' }, body: JSON.stringify({ error: e.message })
    }).catch(() => {});
  }
}

function nextFile(folder) {
  return fs.readdirSync(folder)
    .filter((f) => VIDEO_EXT.test(f))
    .map((f) => path.join(folder, f))
    .sort((a, b) => fs.statSync(a).mtimeMs - fs.statSync(b).mtimeMs)[0];
}

// Kendi üretim programını çalıştırır (ör. python uret.py). Çıktı dosyasını bekler.
function runCommand(c, task) {
  return new Promise((resolve, reject) => {
    const started = Date.now();
    const p = spawn(c.command, { cwd: c.cwd || process.cwd(), shell: true, env: { ...process.env, KOMUTA_CHANNEL: task.channelId, KOMUTA_JOB: task.jobId } });
    p.stdout.on('data', (d) => process.stdout.write(`[${task.channelId}] ${d}`));
    p.stderr.on('data', (d) => process.stderr.write(`[${task.channelId}] ${d}`));
    p.on('close', (code) => {
      if (code !== 0) return reject(new Error(`Program hata koduyla bitti: ${code}`));
      const out = c.output && fs.existsSync(c.output) && fs.statSync(c.output).mtimeMs >= started - 1000
        ? c.output
        : c.outputFolder ? nextNewest(c.outputFolder, started) : null;
      out ? resolve(out) : reject(new Error('Program bitti ama yeni video dosyası bulunamadı'));
    });
  });
}
function nextNewest(folder, since) {
  return fs.readdirSync(folder).filter((f) => VIDEO_EXT.test(f)).map((f) => path.join(folder, f))
    .filter((f) => fs.statSync(f).mtimeMs >= since - 1000)
    .sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs)[0];
}

say(`⚡ KOMUTA ajanı çalışıyor → ${server}`);
poll();
setInterval(poll, (cfg.pollSeconds || 10) * 1000);
