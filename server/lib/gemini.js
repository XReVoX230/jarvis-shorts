// Gemini: seslendirme (TTS), görsel (Imagen) ve video klip (Veo) üretimi.
import fs from 'node:fs';
import { GoogleGenAI } from '@google/genai';
import { spawn } from 'node:child_process';
import { run } from './ffmpeg.js';

const MOCK = process.env.MOCK === '1';
let client;
const ai = () => (client ||= new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY }));

// Metni sese çevirir, WAV olarak kaydeder
// Gemini anahtarı yoksa ya da ücretsiz kota bittiyse ücretsiz edge-tts'e düşer.
export async function tts(text, outWav, { style, lang, edgeVoice, localVoice, speed } = {}) {
  if (MOCK) {
    const secs = Math.max(2, Math.round(text.split(/\s+/).length / 2.3));
    await run(['-f', 'lavfi', '-i', `sine=frequency=220:duration=${secs}`, '-ar', '48000', '-ac', '2', outWav]);
    return;
  }
  if (process.env.GEMINI_API_KEY && process.env.TTS_ENGINE !== 'edge') {
    try { return await geminiTts(text, outWav, { style }); } catch (e) { console.warn('Gemini TTS olmadı, edge-tts kullanılıyor:', String(e?.message || e).slice(0, 160)); }
  }
  if (process.env.TTS_ENGINE === 'kokoro') {
    try { return await localTts('kokoro', text, outWav, [localVoice || 'am_michael', String(speed || process.env.KOKORO_SPEED || '0.98')]); }
    catch (e) { console.warn('Kokoro olmadı, edge-tts deneniyor:', String(e.message).split('\n').pop().slice(0, 160)); }
  }
  return edgeTts(text, outWav, { voice: edgeVoice || (lang === 'en' ? 'en-US-AndrewMultilingualNeural' : 'tr-TR-AhmetNeural') });
}

// edge-tts bazı bulut sunucularında (ör. GitHub Actions) Microsoft tarafından engellenebiliyor.
// 2 deneme başarısız olursa bu çalıştırmada edge-tts bırakılır ve ücretsiz, çevrimdışı Piper kullanılır.
let edgeDown = false;
async function edgeTts(text, outWav, { voice }) {
  if (!edgeDown && process.env.TTS_ENGINE !== 'piper') {
    for (let i = 0; i < 2; i++) {
      try { return await edgeOnce(text, outWav, voice); }
      catch (e) { console.warn(`edge-tts denemesi ${i + 1} olmadı: ${String(e.message).split('\n').pop().slice(0, 160)}`); await new Promise((r) => setTimeout(r, 2500)); }
    }
    if (!process.env.PIPER_MODEL) throw new Error('edge-tts çalışmadı (Microsoft bu sunucuyu engellemiş olabilir)');
    edgeDown = true; console.warn('edge-tts devre dışı, Piper kullanılıyor');
  }
  return localTts('piper', text, outWav, [process.env.PIPER_MODEL]);
}

function edgeOnce(text, outWav, voice) {
  const mp3 = outWav + '.mp3';
  return new Promise((resolve, reject) => {
    const p = spawn(process.env.EDGE_TTS_BIN || 'edge-tts', ['--voice', voice, `--rate=${process.env.EDGE_TTS_RATE || '-4%'}`, '--text', text, '--write-media', mp3]);
    let err = ''; p.stderr.on('data', (d) => (err = (err + d).slice(-600)));
    p.on('error', (e) => reject(new Error('edge-tts bulunamadı (pip install edge-tts): ' + e.message)));
    p.on('close', (c) => (c === 0 ? resolve() : reject(new Error('edge-tts hata: ' + err.trim()))));
  }).then(async () => { await run(['-i', mp3, '-ar', '48000', '-ac', '2', outWav]); fs.rmSync(mp3, { force: true }); });
}

