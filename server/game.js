// Frostfang (eski adı Gece Kasabası) — tarayıcı prototipi (kural testi). Odalar bellekte tutulur.
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { DATA } from './store.js';

const R = {
  koylu:     { ad: 'Köylü', takim: 'kasaba', yazi: 'Özel gücün yok. Konuş, şüphelen, doğru kişiyi oyla.' },
  komiser:   { ad: 'Komiser', takim: 'kasaba', gece: 'sorgula', yazi: 'Her gece birini sorgula: iyi mi kötü mü öğren.' },
  vekil:     { ad: 'Vekil', takim: 'kasaba', yazi: 'Komiser ölürse onun yerine geçersin.' },
  dedektif:  { ad: 'Dedektif', takim: 'kasaba', gece: 'dedektif', yazi: 'Her gece birini incele: iki rol adı görürsün, biri gerçek.' },
  alim:      { ad: 'Âlim', takim: 'kasaba', gece: 'izle', yazi: 'Her gece birini izle: o gece kimin evine gittiğini öğren.' },
  doktor:    { ad: 'Doktor', takim: 'kasaba', gece: 'iyilestir', yazi: 'Her gece birini ölümden koru. Kendini yalnızca bir kez koruyabilirsin.' },
  koruma:    { ad: 'Koruma', takim: 'kasaba', gece: 'koru', yazi: 'Birinin kapısında bekle. Ona saldıranı öldürürsün, sen de ölürsün.' },
  gazi:      { ad: 'Gazi', takim: 'kasaba', gece: 'nobet', yazi: '3 kez nöbete geçebilirsin (kendini seç). Nöbetteyken evine gelen herkesi vurursun.' },
  okcu:      { ad: 'Okçu', takim: 'kasaba', gece: 'ok', yazi: 'Tek bir okun var. Kasabalıyı vurursan sen de ölürsün.' },
  baltali:   { ad: 'Baltalı', takim: 'kasaba', yazi: 'Evine gelen kötü rol ölür. İyilere dokunmazsın.' },
  medyum:    { ad: 'Medyum', takim: 'kasaba', yazi: 'Gece ölülerin sohbetini okur ve onlara yazabilirsin.' },
  baskan:    { ad: 'Başkan', takim: 'kasaba', yazi: 'Gündüz kimliğini açıklayabilirsin. Açıkladıktan sonra oyun 3 sayılır.' },
  siyasetci: { ad: 'Siyasetçi', takim: 'kasaba', yazi: 'Kasabadansın ama Komiser sorgularsa kötü görünürsün.' },
  kindar:    { ad: 'Kindar', takim: 'kasaba', yazi: 'Gündüz bir intikam hedefi seç. Asılırsan onu da yanında götürürsün.' },
  iyimser:   { ad: 'İyimser', takim: 'kasaba', yazi: 'Oyunda bir kez, gündüz birini koruma altına al: asılırsa ip kopar.' },
  drakula:   { ad: 'Drakula', takim: 'vampir', gece: 'isir', yazi: 'Vampirlerin lideri. Her gece bir kurban seç. Komiser\'e iyi görünürsün.' },
  vampir:    { ad: 'Vampir', takim: 'vampir', gece: 'isir', yazi: 'Drakula\'ya kurban öner. Drakula ölürse yerine geçersin.' },
  cadi:      { ad: 'Cadı', takim: 'vampir', gece: 'buyu', yazi: 'Her gece iki kişi seç: ilkinin gece hedefi ikinciye döner.' },
  santajci:  { ad: 'Şantajcı', takim: 'vampir', gece: 'sustur', yazi: 'Her gece birini seç: ertesi gün konuşamaz.' },
  aklayici:  { ad: 'Aklayıcı', takim: 'vampir', gece: 'akla', yazi: 'Her gece bir vampiri seç: o gece Komiser\'e temiz görünür.' },
  tetikci:   { ad: 'Tetikçi', takim: 'vampir', gece: 'isir', yazi: 'Drakula seçim yapmazsa kurbanı sen belirlersin. Komiser\'e iyi görünürsün.' },
  serikatil: { ad: 'Seri Katil', takim: 'tarafsiz', gece: 'oldur', yazi: 'Her gece birini öldür. Gece ölmezsin. Son kalan sen olursan kazanırsın.' },
  kurtadam:  { ad: 'Kurt Adam', takim: 'tarafsiz', gece: 'oldur', yazi: 'Çift gecelerde (2, 4, 6…) birini öldürürsün. Son kalan sen olursan kazanırsın.' },
  cellat:    { ad: 'Cellat', takim: 'tarafsiz', yazi: 'Hedefin oylamayla asılırsa kazanırsın. Hedef gece ölürse Soytarı olursun.' },
  soytari:   { ad: 'Soytarı', takim: 'tarafsiz', yazi: 'Oylamayla asılırsan kazanırsın.' },
  unutkan:   { ad: 'Unutkan', takim: 'tarafsiz', gece: 'hatirla', yazi: 'Bir gece ölü birini seç: onun rolünü ve takımını alırsın.' },
};
export const ROLLER = R;
const KOTU = (p, st) => {
  if (st.aklanan.has(p.id)) return false;
  if (p.rol === 'siyasetci') return true;
  if (['drakula', 'tetikci'].includes(p.rol)) return false;
  return R[p.rol].takim !== 'kasaba';
};

const PAKET = {
  6: ['koylu', 'komiser', 'doktor', 'koruma', 'drakula', 'soytari'],
  7: ['koylu', 'komiser', 'doktor', 'koruma', 'okcu', 'drakula', 'soytari'],
  8: ['koylu', 'komiser', 'doktor', 'dedektif', 'okcu', 'drakula', 'vampir', 'cellat'],
  9: ['koylu', 'koylu', 'komiser', 'doktor', 'dedektif', 'okcu', 'drakula', 'vampir', 'cellat'],
  10: ['koylu', 'koylu', 'komiser', 'vekil', 'doktor', 'gazi', 'medyum', 'drakula', 'vampir', 'serikatil'],
  11: ['koylu', 'koylu', 'komiser', 'vekil', 'doktor', 'gazi', 'medyum', 'drakula', 'vampir', 'santajci', 'serikatil'],
  12: ['koylu', 'koylu', 'komiser', 'vekil', 'doktor', 'gazi', 'medyum', 'drakula', 'vampir', 'santajci', 'serikatil', 'unutkan'],
  13: ['koylu', 'komiser', 'vekil', 'doktor', 'koruma', 'alim', 'baskan', 'baltali', 'drakula', 'vampir', 'santajci', 'serikatil', 'soytari'],
  14: ['koylu', 'komiser', 'vekil', 'doktor', 'koruma', 'dedektif', 'baskan', 'kindar', 'drakula', 'vampir', 'cadi', 'aklayici', 'kurtadam', 'soytari'],
  15: ['koylu', 'koylu', 'komiser', 'vekil', 'doktor', 'koruma', 'baskan', 'dedektif', 'kindar', 'drakula', 'vampir', 'cadi', 'aklayici', 'kurtadam', 'soytari'],
};
const paketFor = (n) => {
  if (n < 6) return [...['komiser', 'doktor', 'drakula', 'koylu', 'soytari'].slice(0, n)];
  if (PAKET[n]) return [...PAKET[n]];
  const p = [...PAKET[15]]; while (p.length < n) p.unshift(['koylu', 'iyimser', 'siyasetci', 'tetikci', 'alim'][p.length % 5]); return p;
};
const SURE = { gece: 45, sabah: 8, gunduz: 90, oylama: 30, sonuc: 10 };
const HIZ = Number(process.env.GK_HIZ) || 1; // test için aşamaları hızlandırır
const sure = (r, f) => ((r.ayar?.sure?.[f]) || SURE[f]) / HIZ;

