// PIN ile giriş (banka uygulaması gibi). PIN'in kendisi saklanmaz, sadece özeti (scrypt).
import crypto from 'node:crypto';
import { state, emit } from './store.js';

const MAX_FAILS = 5;
const LOCK_MS = 15 * 60 * 1000;
const SESSION_DAYS = 120;

state.auth ||= { pin: null, sessions: {}, fails: 0, lockedUntil: 0 };
const A = state.auth;

const hash = (pin, salt) => crypto.scryptSync(String(pin), salt, 32).toString('hex');
const sha = (t) => crypto.createHash('sha256').update(t).digest('hex');
export const PIN_LEN = [4, 6].includes(Number(process.env.PIN_LENGTH)) ? Number(process.env.PIN_LENGTH) : 4;
const validPin = (p) => new RegExp(`^\\d{${PIN_LEN}}$`).test(String(p || ''));

export const hasPin = () => !!A.pin;

function newSession() {
  const token = crypto.randomBytes(32).toString('base64url');
  A.sessions[sha(token)] = { created: Date.now(), expires: Date.now() + SESSION_DAYS * 864e5 };
  emit();
  return token;
}

function checkPin(pin) {
  if (Date.now() < A.lockedUntil) {
    const m = Math.ceil((A.lockedUntil - Date.now()) / 60000);
    throw Object.assign(new Error(`Çok fazla yanlış deneme. ${m} dakika sonra tekrar dene.`), { status: 429 });
  }
  const [salt, h] = (A.pin || '').split(':');
  const ok = A.pin && crypto.timingSafeEqual(Buffer.from(hash(pin, salt), 'hex'), Buffer.from(h, 'hex'));
  if (!ok) {
    A.fails++;
    if (A.fails >= MAX_FAILS) { A.lockedUntil = Date.now() + LOCK_MS; A.fails = 0; }
    emit();
    const left = A.lockedUntil > Date.now() ? 0 : MAX_FAILS - A.fails;
    throw Object.assign(new Error(left ? `PIN yanlış. ${left} hakkın kaldı.` : 'PIN yanlış. 15 dakika kilitlendi.'), { status: 401 });
  }
  A.fails = 0;
  emit();
}

function setPin(pin) {
  if (!validPin(pin)) throw new Error(`PIN ${PIN_LEN} haneli olmalı`);
  if (/^(\d)\1+$/.test(pin) || '0123456789'.includes(pin) || '9876543210'.includes(pin)) {
    throw new Error('Bu PIN çok kolay (1111, 1234 gibi). Başka bir PIN seç.');
  }
  const salt = crypto.randomBytes(16).toString('hex');
  A.pin = `${salt}:${hash(pin, salt)}`;
}

export function sessionValid(token) {
  if (!token) return false;
  const s = A.sessions[sha(token)];
  return !!s && s.expires > Date.now();
}

export function routes(app) {
  app.get('/api/auth/status', (req, res) => res.json({ hasPin: hasPin(), pinLength: PIN_LEN }));

  // İlk kurulum: PIN yoksa belirlenir. (Eski kurulumlarda PANEL_TOKEN ile de kurulabilir.)
  app.post('/api/auth/setup', (req, res) => {
    if (hasPin()) return res.status(409).json({ error: 'PIN zaten belirlenmiş' });
    try { setPin(req.body?.pin); } catch (e) { return res.status(400).json({ error: e.message }); }
    res.json({ token: newSession() });
  });

  app.post('/api/auth/login', (req, res) => {
    if (!hasPin()) return res.status(409).json({ error: 'Önce PIN belirle' });
    try { checkPin(req.body?.pin); } catch (e) { return res.status(e.status || 400).json({ error: e.message }); }
    res.json({ token: newSession() });
  });

  app.post('/api/auth/change', (req, res) => {
    if (!sessionValid(tokenOf(req))) return res.status(401).json({ error: 'Yetkisiz' });
    try {
      checkPin(req.body?.oldPin);
      setPin(req.body?.newPin);
    } catch (e) { return res.status(e.status || 400).json({ error: e.message }); }
    // Diğer tüm cihazlardan çıkış yap, bu cihaza yeni oturum ver
    A.sessions = {};
    res.json({ token: newSession() });
  });

  app.post('/api/auth/logout', (req, res) => {
    const t = tokenOf(req);
    if (t) delete A.sessions[sha(t)];
    emit();
    res.json({ ok: true });
  });
}

export const tokenOf = (req) => (req.headers.authorization || '').replace(/^Bearer /, '') || req.query.token;