async function localTts(engine, text, outWav, extra = []) {
  const raw = outWav + `.${engine}.wav`;
  const script = new URL('../tools/local_tts.py', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
  await new Promise((resolve, reject) => {
    const p = spawn(process.env.PYTHON_BIN || 'python3', [script, engine, raw, ...extra]);
    let err = ''; p.stderr.on('data', (d) => (err = (err + d).slice(-1500)));
    p.on('error', (e) => reject(new Error(`${engine} başlatılamadı: ` + e.message)));
    p.on('close', (c) => (c === 0 ? resolve() : reject(new Error(`${engine} hata: ` + err.trim().split('\n').slice(-3).join(' | ')))));
    p.stdin.end(text);
  });
  await run(['-i', raw, '-ar', '48000', '-ac', '2', outWav]);
  fs.rmSync(raw, { force: true });
}

async function geminiTts(text, outWav, { style } = {}) {
  const res = await withRetry(() => ai().models.generateContent({
    model: process.env.GEMINI_TTS_MODEL || 'gemini-2.5-flash-preview-tts',
    contents: [{ parts: [{ text: style ? `${style}: ${text}` : text }] }],
    config: {
      responseModalities: ['AUDIO'],
      speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: process.env.GEMINI_TTS_VOICE || 'Charon' } } }
    }
  }));
  const data = res.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData?.data;
  if (!data) throw new Error('Gemini ses üretmedi');
  const raw = outWav + '.pcm';
  fs.writeFileSync(raw, Buffer.from(data, 'base64'));
  await run(['-f', 's16le', '-ar', '24000', '-ac', '1', '-i', raw, '-ar', '48000', '-ac', '2', outWav]);
  fs.rmSync(raw, { force: true });
}

// Görsel üretir (Imagen), PNG kaydeder
export async function image(prompt, outPng, { vertical }) {
  if (MOCK) {
    const size = vertical ? '1080x1920' : '1920x1080';
    const hue = Math.floor(Math.random() * 360);
    await run(['-f', 'lavfi', '-i', `color=c=0x222244:s=${size}:d=1`, '-vf', `hue=h=${hue}`, '-frames:v', '1', outPng]);
    return;
  }
  const res = await withRetry(() => ai().models.generateImages({
    model: process.env.GEMINI_IMAGE_MODEL || 'imagen-4.0-generate-001',
    prompt,
    config: { numberOfImages: 1, aspectRatio: vertical ? '9:16' : '16:9' }
  }));
  const bytes = res.generatedImages?.[0]?.image?.imageBytes;
  if (!bytes) throw new Error('Gemini görsel üretmedi (içerik filtresine takılmış olabilir)');
  fs.writeFileSync(outPng, Buffer.from(bytes, 'base64'));
}

// Video klip üretir (Veo), MP4 kaydeder. Birkaç dakika sürebilir.
export async function clip(prompt, outMp4, { vertical }) {
  if (MOCK) {
    const size = vertical ? '1080x1920' : '1920x1080';
    await run(['-f', 'lavfi', '-i', `testsrc2=s=${size}:d=6:r=30`, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
      '-t', '6', '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', outMp4]);
    return;
  }
  let op = await withRetry(() => ai().models.generateVideos({
    model: process.env.GEMINI_VIDEO_MODEL || 'veo-3.0-generate-001',
    prompt,
    config: { numberOfVideos: 1, aspectRatio: vertical ? '9:16' : '16:9' }
  }));
  const started = Date.now();
  while (!op.done) {
    if (Date.now() - started > 15 * 60 * 1000) throw new Error('Veo 15 dakikada bitiremedi');
    await new Promise((r) => setTimeout(r, 10000));
    op = await ai().operations.getVideosOperation({ operation: op });
  }
  const video = op.response?.generatedVideos?.[0]?.video;
  if (!video) throw new Error('Gemini video üretmedi (içerik filtresine takılmış olabilir)');
  await ai().files.download({ file: video, downloadPath: outMp4 });
  // indirme bazen gecikmeli tamamlanıyor
  for (let i = 0; i < 30 && !fs.existsSync(outMp4); i++) await new Promise((r) => setTimeout(r, 1000));
}

async function withRetry(fn, tries = 3) {
  let err;
  for (let i = 0; i < tries; i++) {
    try { return await fn(); } catch (e) {
      err = e;
      const msg = String(e?.message || e);
      if (!/429|503|500|RESOURCE_EXHAUSTED|UNAVAILABLE|overloaded/i.test(msg)) throw e;
      await new Promise((r) => setTimeout(r, 5000 * (i + 1) ** 2));
    }
  }
  throw err;
}