const rooms = new Map();
// Kış sezonu: oyun İsviçre Alpleri'nde, St. Moritz çevresindeki uydurma mezralarda geçer
const BOLGE = ['St. Moritz · Engadin Vadisi', 'St. Moritz · Göl kıyısı', 'St. Moritz · Corviglia yamacı', 'St. Moritz · Suvretta', 'St. Moritz · Champfèr yolu', 'St. Moritz · Bernina geçidi'];
const K1 = ['Pra', 'Val', 'Crast', 'Muot', 'Chant', 'Plaun', 'Sur', 'Fop', 'Alp', 'Bel', 'Sass', 'Fuorn', 'Lej', 'Piz', 'Tschierv', 'Cresta', 'Stuva', 'Mott', 'Clüs', 'Gonda'];
const K2 = ['della', 'arsa', 'gera', 'ins', 'alva', 'ura', 'ezza', 'ün', 'ella', 'ina', 'ora', 'ellas', 'ota', 'uns', 'ivo', 'alta'];
const koyUret = () => ({ il: BOLGE[crypto.randomInt(BOLGE.length)], ad: K1[crypto.randomInt(K1.length)] + K2[crypto.randomInt(K2.length)], tohum: crypto.randomInt(1e9) });
const RENK = { cati: ['#a8423a','#4f6d8f','#3f7a4e','#8a5a2b','#6b4c8a','#2f3a4a','#b8862f','#7a2f4f'], duvar: ['#e8d8b8','#c9b08a','#d9c6c0','#b7c4b0','#a99c8c','#e6e0d0'], kisi: ['#e07a5f','#3d85c6','#81b29a','#f2cc8f','#b56576','#6d597a','#e9c46a','#2a9d8f','#f4a261','#8ab17d','#c77dff','#ff8fab','#90be6d','#4cc9f0','#f9844a'] };
// ---- kostüm kataloğu ve sezon kartı ----
const KOS = {
  sapka: ['yok', 'bere', 'ponpon', 'kulaklik', 'kasket', 'hasir', 'yazma', 'silindir', 'kovboy', 'tac'],
  // eksantrik yüz ve beden seçenekleri (hepsi ücretsiz)
  pet: ['yok', 'kedi', 'bernard', 'tilki', 'penguen', 'dagkecisi', 'marmot', 'baykus'],
  beden: ['normal', 'uzun', 'tombul', 'minik'], kafa: ['yuvarlak', 'yumurta', 'kare', 'armut'], goz: ['nokta', 'buyuk', 'yarim', 'sasi', 'farkli'],
  burun: ['dugme', 'patates', 'sivri', 'kanca'], biyik: ['yok', 'burma', 'pala', 'kalem'], yanak: ['pembe', 'cil', 'yok'],
  renk: ['#c0392b', '#2e86c1', '#27ae60', '#f39c12', '#8e44ad', '#34495e', '#d35400', '#16a085', '#7a2f4f', '#e8c547', '#1b1b1b', '#ecf0f1'],
  sac: ['kisa', 'uzun', 'topuz', 'kel'], sacRenk: ['#2b1d14', '#6b3e1f', '#c9a15b', '#9a9a9a', '#b5412b'], ten: ['#f3d2b3', '#e0b48c', '#c08a5e', '#8d5a3b'],
  evStil: ['kulube', 'tas', 'ahsap'],
  gozluk: ['yok', 'yuvarlak', 'gunes', 'monokl', 'maske'],
  aksesuar: ['yok', 'atki', 'papyon', 'kolye', 'pelerin'],
};
const BEDAVA = new Set(['pet:yok', 'sapka:yok', 'sapka:bere', 'sapka:ponpon', 'evStil:kulube', 'sus:0', 'sus:1', 'sus:2', 'gozluk:yok', 'aksesuar:yok', ...KOS.renk.slice(0, 6).map((c) => 'renk:' + c)]);
// Mağaza: altınla alınır (altın oynayarak kazanılır, gerçek para yok). Kozmetikler sadece görünüş içindir.
const MAGAZA = [
  ['pet:kedi', 150], ['pet:tilki', 350], ['pet:penguen', 400], ['pet:bernard', 500], ['pet:dagkecisi', 600],
  ['gozluk:yuvarlak', 120], ['gozluk:gunes', 180], ['gozluk:monokl', 260], ['gozluk:maske', 400],
  ['aksesuar:atki', 120], ['aksesuar:papyon', 160], ['aksesuar:kolye', 240], ['aksesuar:pelerin', 450],
  ['sapka:kulaklik', 140], ['sapka:kasket', 150], ['sapka:hasir', 180], ['sapka:yazma', 180], ['sapka:silindir', 320], ['sapka:kovboy', 320], ['sapka:tac', 800],
  ...KOS.renk.slice(6).map((c, i) => ['renk:' + c, 100 + i * 20]),
  ['sus:3', 150], ['sus:4', 200], ['sus:5', 200], ['evStil:ahsap', 300], ['evStil:tas', 450],
].map(([k, fiyat]) => ({ k, fiyat }));
const GOREV_ODUL = [{ k: 'pet:marmot', gorev: 8 }, { k: 'pet:baykus', gorev: 20 }]; // görev tamamladıkça kendiliğinden açılır
const YOL = ['sapka:kasket', 'renk:' + KOS.renk[6], 'sus:3', 'sapka:hasir', 'renk:' + KOS.renk[7], 'evStil:ahsap', 'sapka:yazma', 'sus:4', 'renk:' + KOS.renk[8],
  'sapka:silindir', 'renk:' + KOS.renk[9], 'sus:5', 'evStil:tas', 'renk:' + KOS.renk[10], 'sapka:kovboy', 'renk:' + KOS.renk[11], 'sapka:tac'];
const SEVIYE_XP = 500;
const GOREV_HAVUZ = [
  { id: 'oyna', ad: '5 oyun oyna', hedef: 5 }, { id: 'kazan', ad: '3 oyun kazan', hedef: 3 }, { id: 'isir', ad: 'Vampir olarak 2 kişi ısır', hedef: 2 },
  { id: 'kurtar', ad: 'Doktor ya da Koruma olarak 1 kişiyi kurtar', hedef: 1 }, { id: 'asKotu', ad: 'Oylamada 2 kötünün asılmasına oy ver', hedef: 2 },
  { id: 'hayatta', ad: '3 oyunun sonunda hayatta kal', hedef: 3 }, { id: 'sorgu', ad: 'Komiser olarak 2 kötü bul', hedef: 2 }, { id: 'katil', ad: 'Seri Katil ya da Kurt Adam olarak 2 kişi öldür', hedef: 2 },
];
const GUNLUK_HAVUZ = [
  { id: 'g_oyna', ad: '3 maç tamamla', hedef: 3 }, { id: 'g_kazan', ad: '1 maç kazan', hedef: 1 }, { id: 'g_oy', ad: '5 kez oy kullan', hedef: 5 },
  { id: 'g_rol', ad: '2 farklı rol oyna', hedef: 2 }, { id: 'g_hayatta', ad: 'Bir maçın sonunda hayatta kal', hedef: 1 }, { id: 'g_yaz', ad: 'Gündüz 10 mesaj yaz', hedef: 10 },
];
const BASARIM = {
  ilk: { ad: 'İlk adım', yazi: 'İlk maçını tamamla' }, zafer: { ad: 'İlk zafer', yazi: 'Bir maç kazan' }, on: { ad: 'Müdavim', yazi: '10 maç oyna' }, elli: { ad: 'Kasabanın demirbaşı', yazi: '50 maç oyna' },
  vampir: { ad: 'Gecenin efendisi', yazi: 'Vampir takımıyla kazan' }, soytari: { ad: 'Son gülen', yazi: 'Soytarı olarak asıl' }, hayatta5: { ad: 'Ölümsüz', yazi: '5 maçın sonunda hayatta kal' },
  koleksiyon: { ad: 'Koleksiyoncu', yazi: 'Mağazadan 5 eşya al' }, sv5: { ad: 'Tecrübeli', yazi: 'Seviye 5\'e ulaş' }, dost: { ad: 'Kalabalık sofra', yazi: '3 arkadaş edin' },
};
const hafta = () => { const d = new Date(); const t = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()); return Math.floor((t / 864e5 + 3) / 7); };
const gun = () => Math.floor((Date.now() + 3 * 3600e3) / 864e5);
const secHavuz = (havuz, tohum, n) => { const r = []; let x = tohum * 2654435761 >>> 0; const pool = [...havuz]; while (r.length < n && pool.length) { x = (x * 1103515245 + 12345) >>> 0; r.push(...pool.splice(x % pool.length, 1)); } return r; };
const haftaGorev = (h) => secHavuz(GOREV_HAVUZ, h, 4);
const gunGorev = (g) => secHavuz(GUNLUK_HAVUZ, g, 3);
const PFILE = path.join(DATA, 'gece_profil.json');
const profiller = new Map(Object.entries((() => { try { return JSON.parse(fs.readFileSync(PFILE, 'utf8')); } catch { return {}; } })()));
let kayitT = null;
const kaydet = () => { clearTimeout(kayitT); kayitT = setTimeout(() => { try { fs.mkdirSync(DATA, { recursive: true }); const tmp = PFILE + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(Object.fromEntries(profiller))); fs.renameSync(tmp, PFILE); } catch {} }, 2000); };
const kodlar = new Map(); // arkadaş kodu -> profil id
const yeniKod = () => { let c; do c = Array.from({ length: 6 }, () => 'ABCDEFGHJKLMNPRSTUVYZ23456789'[crypto.randomInt(29)]).join(''); while (kodlar.has(c)); return c; };
function profil(id) {
  id = String(id || '').replace(/[^\w-]/g, '').slice(0, 40); if (!id) return null;
  let pr = profiller.get(id); if (!pr) { pr = { xp: 0, hafta: 0, ilerleme: {}, tamam: [], kostum: null, ev: null }; profiller.set(id, pr); }
  // eski kayıtları tamamla
  pr.id = id; pr.ad ||= ''; pr.altin ??= 150; pr.envanter ||= []; pr.basarim ||= []; pr.arkadas ||= []; pr.istek ||= []; pr.davet ||= [];
  pr.istat ||= { oyun: 0, galibiyet: 0, maglubiyet: 0, hayatta: 0, roller: {}, oy: 0, sure: 0 };
  if (!pr.kod) pr.kod = yeniKod(); kodlar.set(pr.kod, id);
  if (pr.hafta !== hafta()) { pr.hafta = hafta(); pr.ilerleme = {}; pr.tamam = []; }
  if (!pr.gunluk || pr.gunluk.gun !== gun()) pr.gunluk = { gun: gun(), ilerleme: {}, tamam: [], roller: [] };
  return pr;
}
for (const id of profiller.keys()) profil(id);
const seviye = (pr) => 1 + Math.floor((pr?.xp || 0) / SEVIYE_XP);
const acik = (pr) => new Set([...BEDAVA, ...YOL.slice(0, Math.min(YOL.length, seviye(pr) - 1)), ...(pr?.envanter || []), ...GOREV_ODUL.filter((g) => (pr?.gorevSay || 0) >= g.gorev).map((g) => g.k)]);
function xpVer(p, xp, altin = 0) { const pr = p.prof; if (!pr) return; const once = seviye(pr); pr.xp += xp; pr.altin += altin; if (p.kazanc) { p.kazanc.xp += xp; p.kazanc.altin += altin; }
  if (seviye(pr) > once) { const yeni = YOL[seviye(pr) - 2]; priv(p, `Seviye ${seviye(pr)}!${yeni ? ' Yeni ödül açıldı: ' + odulAd(yeni) : ''}`); if (seviye(pr) >= 5) basarim(p, 'sv5'); } kaydet(); }
