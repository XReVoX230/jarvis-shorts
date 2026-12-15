// JARVIS sesi: Microsoft'un doğal Türkçe erkek sesi (edge-tts) + hafif dijital efekt
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn } from 'node:child_process';
import os from 'node:os';

const DIR = path.join(os.tmpdir(), 'tts');
fs.mkdirSync(DIR, { recursive: true });
const VOICE = process.env.JARVIS_VOICE || 'tr-TR-AhmetNeural';
const FX_RICK = 'highpass=f=140,lowpass=f=7000,asoftclip=type=tanh,vibrato=f=6:d=0.06,acompressor=threshold=-20dB:ratio=4:attack=4:release=60,volume=1.8';
const FX = 'highpass=f=110,lowpass=f=9500,chorus=0.55:0.85:28:0.22:0.25:2,aecho=0.85:0.5:14:0.12,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,volume=1.6';

const run = (cmd, args) => new Promise((res, rej) => {
  const p = spawn(cmd, args); let err = '';
  const k = setTimeout(() => p.kill('SIGKILL'), 60_000);
  p.stderr.on('data', (d) => (err = (err + d).slice(-800)));
  p.on('error', rej);
  p.on('close', (c) => { clearTimeout(k); c ? rej(new Error(`${cmd}: ${err.trim().split('\n').pop()}`)) : res(); });
});

const VOICES = {
  ahmet: { v: 'tr-TR-AhmetNeural', rate: '+6%', pitch: '-8Hz', fx: true },
  // huysuz çılgın bilim insanı: hızlı, kalın, hırıltılı (gerçek bir kişinin sesi taklit edilmez)
  rick: { v: 'tr-TR-AhmetNeural', rate: '+16%', pitch: '-16Hz', fx: 'rick' },
  andrew: { v: 'en-US-AndrewMultilingualNeural', rate: '-4%', pitch: '-4Hz', fx: false },
  brian: { v: 'en-US-BrianMultilingualNeural', rate: '-4%', pitch: '-6Hz', fx: false },
  andrewfx: { v: 'en-US-AndrewMultilingualNeural', rate: '-4%', pitch: '-4Hz', fx: true },
};
// Gerçekçi tonlama: Google Gemini TTS (stil komutu ile). GEMINI_API_KEY yoksa ya da hata verirse edge-tts'e düşer.
const GEMINI_MODELS = [process.env.GEMINI_TTS_MODEL, 'gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts'].filter(Boolean);
const STYLE = {
  rick: { voice: process.env.GEMINI_RICK_VOICE || 'Algenib', style: 'Türkçe konuş. Karakter: 70 yaşında, dâhi ama hayattan bıkmış, alaycı ve sinirli bir çılgın bilim insanı. Ses kalın, hırıltılı, çatlak ve biraz kısık; sanki az önce içmiş gibi kelimeleri hafif yuvarlıyor. Tempo hızlı ve düzensiz: bazen cümleyi aceleyle geçiyor, bazen önemli kelimede duruyor. Arada iç çekiyor, homurdanıyor, bir iki yerde küçük bir geğirme sesi var, cümle sonlarında küçümseyici bir vurgu yapıyor. Asla robot gibi değil, gerçek bir insan doğallığında. Aşağıdaki metni kelimesi kelimesine oku:' },
  ahmet: { voice: 'Charon', style: 'Türkçe konuş. Sakin, kendinden emin, saygılı bir İngiliz uşak gibi, doğal ve sıcak bir tonla oku:' }
};
async function geminiSpeak(text, voice, out) {
  const key = process.env.GEMINI_API_KEY; const st = STYLE[voice];
  if (!key || !st) return false;
  let lastErr;
  for (const model of GEMINI_MODELS) {
    try {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method: 'POST', headers: { 'x-goog-api-key': key, 'Content-Type': 'application/json' },
        body: JSON.stringify({ contents: [{ parts: [{ text: `${st.style}\n\n${text}` }] }],
          generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: st.voice } } } } })
      });
      const j = await r.json();
      if (!r.ok) throw new Error(`${model} ${r.status}: ${j.error?.message || ''}`.slice(0, 200));
      const b64 = j.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData?.data;
      if (!b64) throw new Error(model + ': ses dönmedi');
      const pcm = out + '.pcm'; fs.writeFileSync(pcm, Buffer.from(b64, 'base64'));
      await run('ffmpeg', ['-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', pcm, '-ar', '44100', '-b:a', '128k', out]);
      fs.rmSync(pcm, { force: true });
      return true;
    } catch (e) { lastErr = e; }
  }
  ttsInfo.geminiErr = String(lastErr?.message || lastErr).slice(0, 200);
  return false;
}
export const ttsInfo = { geminiErr: null };

export async function speak(text, { fx = true, voice } = {}) {
  const V = VOICES[voice] || { v: VOICE, rate: '-6%', pitch: '-8Hz', fx };
  fx = fx && V.fx;
  text = String(text || '').replace(/\s+/g, ' ').trim().slice(0, 1500);
  if (!text) throw new Error('Metin yok');
  const key = crypto.createHash('sha1').update((process.env.GEMINI_API_KEY ? 'g' : '') + (voice || '') + V.v + V.rate + V.pitch + fx + text).digest('hex').slice(0, 16);
  const out = path.join(DIR, key + '.mp3');
  if (fs.existsSync(out)) return out;
  if (await geminiSpeak(text, voice, out)) { ttsInfo.geminiErr = null; return out; }
  const raw = path.join(DIR, key + '_raw.mp3');
  await run('edge-tts', ['--voice', V.v, `--rate=${V.rate}`, `--pitch=${V.pitch}`, '--text', text, '--write-media', raw]);
  if (fx) await run('ffmpeg', ['-y', '-i', raw, '-af', V.fx === 'rick' ? FX_RICK : FX, '-ar', '44100', '-b:a', '128k', out]);
  else fs.renameSync(raw, out);
  fs.rmSync(raw, { force: true });
  // eski dosyaları temizle
  const files = fs.readdirSync(DIR); if (files.length > 400) for (const f of files.slice(0, 200)) fs.rmSync(path.join(DIR, f), { force: true });
  return out;
}