function basarim(p, id) { const pr = p.prof; if (!pr || pr.basarim.includes(id) || !BASARIM[id]) return; pr.basarim.push(id); p.kazanc?.basarim.push(BASARIM[id].ad); priv(p, `🏆 Başarım: ${BASARIM[id].ad} (+200 XP, +50 altın)`); xpVer(p, 200, 50); }
function gorevBitti(p) { const pr = p.prof; const once = pr.gorevSay || 0; pr.gorevSay = once + 1; for (const g of GOREV_ODUL) if (once < g.gorev && pr.gorevSay >= g.gorev) priv(p, `🐾 Yeni dostun var: ${odulAd(g.k)}! Mağazadan kuşanabilirsin.`); }
function track(r, p, id, n = 1) {
  const pr = p.prof; if (!pr) return;
  const hg = haftaGorev(pr.hafta).find((g) => g.id === id);
  if (hg && !pr.tamam.includes(id)) { pr.ilerleme[id] = (pr.ilerleme[id] || 0) + n; if (pr.ilerleme[id] >= hg.hedef) { pr.tamam.push(id); gorevBitti(p); priv(p, `Haftalık görev tamam: ${hg.ad} (+300 XP, +60 altın)`); xpVer(p, 300, 60); } }
  const gg = gunGorev(pr.gunluk.gun).find((g) => g.id === id);
  if (gg && !pr.gunluk.tamam.includes(id)) { pr.gunluk.ilerleme[id] = (pr.gunluk.ilerleme[id] || 0) + n; if (pr.gunluk.ilerleme[id] >= gg.hedef) { pr.gunluk.tamam.push(id); gorevBitti(p); priv(p, `Günlük görev tamam: ${gg.ad} (+150 XP, +40 altın)`); xpVer(p, 150, 40); } }
  kaydet();
}
function odulAd(k) { if (!k) return ''; const [t, v] = k.split(':'); return t === 'renk' ? 'Kıyafet rengi' : t === 'sapka' ? ({ kulaklik: 'Kulaklık', ponpon: 'Ponponlu bere', kasket: 'Kasket', hasir: 'Hasır şapka', yazma: 'Yazma', silindir: 'Silindir şapka', kovboy: 'Kovboy şapkası', tac: 'Taç' }[v] || v) : t === 'sus' ? ['', '', '', 'Kulübe feneri', 'Tüten baca', 'Çit'][+v] : t === 'evStil' ? ({ ahsap: 'Ahşap ev', tas: 'Taş ev' }[v]) : t === 'pet' ? ({ kedi: 'Kedi', bernard: 'St. Bernard yavrusu', tilki: 'Kar tilkisi', penguen: 'Penguen', dagkecisi: 'Dağ keçisi yavrusu', marmot: 'Alp marmotu', baykus: 'Kar baykuşu' }[v]) : t === 'gozluk' ? ({ yuvarlak: 'Yuvarlak gözlük', gunes: 'Güneş gözlüğü', monokl: 'Monokl', maske: 'Balo maskesi' }[v]) : t === 'aksesuar' ? ({ atki: 'Atkı', papyon: 'Papyon', kolye: 'Diş kolye', pelerin: 'Pelerin' }[v]) : k; }
const kostumVarsayilan = (i) => ({ beden: KOS.beden[i % 4], kafa: KOS.kafa[(i * 3) % 4], goz: KOS.goz[(i * 2) % 5], burun: KOS.burun[(i + 1) % 4], biyik: i % 3 === 1 ? KOS.biyik[1 + (i % 3)] : 'yok', yanak: KOS.yanak[i % 3], sapka: ['ponpon', 'yok', 'bere'][i % 3], ust: KOS.renk[i % 6], alt: KOS.renk[(i + 3) % 6], sac: KOS.sac[i % 3], sacRenk: KOS.sacRenk[i % 5], ten: KOS.ten[i % 4], gozluk: 'yok', aksesuar: 'yok', pet: 'yok' });
const AYAR_VARSAYILAN = () => ({ sure: { gece: 45, gunduz: 90, oylama: 30 }, maks: 15, sifre: '', herkeseAcik: true, rolAcik: true, oluSohbet: true, gizliOy: false });
const evVarsayilan = (i) => ({ cati: RENK.cati[i % 8], duvar: RENK.duvar[i % 6], kapi: i % 3, sus: i % 3, stil: 'kulube' });
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = crypto.randomInt(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const code = () => { let c; do c = Array.from({ length: 4 }, () => 'ABCDEFGHJKLMNPRSTUVYZ'[crypto.randomInt(21)]).join(''); while (rooms.has(c)); return c; };
const tok = () => crypto.randomBytes(12).toString('hex');

function newRoom(hostName) {
  const r = { code: code(), koy: koyUret(), players: [], faz: 'lobi', gun: 0, bitis: 0, log: [], sohbet: [], olusohbet: [], vampsohbet: [], subs: new Set(), at: Date.now(), kazananlar: [], ozelRoller: null, timer: null, ayar: AYAR_VARSAYILAN() };
  rooms.set(r.code, r); return r;
}
function addPlayer(r, ad, profilId, bot = false) {
  const prId = String(profilId || '').replace(/[^\w-]/g, '').slice(0, 40);
  if (prId) { const eski = r.players.find((x) => x.prof?.id === prId && !x.ayrildi); if (eski) return eski; } // aynı profil geri dönerse koltuğuna otursun (yeniden bağlanma)
  if (r.faz !== 'lobi') throw new Error('Oyun başladı, katılamazsın');
  if (r.players.length >= r.ayar.maks) throw new Error(`Oda dolu (${r.ayar.maks})`);
  ad = (String(ad || '').trim().replace(/[<>]/g, '').slice(0, 16)) || 'Oyuncu';
  if (r.players.some((p) => p.ad.toLowerCase() === ad.toLowerCase())) ad += ' ' + (r.players.length + 1);
  const p = { id: tok().slice(0, 8), token: tok(), ad, host: !r.players.length, canli: true, rol: null, hedef: null, hedef2: null, oy: null, ozel: [], mesajlar: [], ev: evVarsayilan(r.players.length), kostum: kostumVarsayilan(r.players.length), hazir: false, bot };
  const h = r.players.find((x) => x.host); if (h && h.bot && !p.bot) { h.host = false; p.host = true; }
  p.prof = profil(profilId); if (p.prof?.kostum) p.kostum = { ...p.kostum, ...p.prof.kostum }; if (p.prof?.ev) p.ev = { ...p.ev, ...p.prof.ev };
  if (p.prof) p.prof.ad = ad;
  r.players.push(p); push(r); return p;
}
// Hızlı oyun: herkese açık, şifresiz, yer olan bir lobi bul; yoksa yeni aç
function hizliOda() {
  const uygun = [...rooms.values()].filter((r) => r.faz === 'lobi' && r.ayar.herkeseAcik && !r.ayar.sifre && r.players.length < r.ayar.maks && r.players.some((p) => !p.bot) && !r.geriSayim)
    .sort((a, b) => b.players.length - a.players.length);
  return uygun[0] || newRoom();
}
const alive = (r) => r.players.filter((p) => p.canli);
const byId = (r, id) => r.players.find((p) => p.id === id);
const say = (r, txt) => { r.log.push({ gun: r.gun, faz: r.faz, txt }); };
const priv = (p, txt) => p.ozel.push(txt);

function start(r) {
  if (r.players.length < 4) throw new Error('En az 4 oyuncu lazım');
  const roller = shuffle(r.ozelRoller && r.ozelRoller.length === r.players.length ? [...r.ozelRoller] : paketFor(r.players.length));
  r.players.forEach((p, i) => Object.assign(p, { rol: roller[i], ilkRol: roller[i], canli: true, asildi: false, kazandi: false, olumGun: 0, ozel: [], nobet: 3, ok: 1, kendiIyi: 1, iyimserHak: 1, acik: false, sustur: false, intikam: null, korunan: null }));
  const c = r.players.find((p) => p.rol === 'cellat');
  if (c) { const t = shuffle(r.players.filter((p) => R[p.rol].takim === 'kasaba' && p.id !== c.id))[0]; c.cellatHedef = t?.id; if (t) priv(c, `Hedefin: ${t.ad}. Onu astırmaya çalış.`); }
  const vamps = r.players.filter((p) => R[p.rol].takim === 'vampir');
  for (const v of vamps) priv(v, 'Vampir takımın: ' + vamps.map((x) => `${x.ad} (${R[x.rol].ad})`).join(', '));
  for (const p of r.players) { p.kazanc = { xp: 0, altin: 0, basarim: [] }; p.oySay = 0; p.mesajSay = 0; if (p.prof && !p.prof.gunluk.roller.includes(p.rol)) { p.prof.gunluk.roller.push(p.rol); track(r, p, 'g_rol'); } }
  r.gun = 1; r.kazananIds = []; r.geriSayim = 0; r.log = []; r.sohbet = []; r.olusohbet = []; r.vampsohbet = []; r.kazananlar = []; r.basladi = Date.now(); r.oylar = []; r.idam = null;
  say(r, `Oyun başladı. ${r.players.length} oyuncu. İlk gece çöküyor…`);
  phase(r, 'gece');
}

const BOT_AD = ['Hüsnü', 'Naciye', 'Rıza', 'Gülizar', 'Cafer', 'Şerife', 'Lütfü', 'Hatice', 'Remzi', 'Saniye', 'Tayfur', 'Nebahat', 'Sabri', 'Zübeyde'];
const BOT_SOZ = ['Ben dün gece hiçbir şey görmedim valla.', 'Bence sessiz duranlardan şüphelenelim.', 'Ben köylüyüm, bana dokunmayın.', 'Dün gece bir ses duydum…', 'Acele oy vermeyelim.', 'Biri yalan söylüyor ama kim?', 'Bu köyde kimseye güven olmaz.'];
function addBot(r) {
  const kul = new Set(r.players.map((p) => p.ad.replace(/ 🤖.*$/, ''))); const ad = BOT_AD.find((a) => !kul.has(a)) || 'Bot ' + (r.players.length + 1);
  const p = addPlayer(r, ad + ' 🤖', null, true); p.hazir = true;
  p.kostum = { ...p.kostum, beden: KOS.beden[crypto.randomInt(4)], kafa: KOS.kafa[crypto.randomInt(4)], goz: KOS.goz[crypto.randomInt(5)], burun: KOS.burun[crypto.randomInt(4)], biyik: KOS.biyik[crypto.randomInt(4)], yanak: KOS.yanak[crypto.randomInt(3)], sapka: ['yok', 'bere', 'ponpon'][crypto.randomInt(3)], ust: KOS.renk[crypto.randomInt(6)], alt: KOS.renk[crypto.randomInt(6)], sac: KOS.sac[crypto.randomInt(4)], sacRenk: KOS.sacRenk[crypto.randomInt(5)], ten: KOS.ten[crypto.randomInt(4)] };
  p.ev = { ...p.ev, cati: RENK.cati[crypto.randomInt(8)], duvar: RENK.duvar[crypto.randomInt(6)], kapi: crypto.randomInt(3), sus: crypto.randomInt(3) };
  hazirKontrol(r); return p;
}
function botlar(r, f) {
  const sec = (a) => a[crypto.randomInt(a.length)];
  for (const b of r.players.filter((p) => p.bot && p.canli)) {
    const ms = sure(r, f) * 1000, gecik = ms * .12 + crypto.randomInt(Math.max(1, Math.floor(ms * .7)));
    setTimeout(() => {
      if (r.faz !== f || !b.canli) return;
      try {
        if (f === 'gece') { const g = R[b.rol].gece; if (!g) return;
          let ad = g === 'hatirla' ? r.players.filter((p) => !p.canli) : g === 'nobet' ? (crypto.randomInt(3) === 0 ? [b] : []) : alive(r).filter((p) => p !== b && !(g === 'isir' && R[p.rol].takim === 'vampir'));
          if (g === 'ok' && (b.ok <= 0 || crypto.randomInt(3))) return; if (!ad.length) return; b.hedef = sec(ad).id; if (g === 'buyu') b.hedef2 = sec(alive(r)).id; push(r); }
        else if (f === 'oylama') { const ad = alive(r).filter((p) => p !== b && !(R[b.rol].takim === 'vampir' && R[p.rol].takim === 'vampir')); b.oy = crypto.randomInt(5) === 0 || !ad.length ? 'pas' : sec(ad).id; push(r); }
        else if (f === 'gunduz' && !b.sustur && crypto.randomInt(2) === 0) { r.sohbet.push({ ad: b.ad, txt: sec(BOT_SOZ) }); push(r); }
      } catch {}
    }, gecik);
  }
}
function phase(r, f) {
  clearTimeout(r.timer);
  r.faz = f; r.bitis = Date.now() + sure(r, f) * 1000;
  if (f === 'gece') for (const p of r.players) { p.hedef = null; p.hedef2 = null; }
  if (f === 'oylama') for (const p of r.players) p.oy = null;
  r.timer = setTimeout(() => next(r), sure(r, f) * 1000);
  botlar(r, f);
  push(r);
}
function next(r) {
  if (r.faz === 'gece') { resolveNight(r); if (!checkWin(r)) phase(r, 'sabah'); }
  else if (r.faz === 'sabah') { for (const p of r.players) p.sustur = p.susturYarin || false, p.susturYarin = false; phase(r, 'gunduz'); }
  else if (r.faz === 'gunduz') phase(r, 'oylama');
  else if (r.faz === 'oylama') { resolveVote(r); if (!checkWin(r)) phase(r, 'sonuc'); }
  else if (r.faz === 'sonuc') { r.gun++; say(r, `${r.gun}. gece başlıyor.`); phase(r, 'gece'); }
}

const olumTuru = (s) => /asıldı/.test(s) ? 'idam' : /ısırıldı/.test(s) ? 'vampir' : /parçalandı/.test(s) ? 'kurt' : /Seri Katil/.test(s) ? 'katil' : /okla/.test(s) ? 'ok' : /Gazi/.test(s) ? 'gazi' : /balta/i.test(s) ? 'balta' : /terk/.test(s) ? 'terk' : 'diger';
function kill(r, p, sebep) { if (!p.canli) return; p.canli = false; p.olumGun = r.gun; p.olumTur = olumTuru(sebep); p.olumSebep = sebep.replace(/ \(.*\)$/, ''); say(r, `${p.ad} ${sebep}.${r.ayar.rolAcik ? ` Rolü: ${R[p.rol].ad}.` : ''}`); priv(p, 'Öldün. Artık izleyicisin: herkesin rolünü görürsün ama yaşayanlarla konuşamazsın.'); promote(r); }
function promote(r) {
  const kom = r.players.find((p) => p.rol === 'komiser' && p.canli);
  if (!kom) for (const v of r.players) if (v.rol === 'vekil' && v.canli) { v.rol = 'komiser'; priv(v, 'Komiser öldü. Artık Komiser sensin.'); break; }
  const dr = r.players.find((p) => p.rol === 'drakula' && p.canli);
  if (!dr) for (const v of r.players) if ((v.rol === 'vampir' || v.rol === 'tetikci') && v.canli) { v.rol = 'drakula'; priv(v, 'Drakula öldü. Artık Drakula sensin.'); break; }
  for (const c of r.players) if (c.rol === 'cellat' && c.canli) { const t = byId(r, c.cellatHedef); if (t && !t.canli && !t.asildi) { c.rol = 'soytari'; priv(c, 'Hedefin gece öldü. Artık Soytarı\'sın: asılırsan kazanırsın.'); } }
}

function resolveNight(r) {
  const st = { aklanan: new Set(), ziyaret: new Map() };
  const L = alive(r);
  // 1. Cadı: hedef değiştir
  for (const c of L.filter((p) => p.rol === 'cadi' && p.hedef && p.hedef2)) { const a = byId(r, c.hedef); if (a && a.canli && a.hedef) { a.hedef = c.hedef2; priv(a, 'Bu gece bir büyü hedefini değiştirdi…'); } }
  // Vampir kurbanı: Drakula > Tetikçi > Vampir oyu
  const vampOy = {}; let vampKurban = null;
  const dr = L.find((p) => p.rol === 'drakula' && p.hedef); if (dr) vampKurban = dr.hedef;
  if (!vampKurban) { const t = L.find((p) => p.rol === 'tetikci' && p.hedef); if (t) vampKurban = t.hedef; }
  if (!vampKurban) { for (const v of L.filter((p) => p.rol === 'vampir' && p.hedef)) vampOy[v.hedef] = (vampOy[v.hedef] || 0) + 1; vampKurban = Object.entries(vampOy).sort((a, b) => b[1] - a[1])[0]?.[0] || null; }
  const vampSaldiran = dr && dr.hedef ? dr : L.find((p) => ['tetikci', 'vampir'].includes(p.rol) && p.hedef === vampKurban);
  // ziyaretler
  for (const p of L) if (p.hedef && R[p.rol].gece && !['nobet', 'hatirla'].includes(R[p.rol].gece)) { if (['isir'].includes(R[p.rol].gece) && p !== vampSaldiran) continue; if (!st.ziyaret.has(p.hedef)) st.ziyaret.set(p.hedef, []); st.ziyaret.get(p.hedef).push(p); }
  // Şantajcı, Aklayıcı
  for (const s of L.filter((p) => p.rol === 'santajci' && p.hedef)) { const t = byId(r, s.hedef); if (t) { t.susturYarin = true; priv(t, 'Biri seni tehdit etti. Yarın konuşamayacaksın.'); } }
  for (const a of L.filter((p) => p.rol === 'aklayici' && p.hedef)) st.aklanan.add(a.hedef);
  // Korumalar
  const iyi = new Set(), koruyan = new Map();
  for (const d of L.filter((p) => p.rol === 'doktor' && p.hedef)) { if (d.hedef === d.id) { if (d.kendiIyi > 0) { d.kendiIyi--; iyi.add(d.id); } } else iyi.add(d.hedef); }
  for (const k of L.filter((p) => p.rol === 'koruma' && p.hedef && p.hedef !== p.id)) koruyan.set(k.hedef, k);
  const olecek = new Map(); // id -> sebep
  // Gazi nöbet
  for (const g of L.filter((p) => p.rol === 'gazi' && p.hedef === p.id && p.nobet > 0)) { g.nobet--; priv(g, `Nöbettesin (kalan ${g.nobet}).`); for (const v of st.ziyaret.get(g.id) || []) olecek.set(v.id, 'Gazi\'nin evinde vuruldu'); g.nobette = true; }
  // Baltalı
  for (const b of L.filter((p) => p.rol === 'baltali')) for (const v of st.ziyaret.get(b.id) || []) if (R[v.rol].takim !== 'kasaba') olecek.set(v.id, 'Baltalı\'nın evinde baltayı yedi');
  // Saldırılar
  const saldirilar = [];
  if (vampKurban && vampSaldiran && !olecek.has(vampSaldiran.id)) saldirilar.push({ kim: vampSaldiran, hedef: vampKurban, sebep: 'vampirler tarafından ısırıldı' });
  for (const s of L.filter((p) => p.rol === 'serikatil' && p.hedef && !olecek.has(p.id))) saldirilar.push({ kim: s, hedef: s.hedef, sebep: 'Seri Katil tarafından öldürüldü' });
  for (const k of L.filter((p) => p.rol === 'kurtadam' && p.hedef && r.gun % 2 === 0 && !olecek.has(p.id))) saldirilar.push({ kim: k, hedef: k.hedef, sebep: 'Kurt Adam tarafından parçalandı' });
  for (const o of L.filter((p) => p.rol === 'okcu' && p.hedef && p.ok > 0 && !olecek.has(p.id))) { o.ok--; saldirilar.push({ kim: o, hedef: o.hedef, sebep: 'bir okla vuruldu', okcu: true }); }
  for (const s of saldirilar) {
    const t = byId(r, s.hedef); if (!t || !t.canli) continue;
    if (t.rol === 'serikatil' && !s.okcu) { priv(s.kim, 'Hedefin saldırına karşı koydu.'); continue; }
    if (t.rol === 'gazi' && t.nobette) { continue; }
    const k = koruyan.get(t.id);
    if (k && !olecek.has(k.id)) { track(r, k, 'kurtar'); olecek.set(s.kim.id, 'Koruma ile çatışmada öldü'); olecek.set(k.id, 'görevi başında öldü'); priv(t, 'Bu gece biri sana saldırdı ama Koruma seni kurtardı.'); continue; }
    if (iyi.has(t.id)) { priv(t, 'Bu gece biri sana saldırdı ama Doktor seni kurtardı.'); for (const d of L.filter((x) => x.rol === 'doktor' && x.hedef === t.id)) track(r, d, 'kurtar'); continue; }
    if (!olecek.has(t.id)) { olecek.set(t.id, s.sebep); if (R[s.kim.rol].takim === 'vampir') track(r, s.kim, 'isir'); if (['serikatil', 'kurtadam'].includes(s.kim.rol)) track(r, s.kim, 'katil'); }
    if (s.okcu && R[t.rol].takim === 'kasaba') olecek.set(s.kim.id, 'masum birini vurduğu için vicdanına yenildi');
  }
  // Soruşturmalar (ölse de sonuç gelir)
  for (const c of L.filter((p) => p.rol === 'komiser' && p.hedef)) { const t = byId(r, c.hedef); if (t) priv(c, `${t.ad}: ${KOTU(t, st) ? 'KÖTÜ' : 'iyi görünüyor'}.`); if (KOTU(t, st) && R[t.rol].takim !== 'kasaba') track(r, c, 'sorgu'); }
  for (const d of L.filter((p) => p.rol === 'dedektif' && p.hedef)) { const t = byId(r, d.hedef); if (t) { const sahte = shuffle(Object.keys(R).filter((k) => k !== t.rol))[0]; const iki = shuffle([R[t.rol].ad, R[sahte].ad]); priv(d, `${t.ad}: ${iki[0]} ya da ${iki[1]}.`); } }
  for (const a of L.filter((p) => p.rol === 'alim' && p.hedef)) { const t = byId(r, a.hedef); if (t) { const nereye = t.hedef && t.hedef !== t.id && R[t.rol].gece ? byId(r, t.hedef)?.ad : null; priv(a, nereye ? `${t.ad} bu gece ${nereye} adlı kişinin evine gitti.` : `${t.ad} bu gece evinden çıkmadı.`); } }
  // Unutkan
  for (const u of L.filter((p) => p.rol === 'unutkan' && p.hedef)) { const t = byId(r, u.hedef); if (t && !t.canli) { u.rol = t.rol; priv(u, `Hatırladın! Artık ${R[t.rol].ad} rolündesin.`); if (u.rol === 'cellat') u.rol = 'soytari'; } }
  for (const g of r.players) g.nobette = false;
  // uygula
  if (!olecek.size) say(r, 'Sabah oldu. Bu gece kimse ölmedi.');
  else { say(r, 'Sabah oldu.'); for (const [id, sebep] of olecek) kill(r, byId(r, id), sebep); }
}

function oyAgirlik(p) { return p.rol === 'baskan' && p.acik ? 3 : 1; }
function resolveVote(r) {
  const say_ = {};
  for (const p of alive(r)) if (p.oy && p.oy !== 'pas') { say_[p.oy] = (say_[p.oy] || 0) + oyAgirlik(p); track(r, p, 'g_oy'); if (p.prof) p.prof.istat.oy++; }
  r.sonOylama = { gun: r.gun, oylar: alive(r).map((p) => ({ kim: p.ad, kime: p.oy === 'pas' || !p.oy ? null : byId(r, p.oy)?.ad })), sayim: Object.entries(say_).map(([id, n]) => ({ ad: byId(r, id).ad, n })).sort((a, b) => b.n - a.n), asilan: null };
  const sirali = Object.entries(say_).sort((a, b) => b[1] - a[1]);
  const ozet = sirali.map(([id, n]) => `${byId(r, id).ad}: ${n}`).join(', ') || 'oy yok';
  const canli = alive(r).length;
  if (!sirali.length || (sirali[1] && sirali[1][1] === sirali[0][1]) || sirali[0][1] < Math.ceil(canli / 3)) { say(r, `Oylama (${ozet}): karar çıkmadı, kimse asılmadı.`); return; }
  const t = byId(r, sirali[0][0]);
  const iy = r.players.find((p) => p.rol === 'iyimser' && p.korunan === t.id && p.canli);
  if (iy) { iy.korunan = null; r.idam = { k: crypto.randomUUID(), id: t.id, ad: t.ad, kostum: t.kostum, ipKoptu: true }; say(r, `Oylama (${ozet}): ${t.ad} asılacaktı ama ip koptu! İyimser'in duası tuttu.`); return; }
  t.asildi = true; r.sonOylama.asilan = t.ad;
  r.idam = { k: crypto.randomUUID(), id: t.id, ad: t.ad, kostum: t.kostum, rolAd: r.ayar.rolAcik ? R[t.rol].ad : null, takim: r.ayar.rolAcik ? R[t.rol].takim : null, yazi: r.ayar.rolAcik ? R[t.rol].yazi : null, soytari: t.rol === 'soytari' };
  if (t.rol === 'soytari') basarim(t, 'soytari');
  if (R[t.rol].takim !== 'kasaba' && !['soytari', 'cellat'].includes(t.rol)) for (const v of alive(r)) if (v.oy === t.id) track(r, v, 'asKotu');
  kill(r, t, `oylamayla asıldı (${ozet})`);
  if (t.rol === 'soytari') { r.kazananlar.push(`${t.ad} (Soytarı)`); r.kazananIds.push(t.id); say(r, `${t.ad} kahkahalarla gitti: Soytarı kazandı!`); }
  for (const c of r.players) if (c.rol === 'cellat' && c.cellatHedef === t.id) { r.kazananlar.push(`${c.ad} (Cellat)`); r.kazananIds.push(c.id); say(r, `${c.ad} Cellat'tı ve hedefini astırdı: Cellat kazandı!`); }
  if (t.rol === 'kindar' && t.intikam) { const k = byId(r, t.intikam); if (k && k.canli) kill(r, k, 'Kindar\'ın intikamına kurban gitti'); }
}

function lobiyeDon(r) { clearTimeout(r.timer); r.faz = 'lobi'; r.geriSayim = 0; r.gun = 0; r.sonOylama = null; r.idam = null;
  r.players = r.players.filter((x) => !x.ayrildi && (x.bot || [...r.subs].some((s) => s.pid === x.id)));
  if (!r.players.some((x) => x.host) && r.players[0]) (r.players.find((x) => !x.bot) || r.players[0]).host = true;
  r.players.forEach((x) => { x.canli = true; x.olumTur = x.olumSebep = null; x.rol = null; x.ilkRol = null; x.hazir = !!x.bot; x.ozel = []; x.hedef = x.hedef2 = x.oy = null; });
  if (!r.players.some((x) => !x.bot)) { rooms.delete(r.code); return; } push(r); }
function hazirKontrol(r) {
  clearTimeout(r.timer); r.geriSayim = 0;
  if (r.faz === 'lobi' && r.players.length >= 4 && r.players.some((p) => !p.bot) && r.players.every((p) => p.hazir)) { r.geriSayim = Date.now() + 5000; r.timer = setTimeout(() => { try { start(r); } catch { lobiyeDon(r); } }, 5000); }
  push(r);
}
function checkWin(r) {
  const L = alive(r);
  const vamp = L.filter((p) => R[p.rol].takim === 'vampir').length;
  const katil = L.filter((p) => ['serikatil', 'kurtadam'].includes(p.rol));
  const diger = L.length - vamp;
  let kazanan = null;
  if (!L.length) kazanan = 'Kimse (herkes öldü)';
  else if (katil.length && L.length <= 2 && !vamp) kazanan = `${katil[0].ad} (${R[katil[0].rol].ad})`;
  else if (!vamp && !katil.length) kazanan = 'Kasaba';
  else if (vamp && !katil.length && vamp >= diger) kazanan = 'Vampirler';
  if (!kazanan) return false;
  clearTimeout(r.timer); r.faz = 'bitti';
  const kazananTakim = kazanan === 'Kasaba' ? 'kasaba' : kazanan === 'Vampirler' ? 'vampir' : null;
  const sureSn = Math.round((Date.now() - (r.basladi || Date.now())) / 1000);
  r.sonMac = { kazanan, sure: sureSn, gun: r.gun, ekKazanan: [...r.kazananlar] };
  for (const p of r.players) {
    const kazandi = (kazananTakim && R[p.rol].takim === kazananTakim) || (katil[0] && kazanan.startsWith(katil[0].ad) && p === katil[0]) || r.kazananIds?.includes(p.id);
    p.kazandi = !!kazandi;
    const pr = p.prof;
    if (pr) {
      const st = pr.istat; st.oyun++; st.sure += sureSn; kazandi ? st.galibiyet++ : st.maglubiyet++; if (p.canli) st.hayatta++;
      const ilkRol = p.ilkRol || p.rol; st.roller[ilkRol] = (st.roller[ilkRol] || 0) + 1;
      xpVer(p, 100 + (kazandi ? 100 : 0), 20 + (kazandi ? 25 : 0));
      basarim(p, 'ilk'); if (kazandi) basarim(p, 'zafer'); if (st.oyun >= 10) basarim(p, 'on'); if (st.oyun >= 50) basarim(p, 'elli');
      if (kazandi && R[ilkRol]?.takim === 'vampir') basarim(p, 'vampir'); if (st.hayatta >= 5) basarim(p, 'hayatta5');
    }
    track(r, p, 'oyna'); track(r, p, 'g_oyna'); if (kazandi) { track(r, p, 'kazan'); track(r, p, 'g_kazan'); } if (p.canli) { track(r, p, 'hayatta'); track(r, p, 'g_hayatta'); }
  }
  r.timer = setTimeout(() => lobiyeDon(r), 40000);
  say(r, `Oyun bitti! Kazanan: ${kazanan}${r.kazananlar.length ? ' · Ayrıca: ' + r.kazananlar.join(', ') : ''}`);
  push(r); return true;
}

// ---- görünüm ----
function sezonView(pr) {
  return { xp: pr.xp, seviye: seviye(pr), seviyeXp: SEVIYE_XP, altin: pr.altin, acik: [...acik(pr)], yol: YOL.map((k) => ({ k, ad: odulAd(k) })),
    gorevler: haftaGorev(pr.hafta).map((g) => ({ ...g, ilerleme: Math.min(g.hedef, pr.ilerleme[g.id] || 0), tamam: pr.tamam.includes(g.id) })),
    gunluk: gunGorev(pr.gunluk.gun).map((g) => ({ ...g, ilerleme: Math.min(g.hedef, pr.gunluk.ilerleme[g.id] || 0), tamam: pr.gunluk.tamam.includes(g.id) })) };
}
function view(r, me) {
  const bitti = r.faz === 'bitti';
  const vampMi = me && R[me.rol]?.takim === 'vampir';
  const izleyici = me && me.rol && !me.canli; // ölüler her şeyi görür ama yaşayanlarla konuşamaz
  return {
    code: r.code, koy: r.koy, faz: r.faz, geriSayim: r.geriSayim ? Math.max(0, Math.round((r.geriSayim - Date.now()) / 1000)) : 0, gun: r.gun, kalan: Math.max(0, Math.round((r.bitis - Date.now()) / 1000)),
    ayar: { ...r.ayar, sifre: r.ayar.sifre ? (me?.host ? r.ayar.sifre : '•••') : '' }, sure: { ...SURE, ...r.ayar.sure },
    ben: me && { id: me.id, ad: me.ad, host: me.host, canli: me.canli, rol: me.rol, rolAd: me.rol && R[me.rol].ad, takim: me.rol && R[me.rol].takim, yazi: me.rol && R[me.rol].yazi,
      gece: me.rol && R[me.rol].gece, hedef: me.hedef, hedef2: me.hedef2, oy: me.oy, ozel: me.ozel.slice(-14), sustur: me.sustur, acik: me.acik, intikam: me.intikam, korunan: me.korunan,
      olumTur: me.canli ? null : me.olumTur, olumSebep: me.canli ? null : me.olumSebep, ok: me.ok, nobet: me.nobet, iyimserHak: me.iyimserHak, kendiIyi: me.kendiIyi, izleyici, kazanc: bitti ? me.kazanc : null, kazandi: bitti ? me.kazandi : null,
      sezon: me.prof ? sezonView(me.prof) : null },
    oyuncular: r.players.map((p) => ({ id: p.id, ad: p.ad, ev: p.ev, kostum: p.kostum, hazir: p.hazir, canli: p.canli, host: p.host, bot: p.bot, baskan: p.rol === 'baskan' && p.acik,
      seviye: p.prof ? seviye(p.prof) : 1, bagli: p.bot || [...r.subs].some((s) => s.pid === p.id), kazandi: bitti ? p.kazandi : undefined,
      rolAd: p.rol && (bitti || p.id === me?.id || izleyici || (!p.canli && r.ayar.rolAcik) || (vampMi && R[p.rol]?.takim === 'vampir')) ? R[p.rol].ad : null,
      takim: p.rol && (bitti || izleyici || p.id === me?.id) ? R[p.rol].takim : null,
      oyVerdi: r.faz === 'oylama' ? !!p.oy : undefined, oyu: r.faz === 'oylama' && !r.ayar.gizliOy && p.oy && p.oy !== 'pas' ? byId(r, p.oy)?.ad : undefined })),
    log: r.log.slice(-40), sohbet: r.sohbet.slice(-60), sonOylama: (['sonuc', 'gece', 'sabah'].includes(r.faz) || bitti) && r.sonOylama ? { ...r.sonOylama, oylar: r.ayar.gizliOy ? [] : r.sonOylama.oylar } : null, sonMac: bitti ? r.sonMac : null, idam: ['sonuc', 'bitti'].includes(r.faz) ? r.idam || null : null,
    olusohbet: me && (!me.canli || me.rol === 'medyum' || bitti) && (r.ayar.oluSohbet || bitti) ? r.olusohbet.slice(-40) : null,
    vampsohbet: vampMi || bitti || izleyici ? r.vampsohbet.slice(-40) : null,
    paket: r.faz === 'lobi' ? (r.ozelRoller || paketFor(r.players.length)).map((k) => R[k]?.ad) : null,
    roller: Object.fromEntries(Object.entries(R).map(([k, v]) => [k, { ad: v.ad, takim: v.takim, yazi: v.yazi, gece: !!v.gece }])),
    ozelRoller: r.faz === 'lobi' ? r.ozelRoller : null,
  };
}
function push(r) {
  for (const s of r.subs) { try { s.res.write(`data: ${JSON.stringify(view(r, byId(r, s.pid)))}\n\n`); } catch {} }
}
setInterval(() => { const now = Date.now(); for (const [c, r] of rooms) if (now - r.at > 6 * 3600e3 && !r.subs.size) { clearTimeout(r.timer); rooms.delete(c); } }, 600e3).unref();

function auth(req) {
  const r = rooms.get(String(req.body?.code || req.query.code || '').toUpperCase());
  if (!r) throw new Error('Oda bulunamadı');
  const p = r.players.find((x) => x.token === (req.body?.token || req.query.token));
  if (!p) throw new Error('Oyuncu bulunamadı');
  r.at = Date.now(); return { r, p };
}
const clean = (s) => String(s || '').replace(/\s+/g, ' ').trim().slice(0, 240);
function kostumUygula(k, b, pr) { const a = acik(pr);
  if (KOS.sapka.includes(b.sapka) && a.has('sapka:' + b.sapka)) k.sapka = b.sapka;
  for (const x of ['ust', 'alt']) if (KOS.renk.includes(b[x]) && a.has('renk:' + b[x])) k[x] = b[x];
  for (const x of ['gozluk', 'aksesuar', 'pet']) if (KOS[x].includes(b[x]) && a.has(x + ':' + b[x])) k[x] = b[x];
  for (const x of ['beden', 'kafa', 'goz', 'burun', 'biyik', 'yanak']) if (KOS[x].includes(b[x])) k[x] = b[x];
  if (KOS.sac.includes(b.sac)) k.sac = b.sac; if (KOS.sacRenk.includes(b.sacRenk)) k.sacRenk = b.sacRenk; if (KOS.ten.includes(b.ten)) k.ten = b.ten; return k; }
function evUygula(e, b, pr) { const a = acik(pr);
  if (RENK.cati.includes(b.cati)) e.cati = b.cati; if (RENK.duvar.includes(b.duvar)) e.duvar = b.duvar;
  if ([0, 1, 2].includes(b.kapi)) e.kapi = b.kapi; if ([0, 1, 2, 3, 4, 5].includes(b.sus) && a.has('sus:' + b.sus)) e.sus = b.sus; if (KOS.evStil.includes(b.stil) && a.has('evStil:' + b.stil)) e.stil = b.stil; return e; }
// Çevrimiçi durumu: menüdeyken nabız, odadayken SSE bağlantısı
const nabizlar = new Map();
const cevrimici = (id) => Date.now() - (nabizlar.get(id) || 0) < 70e3;
const odadaMi = (id) => { for (const r of rooms.values()) for (const p of r.players) if (p.prof?.id === id && [...r.subs].some((x) => x.pid === p.id)) return r; return null; };
function profilView(pr) {
  const st = pr.istat, enCok = Object.entries(st.roller).sort((a, b) => b[1] - a[1])[0];
  const kisi = (id) => { const o = profiller.get(id); if (!o) return null; const oda = odadaMi(id); return { kod: o.kod, ad: o.ad || 'Oyuncu', seviye: seviye(o), kostum: o.kostum, cevrimici: cevrimici(id) || !!oda, odada: oda ? (oda.faz === 'lobi' ? 'Lobide' : 'Maçta') : null, oda: oda && oda.faz === 'lobi' && !oda.ayar.sifre ? oda.code : null }; };
  return { ad: pr.ad, kod: pr.kod, kostum: { ...kostumVarsayilan(0), ...(pr.kostum || {}) }, ev: { ...evVarsayilan(0), ...(pr.ev || {}) }, sezon: sezonView(pr),
    istat: { ...st, enCokRol: enCok ? R[enCok[0]]?.ad : null, oran: st.oyun ? Math.round(st.galibiyet / st.oyun * 100) : 0 },
    basarim: Object.entries(BASARIM).map(([id, b]) => ({ id, ...b, acik: pr.basarim.includes(id) })),
    magaza: [...MAGAZA, ...GOREV_ODUL].map((m) => ({ ...m, ad: odulAd(m.k), sahip: acik(pr).has(m.k), gorevSay: pr.gorevSay || 0 })),
    arkadas: pr.arkadas.map(kisi).filter(Boolean), istek: pr.istek.map(kisi).filter(Boolean),
    davet: pr.davet.filter((d) => Date.now() - d.t < 10 * 60e3 && rooms.get(d.oda)?.faz === 'lobi'),
    roller: Object.fromEntries(Object.entries(R).map(([k, v]) => [k, { ad: v.ad, takim: v.takim, yazi: v.yazi }])), kos: KOS, renk: RENK };
}
const HABER = [
  { t: '25 Kasım', b: 'Yeni isim: Frostfang · Evcil hayvanlar', y: 'Oyunun adı artık Frostfang. Mağazada ve görevlerde yanında gezecek dostlar var: St. Bernard yavrusu, kar tilkisi, penguen, Alp marmotu ve daha fazlası.' },
  { t: '25 Kasım', b: 'Kış sezonu: St. Moritz', y: 'Kasaba karlar altında. Maçlar artık İsviçre Alpleri\'nde, St. Moritz\'in donmuş gölü ve eğik kulesinin yanındaki mezralarda geçiyor. Yeni harita, yeni ana menü, kar yağışı.' },
  { t: '24 Kasım', b: 'Büyük güncelleme', y: 'Ana menü, hızlı oyun, mağaza, gözlük ve aksesuarlar, günlük görevler, başarımlar, arkadaş sistemi ve eğitim modu geldi.' },
  { t: '23 Kasım', b: 'Kendi kendini yöneten oyun', y: 'Moderatöre gerek yok: herkes hazır olunca maç başlar, aşamalar kendiliğinden ilerler.' },
  { t: '22 Kasım', b: 'Köyler ve kulübeler', y: 'Her odada Türkiye\'nin bir ilinde uydurma bir köy kurulur. Kulübeni istediğin gibi boya.' },
];

export function gameRoutes(app) {
  const ok = (fn) => (req, res) => { try { res.json(fn(req) || { ok: true }); } catch (e) { res.status(400).json({ error: e.message }); } };
  const lobiHost = (req) => { const a = auth(req); if (!a.p.host || a.r.faz !== 'lobi') throw new Error('Sadece lobide oda lideri yapabilir'); return a; };
  const prOf = (req) => { const pr = profil(req.body?.profil); if (!pr) throw new Error('Profil yok'); nabizlar.set(pr.id, Date.now()); return pr; };
  app.post('/oyun/api/olustur', ok((req) => { const r = newRoom(); if (req.body?.ozel) r.ayar.herkeseAcik = false; const p = addPlayer(r, req.body?.ad, req.body?.profil); return { code: r.code, token: p.token }; }));
  app.post('/oyun/api/katil', ok((req) => { const r = rooms.get(String(req.body?.code || '').toUpperCase()); if (!r) throw new Error('Oda bulunamadı');
    if (r.ayar.sifre && String(req.body?.sifre || '') !== r.ayar.sifre && !r.players.some((x) => x.prof?.id === req.body?.profil)) throw new Error(req.body?.sifre ? 'Şifre yanlış' : 'SIFRE');
    const p = addPlayer(r, req.body?.ad, req.body?.profil); return { code: r.code, token: p.token }; }));
  app.post('/oyun/api/hizli', ok((req) => { const r = hizliOda(); const p = addPlayer(r, req.body?.ad, req.body?.profil); return { code: r.code, token: p.token, kisi: r.players.length }; }));
  app.get('/oyun/api/akis', (req, res) => {
    let a; try { a = auth(req); } catch (e) { return res.status(400).json({ error: e.message }); }
    res.set({ 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache', Connection: 'keep-alive', 'X-Accel-Buffering': 'no' }); res.flushHeaders?.();
    const s = { res, pid: a.p.id }; a.r.subs.add(s); push(a.r);
    const ka = setInterval(() => res.write(': ka\n\n'), 20000);
    req.on('close', () => { clearInterval(ka); a.r.subs.delete(s); push(a.r);
      setTimeout(() => { const r = a.r; if (r.faz === 'lobi' && ![...r.subs].some((x) => x.pid === a.p.id) && r.players.includes(a.p)) { cik(r, a.p); } }, 20000); });
  });
  function cik(r, p) { r.players = r.players.filter((x) => x !== p);
    if (p.host) { const yeni = r.players.find((x) => !x.bot) || r.players[0]; if (yeni) { yeni.host = true; say(r, `${yeni.ad} artık oda lideri.`); } }
    if (!r.players.some((x) => !x.bot)) { clearTimeout(r.timer); rooms.delete(r.code); return; }
    if (r.faz === 'lobi') hazirKontrol(r); else push(r); }
  app.post('/oyun/api/ayril', ok((req) => { const { r, p } = auth(req);
    if (r.faz === 'lobi') cik(r, p);
    else { if (p.canli) { p.canli = false; say(r, `${p.ad} kasabayı terk etti.${r.ayar.rolAcik ? ` Rolü: ${R[p.rol].ad}.` : ''}`); promote(r); if (!checkWin(r)) push(r); } p.ayrildi = true; if (p.host) { p.host = false; const y = r.players.find((x) => !x.bot && !x.ayrildi); if (y) y.host = true; } } }));
  app.post('/oyun/api/hazir', ok((req) => { const { r, p } = auth(req); if (r.faz !== 'lobi') throw new Error('Oyun sürüyor'); p.hazir = !!req.body.hazir; hazirKontrol(r); }));
  app.post('/oyun/api/baslat', ok((req) => { const { r } = lobiHost(req); if (r.players.length < 4) throw new Error('En az 4 oyuncu lazım'); clearTimeout(r.timer); r.geriSayim = Date.now() + 3000; r.timer = setTimeout(() => { try { start(r); } catch { lobiyeDon(r); } }, 3000); push(r); }));
  app.post('/oyun/api/kostum', ok((req) => { const { r, p } = auth(req); kostumUygula(p.kostum, req.body.kostum || {}, p.prof); if (p.prof) { p.prof.kostum = p.kostum; kaydet(); } push(r); }));
  app.post('/oyun/api/ev', ok((req) => { const { r, p } = auth(req); evUygula(p.ev, req.body.ev || {}, p.prof); if (p.prof) { p.prof.ev = p.ev; kaydet(); } push(r); }));
  app.post('/oyun/api/lobi', ok((req) => { const { r, p } = auth(req); if (!p.host) throw new Error('Sadece oda lideri'); if (r.faz !== 'bitti') throw new Error('Maç sürüyor'); lobiyeDon(r); }));
  app.post('/oyun/api/paket', ok((req) => { const { r } = lobiHost(req); const list = (req.body.roller || []).filter((k) => R[k]).slice(0, 15); r.ozelRoller = list.length ? list : null; push(r); }));
  app.post('/oyun/api/ayar', ok((req) => { const { r } = lobiHost(req); const b = req.body.ayar || {}, a = r.ayar; const sayi = (v, min, max) => Math.min(max, Math.max(min, Math.round(Number(v))));
    if (b.sure) for (const [f, [mn, mx]] of Object.entries({ gece: [20, 120], gunduz: [30, 300], oylama: [15, 90] })) if (b.sure[f] != null && !isNaN(b.sure[f])) a.sure[f] = sayi(b.sure[f], mn, mx);
    if (b.maks != null) a.maks = sayi(b.maks, Math.max(4, r.players.length), 15);
    if (b.sifre != null) a.sifre = String(b.sifre).replace(/\s/g, '').slice(0, 12);
    for (const k of ['herkeseAcik', 'rolAcik', 'oluSohbet', 'gizliOy']) if (typeof b[k] === 'boolean') a[k] = b[k];
    hazirKontrol(r); }));
  app.post('/oyun/api/devret', ok((req) => { const { r, p } = lobiHost(req); const t = byId(r, req.body.id); if (!t || t.bot) throw new Error('Geçersiz oyuncu'); p.host = false; t.host = true; say(r, `${t.ad} artık oda lideri.`); push(r); }));
  app.post('/oyun/api/bot', ok((req) => { const { r } = lobiHost(req); if (r.players.length >= r.ayar.maks) throw new Error('Oda dolu'); addBot(r); }));
  app.post('/oyun/api/deneme', ok((req) => { const n = Math.min(14, Math.max(3, Number(req.body?.bot) || 6)); const r = newRoom(); r.ayar.herkeseAcik = false; for (let i = 0; i < n; i++) addBot(r); r.players[0].host = true; return { code: r.code }; }));
  app.post('/oyun/api/koy', ok((req) => { const { r } = lobiHost(req); r.koy = koyUret(); push(r); }));
  app.get('/oyun/api/renkler', (req, res) => res.json({ ...RENK, kos: KOS }));
  app.post('/oyun/api/at', ok((req) => { const { r, p } = lobiHost(req); const t = byId(r, req.body.id); if (!t || t === p) throw new Error('Geçersiz oyuncu'); r.players = r.players.filter((x) => x !== t); for (const s of [...r.subs]) if (s.pid === t.id) { try { s.res.write(`data: ${JSON.stringify({ atildi: true })}\n\n`); s.res.end(); } catch {} r.subs.delete(s); } say(r, `${t.ad} odadan çıkarıldı.`); hazirKontrol(r); }));
  // ---- profil, mağaza, arkadaşlar ----
  app.post('/oyun/api/profil', ok((req) => { const pr = prOf(req); if (req.body.ad) pr.ad = String(req.body.ad).trim().replace(/[<>]/g, '').slice(0, 16); kaydet(); return { ...profilView(pr), haber: HABER }; }));
  app.post('/oyun/api/profil/kostum', ok((req) => { const pr = prOf(req); pr.kostum = kostumUygula({ ...kostumVarsayilan(0), ...(pr.kostum || {}) }, req.body.kostum || {}, pr); pr.ev = evUygula({ ...evVarsayilan(0), ...(pr.ev || {}) }, req.body.ev || {}, pr); kaydet(); return profilView(pr); }));
  app.post('/oyun/api/satin', ok((req) => { const pr = prOf(req); const m = MAGAZA.find((x) => x.k === req.body.k); if (!m) throw new Error(GOREV_ODUL.some((g) => g.k === req.body.k) ? 'Bu dost satılmaz, görev tamamlayarak açılır' : 'Böyle bir eşya yok'); if (acik(pr).has(m.k)) throw new Error('Bu zaten sende');
    if (pr.altin < m.fiyat) throw new Error(`Yeterli altının yok (${m.fiyat} lazım)`); pr.altin -= m.fiyat; pr.envanter.push(m.k);
    if (pr.envanter.length >= 5 && !pr.basarim.includes('koleksiyon')) { pr.basarim.push('koleksiyon'); pr.xp += 200; pr.altin += 50; } kaydet(); return profilView(pr); }));
  app.post('/oyun/api/nabiz', ok((req) => { const pr = prOf(req); return { istek: pr.istek.length, davet: pr.davet.filter((d) => Date.now() - d.t < 10 * 60e3 && rooms.get(d.oda)?.faz === 'lobi') }; }));
  app.post('/oyun/api/arkadas/ekle', ok((req) => { const pr = prOf(req); const kod = String(req.body.kod || '').toUpperCase().trim(); const id = kodlar.get(kod);
    if (!id) throw new Error('Bu kodla oyuncu bulunamadı'); if (id === pr.id) throw new Error('Kendini ekleyemezsin'); if (pr.arkadas.includes(id)) throw new Error('Zaten arkadaşsınız');
    const o = profil(id); if (pr.istek.includes(id)) { pr.istek = pr.istek.filter((x) => x !== id); pr.arkadas.push(id); o.arkadas.push(pr.id); kaydet(); return { ...profilView(pr), mesaj: 'Arkadaş oldunuz' }; }
    if (!o.istek.includes(pr.id)) o.istek.push(pr.id); kaydet(); return { ...profilView(pr), mesaj: 'İstek gönderildi' }; }));
  app.post('/oyun/api/arkadas/yanit', ok((req) => { const pr = prOf(req); const id = kodlar.get(String(req.body.kod || '')); if (!id || !pr.istek.includes(id)) throw new Error('İstek bulunamadı');
    pr.istek = pr.istek.filter((x) => x !== id); if (req.body.kabul) { const o = profil(id); if (!pr.arkadas.includes(id)) pr.arkadas.push(id); if (!o.arkadas.includes(pr.id)) o.arkadas.push(pr.id);
      for (const x of [pr, o]) if (x.arkadas.length >= 3 && !x.basarim.includes('dost')) { x.basarim.push('dost'); x.xp += 200; x.altin += 50; } } kaydet(); return profilView(pr); }));
  app.post('/oyun/api/arkadas/sil', ok((req) => { const pr = prOf(req); const id = kodlar.get(String(req.body.kod || '')); if (!id) throw new Error('Bulunamadı'); pr.arkadas = pr.arkadas.filter((x) => x !== id); const o = profiller.get(id); if (o) o.arkadas = o.arkadas.filter((x) => x !== pr.id); kaydet(); return profilView(pr); }));
  app.post('/oyun/api/davet', ok((req) => { const { r, p } = auth(req); if (r.faz !== 'lobi') throw new Error('Sadece lobide davet edilir'); const id = kodlar.get(String(req.body.kod || '')); const o = id && profiller.get(id);
    if (!o || !p.prof?.arkadas.includes(id)) throw new Error('Sadece arkadaşlarını davet edebilirsin'); o.davet = o.davet.filter((d) => d.oda !== r.code); o.davet.push({ oda: r.code, kim: p.ad, t: Date.now(), koy: r.koy.ad }); kaydet(); }));
  app.post('/oyun/api/davetSil', ok((req) => { const pr = prOf(req); pr.davet = pr.davet.filter((d) => d.oda !== req.body.oda); kaydet(); }));
  // ---- oyun içi ----
  app.post('/oyun/api/hedef', ok((req) => {
    const { r, p } = auth(req); if (r.faz !== 'gece' || !p.canli) throw new Error('Şu an olmaz');
    const g = R[p.rol].gece; if (!g) throw new Error('Gece yeteneğin yok');
    const t = req.body.hedef ? byId(r, req.body.hedef) : null;
    if (t) {
      if (g === 'hatirla') { if (t.canli) throw new Error('Ölü birini seçmelisin'); }
      else if (!t.canli) throw new Error('Ölüleri seçemezsin');
      if (g === 'nobet' && t.id !== p.id) throw new Error('Nöbet için kendini seç');
      if (g === 'nobet' && p.nobet <= 0) throw new Error('Nöbet hakkın bitti');
      if (g === 'ok' && p.ok <= 0) throw new Error('Okun kalmadı');
      if (g === 'iyilestir' && t.id === p.id && p.kendiIyi <= 0) throw new Error('Kendini koruma hakkın bitti');
      if (g === 'akla' && R[t.rol].takim !== 'vampir') throw new Error('Sadece bir vampiri aklayabilirsin');
      if (p.rol === 'kurtadam' && r.gun % 2) throw new Error('Tek gecelerde avlanamazsın');
      if (['isir'].includes(g) && R[t.rol].takim === 'vampir') throw new Error('Kendi takımını ısıramazsın');
      if (!['iyilestir', 'nobet', 'buyu', 'akla'].includes(g) && t.id === p.id) throw new Error('Kendini seçemezsin');
    }
    if (g === 'buyu' && req.body.ikinci) { p.hedef2 = t?.id || null; } else p.hedef = t?.id || null;
    if (g === 'isir') r.vampsohbet.push({ ad: 'Sistem', txt: `${p.ad} kurban olarak ${t ? t.ad : 'kimseyi'} seçti.`, t: Date.now() });
    push(r);
  }));
  app.post('/oyun/api/oy', ok((req) => { const { r, p } = auth(req); if (r.faz !== 'oylama' || !p.canli) throw new Error('Şu an oy veremezsin'); const t = req.body.hedef === 'pas' ? 'pas' : byId(r, req.body.hedef);
    if (!t || (t !== 'pas' && !t.canli)) throw new Error('Geçersiz'); if (t !== 'pas' && t.id === p.id) throw new Error('Kendine oy veremezsin'); p.oy = t === 'pas' ? 'pas' : t.id; push(r); }));
  app.post('/oyun/api/yetenek', ok((req) => {
    const { r, p } = auth(req); if (!p.canli || !['gunduz', 'oylama'].includes(r.faz)) throw new Error('Şu an olmaz');
    const t = req.body.hedef ? byId(r, req.body.hedef) : null;
    if (t && (!t.canli || t.id === p.id)) throw new Error('Geçersiz hedef');
    if (p.rol === 'baskan' && !p.acik) { p.acik = true; say(r, `${p.ad} kendini Başkan olarak açıkladı! Oyu artık 3 sayılır.`); }
    else if (p.rol === 'kindar' && t) { p.intikam = t.id; priv(p, `İntikam hedefin: ${t.ad}`); }
    else if (p.rol === 'iyimser' && t && p.iyimserHak > 0) { p.iyimserHak--; p.korunan = t.id; priv(p, `${t.ad} için dua ettin. Bugün asılırsa ip kopacak.`); }
    else throw new Error('Kullanılabilir yetenek yok');
    push(r);
  }));
  // Sohbet: kanal yetkisi sunucuda denetlenir; spam koruması (hız sınırı + aynı mesaj tekrarı)
  app.post('/oyun/api/yaz', ok((req) => {
    const { r, p } = auth(req); const txt = clean(req.body.txt); if (!txt) return;
    const now = Date.now(); p.mzaman = (p.mzaman || []).filter((t) => now - t < 10000);
    if (p.mzaman.length >= 6 || now - (p.mzaman.at(-1) || 0) < 700) throw new Error('Biraz yavaş yaz');
    if (txt === p.sonMesaj && now - (p.mzaman.at(-1) || 0) < 15000) throw new Error('Aynı mesajı tekrar gönderemezsin');
    p.mzaman.push(now); p.sonMesaj = txt;
    const kanal = req.body.kanal, m = { ad: p.ad, txt, t: now };
    if (kanal === 'vampir') { if (R[p.rol]?.takim !== 'vampir' || !p.canli) throw new Error('Yetkin yok'); r.vampsohbet.push(m); }
    else if (p.rol && (!p.canli || kanal === 'olu')) { if (p.canli && p.rol !== 'medyum') throw new Error('Yetkin yok'); if (!r.ayar.oluSohbet && r.faz !== 'bitti') throw new Error('Bu odada ölüler konuşamaz'); if (p.rol === 'medyum' && p.canli && r.faz !== 'gece') throw new Error('Ölülerle sadece gece konuşabilirsin'); r.olusohbet.push({ ...m, ad: p.canli ? 'Medyum' : p.ad }); }
    else { if (r.faz === 'gece') throw new Error('Gece kasaba susar'); if (p.sustur && r.faz !== 'lobi') throw new Error('Bugün susturuldun'); r.sohbet.push(m); if (['gunduz', 'oylama'].includes(r.faz)) track(r, p, 'g_yaz'); }
    push(r);
  }));
}
