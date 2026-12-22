// Claude: senaryo, sahne planı, başlık/açıklama ve (istenirse) SVG görseller üretir.
import Anthropic from '@anthropic-ai/sdk';

const MOCK = process.env.MOCK === '1';
let client;
const api = () => {
  if (!process.env.ANTHROPIC_API_KEY) throw new Error('NVIDIA_API_KEY bulunamadı (GitHub Secrets ya da .env dosyasında adı tam olarak NVIDIA_API_KEY olmalı)');
  return (client ||= new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY }));
};
const MODEL = () => process.env.CLAUDE_MODEL || 'claude-sonnet-5-5';

// Ücretsiz mod: ANTHROPIC_API_KEY yoksa NVIDIA NIM (OpenAI uyumlu) kullanılır.
const useNim = () => !process.env.ANTHROPIC_API_KEY && !!process.env.NVIDIA_API_KEY;
const NIM_URL = () => (process.env.JARVIS_BASE_URL || 'https://integrate.api.nvidia.com/v1').replace(/\/$/, '');
const NIM_MODEL = () => process.env.SCRIPT_MODEL || process.env.JARVIS_MODEL || 'nvidia/nemotron-3.5-super-vl-120b-a12b';

// Yedek modeller: ana model boş/hatalı dönerse sırayla denenir (hepsi NIM'de ücretsiz)
const NIM_FALLBACKS = () => (process.env.NIM_FALLBACK_MODELS || 'mistralai/mistral-large-4-1t-a52b,nvidia/nemotron-3-ultra-550b-a55b').split(',').map((x) => x.trim()).filter(Boolean);
let noKwargs = false; // API chat_template_kwargs'ı reddederse bir daha gönderme

// Anahtar kontrolü: elle yazılınca araya giren Kiril/Türkçe harf ya da boşluk anlaşılmaz hata verir, burada açıkça söyleriz
function nvKey() {
  // Bazı klavye/çeviri araçları Latin harfleri tıpatıp aynı görünen Kiril harflere çeviriyor (р→p, с→c, К→K...). Geri çevir.
  const HG = { 'а': 'a', 'е': 'e', 'о': 'o', 'р': 'p', 'с': 'c', 'у': 'y', 'х': 'x', 'к': 'k', 'і': 'i', 'ј': 'j', 'ѕ': 's', 'һ': 'h', 'ԁ': 'd', 'ԛ': 'q', 'ԝ': 'w',
    'А': 'A', 'В': 'B', 'Е': 'E', 'К': 'K', 'М': 'M', 'Н': 'H', 'О': 'O', 'Р': 'P', 'С': 'C', 'Т': 'T', 'Х': 'X', 'У': 'Y', 'І': 'I', 'Ј': 'J', 'Ѕ': 'S', 'Ζ': 'Z' };
  const k = [...String(process.env.NVIDIA_API_KEY || '').trim()].map((c) => HG[c] || c).join('');
  const bad = [...k].findIndex((c) => c.charCodeAt(0) > 126 || c.charCodeAt(0) < 33);
  if (bad >= 0) { const e = new Error(`NVIDIA_API_KEY içinde geçersiz bir karakter var (${bad + 1}. karakter). Anahtarı elle yazma; build.nvidia.com'dan kopyalayıp GitHub Secrets'a yeniden yapıştır.`); e.status = 401; throw e; }
  return k;
}
async function nimCall(model, prompt, { maxTokens, temperature }) {
  const body = {
    model, temperature, max_tokens: Math.max(4000, maxTokens),
    messages: [{ role: 'system', content: 'detailed thinking off /no_think' }, { role: 'user', content: prompt }]
  };
  if (!noKwargs) body.chat_template_kwargs = { enable_thinking: false, thinking: false };
  const r = await fetch(`${NIM_URL()}/chat/completions`, {
    method: 'POST', headers: { Authorization: `Bearer ${nvKey()}`, 'Content-Type': 'application/json' }, body: JSON.stringify(body)
  });
  if (!r.ok) {
    const t = (await r.text()).slice(0, 200);
    if (r.status === 400 && !noKwargs && /chat_template_kwargs|extra/i.test(t)) { noKwargs = true; return nimCall(model, prompt, { maxTokens, temperature }); }
    const e = new Error(`NIM hatası ${r.status} (${model}): ${t}`); e.status = r.status; throw e;
  }
  const j = await r.json();
  const m = j.choices?.[0]?.message || {};
  const text = String(m.content || '').replace(/<think>[\s\S]*?<\/think>/g, '').trim();
  if (!text) { const e = new Error(`NIM boş cevap döndü (${model}, bitiş: ${j.choices?.[0]?.finish_reason || '?'})`); e.status = 'empty'; throw e; }
  return text;
}

async function nim(prompt, { maxTokens = 4000, temperature = 0.7 } = {}) {
  const models = [NIM_MODEL(), ...NIM_FALLBACKS().filter((x) => x !== NIM_MODEL())];
  let lastErr;
  for (const model of models) {
    for (let i = 0; i < 2; i++) {
      try { return await nimCall(model, prompt, { maxTokens, temperature }); }
      catch (e) {
        lastErr = e; console.warn(e.message);
        if (typeof e.status === 'number' && ![429, 500, 502, 503, 504].includes(e.status)) break; // bu model olmaz, sıradakine geç
        await new Promise((res) => setTimeout(res, 3000 * (i + 1)));
      }
    }
  }
  throw lastErr;
}

// Modelin bozuk JSON'unu toparlar: kod bloğu, akıllı tırnak, sondaki virgül, string içindeki satır sonları
function parseLoose(text) {
  let t = String(text).replace(/```(?:json)?/gi, '').replace(/[\u201C\u201D]/g, "'").replace(/[\u2018\u2019]/g, "'");
  const ob = t.indexOf('{'), ab = t.indexOf('[');
  if (ob < 0 && ab < 0) return null;
  // model düz dizi döndürdüyse (ilk '[' , '{' den önce) diziyi al; yoksa ilk tam nesneyi
  const a = ab >= 0 && (ob < 0 || ab < ob) ? ab : ob, open = t[a], close = open === '[' ? ']' : '}';
  let depth = 0, inStr = false, esc = false, end = -1;
  for (let i = a; i < t.length; i++) {
    const c = t[i];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true; else if (c === open) depth++; else if (c === close && --depth === 0) { end = i; break; }
  }
  let body = end > 0 ? t.slice(a, end + 1) : t.slice(a);
  const tries = [(x) => x, (x) => x.replace(/,\s*([}\]])/g, '$1'),
    (x) => { let o = '', s = false, e = false; for (const c of x.replace(/,\s*([}\]])/g, '$1')) { if (s) { if (e) { e = false; o += c; continue; } if (c === '\\') { e = true; o += c; continue; } if (c === '"') s = false; if (c === '\n') { o += '\\n'; continue; } if (c === '\t') { o += ' '; continue; } o += c; } else { if (c === '"') s = true; o += c; } } return o; }];
  for (const f of tries) { try { return JSON.parse(f(body)); } catch {} }
  return null;
}

// Şemaya uyan JSON ister (NIM için); 3 deneme, her seferinde daha katı
async function nimJSON(prompt, schema, opts = {}) {
  const ask = `${prompt}\n\nCevabı SADECE şu JSON şemasına uyan tek bir JSON nesnesi olarak ver. Kod bloğu, açıklama, düşünce YOK. Metinlerin içinde çift tırnak kullanma (gerekirse tek tırnak kullan):\n${JSON.stringify(schema)}`;
  let last = '';
  for (let i = 0; i < 3; i++) {
    const text = await nim(ask, { ...opts, temperature: i ? 0.3 : (opts.temperature ?? 0.7) });
    const obj = parseLoose(text);
    if (obj) return obj;
    last = text.slice(0, 200);
    console.warn(`JSON denemesi ${i + 1} olmadı: ${last.replace(/\s+/g, ' ')}`);
  }
  throw new Error('Model geçerli JSON döndürmedi: ' + last.replace(/\s+/g, ' ').slice(0, 120));
}

const planSchema = {
  type: 'object',
  properties: {
    title: { type: 'string', description: 'YouTube başlığı, en fazla 90 karakter' },
    description: { type: 'string', description: 'YouTube açıklaması, 2-4 paragraf, sonda 3-5 hashtag' },
    tags: { type: 'array', items: { type: 'string' }, description: '8-15 etiket' },
    thumbnail_text: { type: 'string', description: 'Kapakta yazacak 2-4 kelimelik vurucu yazı' },
    scenes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          narration: { type: 'string', description: 'Bu sahnede seslendirilecek metin. Boş bırakılabilir.' },
          visual_prompt: { type: 'string', description: 'Görsel/klip üretimi için İngilizce, çok detaylı sahne tarifi' },
          on_screen_text: { type: 'string', description: 'Ekranda büyük yazacak kısa metin (isteğe bağlı)' }
        },
        required: ['narration', 'visual_prompt']
      }
    }
  },
  required: ['title', 'description', 'tags', 'scenes']
};

function formatRules(ch, opts) {
  if (opts.format === 'short') {
    return `FORMAT: YouTube Shorts, dikey 9:16. Toplam seslendirme 25-35 saniye: EN AZ 75, en fazla 95 kelime (bunun altı çok kısa kalır). ${opts.sceneCount || 7} sahne, her sahnede 1-2 cümle, her sahne 3-5 saniye. İlk cümle doğrudan en çarpıcı bilgi ya da soru olsun (selam, giriş, "bugün size" YOK). Son cümle başa bağlansın ya da cevap en sona saklansın; en sonda cevaplaması kolay tek bir soru. Başlık 40-60 karakter, merak bıraksın ama yalan/abartı olmasın, sonuna #Shorts ekle. Açıklama 1-2 kısa cümle + en fazla 3 hashtag.`;
  }
  const min = ch.minutes || 6;
  return `FORMAT: Uzun YouTube videosu, yatay 16:9, yaklaşık ${min} dakika (dakikada ~140 kelime). ${Math.max(8, Math.round(min * 2.5))} sahne civarı. Güçlü giriş, akıcı bölümler, net kapanış.`;
}

// Model planı farklı bir kalıpla dönerse (sarmalayıcı anahtar, büyük harf, farklı ad) toparlar
function normalizePlan(p) {
  if (!p || typeof p !== 'object') return p;
  const keys = Object.keys(p);
  if (keys.length === 1 && typeof p[keys[0]] === 'object' && !Array.isArray(p[keys[0]])) p = p[keys[0]];
  const lower = Object.fromEntries(Object.entries(p).map(([k, v]) => [k.toLowerCase(), v]));
  let scenes = lower.scenes || lower.sahneler || lower.scene_list || lower.shots;
  if (!Array.isArray(scenes)) scenes = Object.values(p).find((v) => Array.isArray(v) && v.length && typeof v[0] === 'object' && ('narration' in v[0] || 'visual_prompt' in v[0])) || [];
  scenes = scenes.map((s) => ({ narration: s.narration || s.text || s.voiceover || '', visual_prompt: s.visual_prompt || s.visual || s.image || '', on_screen_text: s.on_screen_text || s.caption || '' })).filter((s) => s.narration || s.visual_prompt);
  return { title: lower.title || '', description: lower.description || '', tags: Array.isArray(lower.tags) ? lower.tags : [], thumbnail_text: lower.thumbnail_text || '', scenes };
}

export async function planVideo(ch, opts = {}) {
  if (MOCK) return mockPlan(ch, opts);
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const prompt = `Sen "${ch.name}" adlı YouTube kanalının baş yapımcısısın.
KANAL KONUSU: ${ch.topic}
ÜSLUP: ${ch.style || 'doğal'}
${ch.instructions ? `KANAL KURALLARI:\n${ch.instructions}\n` : ''}DİL: ${ch.language === 'en' ? 'İngilizce' : 'Türkçe'} (visual_prompt her zaman İngilizce)
${formatRules(ch, opts)}
${opts.visualMode === 'veo' ? 'Görseller video üretim modeliyle (Veo) 8 saniyelik sinematik kliplere dönüşecek: her visual_prompt tek bir hareketli sahne, kamera hareketi ve ışığı tarif etsin.'
  : opts.visualMode === 'photo' ? `GÖRSELLER: Her visual_prompt gerçek bir fotoğraf/film karesi gibi üretilecek (foto-gerçekçi, sinematik). İngilizce, tek cümle-iki cümle: mekân, ışık, kamera açısı, atmosfer. Gerçek kişilerin YÜZÜ görünmesin (arkadan, silüet, eller, ayaklar, top, kale, tribün, şehir, ekran ışığı gibi detaylar kullan). Görselde YAZI, logo, forma numarası, takım arması OLMASIN. Sahneler birbirini takip eden bir film gibi aksın.`
  : 'Her sahne için tek bir güçlü görsel tarif et.'}
HİKÂYE YAPISI (izleyici sonuna kadar kalsın):
1. sahne: En şaşırtıcı iddia ya da soru. Cevabı HEMEN verme, merak bırak.
2-${(opts.sceneCount || 7) - 2}. sahneler: Gerilimi artır; her sahne yeni, daha ilginç bir ayrıntı eklesin ("ama asıl ilginç olan...", "sonra her şey değişti...").
Sondan bir önceki sahne: Beklenmedik dönüş.
Son sahne: İlk sahnedeki merakı cevapla, ilk cümleye geri bağlan ve tek bir kolay soruyla bitir.
on_screen_text: SADECE 1. sahnede dolu olsun (en fazla 6 kelimelik kanca başlığı, örn. "A keeper with 131 goals?"). Diğer sahnelerde boş bırak.
${opts.hint ? `BU SEFERKİ ÖZEL İSTEK: ${opts.hint}` : ''}

Daha önce yapılan videolar (bunları TEKRARLAMA, yeni ve farklı bir konu seç):
${avoid}

Gerçeğe dayalı bilgi ver, uydurma rakam ve alıntı kullanma. Telif hakkı olan karakter, marka logosu veya gerçek kişi görseli tarif etme.
video_plan aracıyla planı döndür.`;

  if (useNim()) {
    let ask = prompt.replace('video_plan aracıyla planı döndür.', 'Planı JSON olarak döndür.'), plan, why = '';
    for (let i = 0; i < 3; i++) {
      plan = normalizePlan(await nimJSON(ask, planSchema, { maxTokens: 6000 }));
      const words = (plan?.scenes || []).reduce((n, s) => n + String(s.narration || '').split(/\s+/).filter(Boolean).length, 0);
      if (!plan?.scenes?.length) why = 'Plan sahnesiz geldi';
      else if (opts.format === 'short' && words < 65 && i < 2) why = `Seslendirme çok kısa (${words} kelime)`;
      else return plan;
      console.warn(`Plan denemesi ${i + 1}: ${why}`);
      ask += `\n\nÖNCEKİ DENEME REDDEDİLDİ: ${why}. "scenes" dizisinde ${opts.sceneCount || 7} sahne olsun, toplam narration 75-95 kelime olsun.`;
    }
    throw new Error(why);
  }
  const res = await api().messages.create({
    model: MODEL(),
    max_tokens: 8000,
    tools: [{ name: 'video_plan', description: 'Videonun tam planı', input_schema: planSchema }],
    tool_choice: { type: 'tool', name: 'video_plan' },
    messages: [{ role: 'user', content: prompt }]
  });
  const block = res.content.find((b) => b.type === 'tool_use');
  if (!block) throw new Error('Claude plan döndürmedi');
  return block.input;
}

// Hazır bir video için sadece başlık/açıklama/etiket yazar ("sadece paylaş" kanalları)
export async function writeMetadata(ch, { fileName, format, notes }) {
  if (MOCK) return { title: `${ch.name} — ${fileName}`, description: 'Demo açıklama #demo', tags: ['demo'] };
  if (useNim()) {
    return nimJSON(`"${ch.name}" kanalı (${ch.topic}) için bir ${format === 'short' ? 'Shorts' : 'uzun'} video yayınlanacak.
Dosya adı: ${fileName}
${notes ? `Not: ${notes}` : ''}
Önceki başlıklar: ${(ch._recent || []).join(' | ') || 'yok'}
40-60 karakterlik, merak uyandıran ama yanıltıcı olmayan bir başlık, 1-2 cümlelik kısa açıklama (en fazla 3 hashtag) ve etiketler yaz. Dil: ${ch.language === 'en' ? 'İngilizce' : 'Türkçe'}.`,
      { type: 'object', properties: { title: { type: 'string' }, description: { type: 'string' }, tags: { type: 'array', items: { type: 'string' } } }, required: ['title', 'description', 'tags'] }, { maxTokens: 2000 });
  }
  const res = await api().messages.create({
    model: MODEL(),
    max_tokens: 2000,
    tools: [{
      name: 'metadata',
      description: 'YouTube başlık, açıklama ve etiketleri',
      input_schema: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          description: { type: 'string' },
          tags: { type: 'array', items: { type: 'string' } }
        },
        required: ['title', 'description', 'tags']
      }
    }],
    tool_choice: { type: 'tool', name: 'metadata' },
    messages: [{
      role: 'user',
      content: `"${ch.name}" kanalı (${ch.topic}) için bir ${format === 'short' ? 'Shorts' : 'uzun'} video yayınlanacak.
Dosya adı: ${fileName}
${notes ? `Not: ${notes}` : ''}
Önceki başlıklar: ${(ch._recent || []).join(' | ') || 'yok'}
Tıklanma oranı yüksek ama yanıltıcı olmayan bir başlık, SEO uyumlu açıklama ve etiketler yaz. Dil: ${ch.language === 'en' ? 'İngilizce' : 'Türkçe'}.`
    }]
  });
  return res.content.find((b) => b.type === 'tool_use').input;
}

// Claude'un kendi çizdiği SVG kareleri (Gemini görseli kullanılmayan kanallar için)
export async function svgFrame(ch, scene, { width, height, index }) {
  const content = `${width}x${height} boyutunda, YouTube Shorts videosu için tek bir SVG sahne illüstrasyonu çiz.
Kanal: ${ch.name}, ana renk ${ch.color || '#ff3b30'}. Sahne ${index + 1}.
Sahne tarifi: ${scene.visual_prompt}
Kurallar:
- HİÇBİR YAZI, harf, rakam, etiket, başlık, logo YOK. (Yazılar videoya ayrıca ekleniyor.) <text> etiketi KULLANMA.
- Sinematik, katmanlı bir illüstrasyon: arka plan için radial/linear gradient, ön-orta-arka plan katmanları, ışık huzmeleri, sis, parlama (feGaussianBlur ile glow), derinlik hissi.
- Ana nesne ekranın üst %65'inde ve büyük olsun; alt %30'u sade bırak (altyazı oraya gelecek).
- Gerçek kişi, yüz, takım arması, telifli karakter çizme. Siluet, nesne, mekân kullan.
- Harici resim veya font bağlama, script kullanma.
Sadece <svg ...>...</svg> döndür, başka hiçbir şey yazma.`;
  let text;
  if (useNim()) text = await nim(content, { maxTokens: 6000, temperature: 0.5 });
  else {
    const res = await api().messages.create({ model: MODEL(), max_tokens: 6000, messages: [{ role: 'user', content }] });
    text = res.content.map((b) => b.text || '').join('');
  }
  const m = text.match(/<svg[\s\S]*<\/svg>/i);
  if (!m) throw new Error('Model SVG döndürmedi');
  return m[0];
}

function mockPlan(ch, opts) {
  const n = opts.format === 'short' ? 4 : 6;
  return {
    title: `[DEMO] ${ch.name} #${Math.floor(Math.random() * 900 + 100)}${opts.format === 'short' ? ' #Shorts' : ''}`,
    description: `Bu bir demo videodur. Gerçek anahtarlar girildiğinde Claude burayı yazar.\n\n#${ch.id} #demo`,
    tags: ['demo', ch.id],
    thumbnail_text: 'DEMO',
    scenes: Array.from({ length: n }, (_, i) => ({
      narration: `Bu ${ch.name} kanalı için demo sahne ${i + 1}. Gerçek modda burada Claude'un yazdığı metin okunur.`,
      visual_prompt: `demo scene ${i + 1}`,
      on_screen_text: `SAHNE ${i + 1}`
    }))
  };
}

// ---------------- Retro piksel quiz ("nadir cevap = büyük gol") ----------------
const quizSchema = {
  type: 'object',
  properties: {
    title: { type: 'string' }, description: { type: 'string' }, tags: { type: 'array', items: { type: 'string' } },
    prompt: { type: 'string', description: 'Quiz sorusu, en fazla 40 karakter. Örn: Name a Ballon d\'Or winner' },
    intro: { type: 'string', description: 'Açılış cümlesi (seslendirilecek), 8-16 kelime. Selam/hoş geldin/kanal adı YOK; doğrudan meydan okuma, örn. "Only real fans can name the rarest Ballon d Or winner."' },
    answers: { type: 'array', items: { type: 'object', properties: {
      name: { type: 'string' }, tier: { type: 'string', enum: ['tapin', 'volley', 'curler', 'topbins'] },
      line: { type: 'string', description: 'Bu cevap için seslendirilecek kısa, esprili cümle (8-16 kelime). Cevabın adıyla başlasın.' } }, required: ['name', 'tier', 'line'] } },
    outro: { type: 'string', description: 'Kapanış: izleyiciye kendi en nadir cevabını yorumlara yazmasını söyle (8-14 kelime)' }
  },
  required: ['title', 'description', 'tags', 'prompt', 'intro', 'answers', 'outro']
};
const POINTS = { tapin: 10, volley: 25, curler: 50, topbins: 100 };

export async function quizPlan(ch, opts = {}) {
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const prompt = `Sen "${ch.name}" YouTube Shorts kanalı için retro piksel oyun tarzında bir futbol quizi yazıyorsun. Dil: İngilizce.
KONSEPT: Bir soru sorulur (örn. "Name a Ballon d'Or winner"). Cevaplar en bilinenden en az bilinene doğru sıralanır.
Bilinen cevap kolay bir gol (tapin, +10), daha az bilinen volley (+25), az bilinen curler (+50), çok nadir ama DOĞRU cevap top bins (+100).
KURALLAR:
- Konu: ${ch.quizTopic || ch.topic}. Soru net ve tek bir kurala dayalı olsun; cevaplar %100 doğru ve kontrol edilebilir olsun. Emin olmadığın cevabı yazma.
- 5 cevap: 1 tapin, 1 volley, 1-2 curler, 1-2 topbins, sırası tapin→topbins.
- line: cevabın adıyla başlayan, kısa ve esprili cümle; sadece doğru, bilinen bilgiler.
- title: 40-60 karakter, merak uyandıran (örn. "Only real fans know the 100-point answer"), sonuna #Shorts.
- description: 1-2 cümle + en fazla 3 hashtag.
Daha önce yapılan videolar (aynı soruyu TEKRARLAMA):
${avoid}`;
  let plan;
  for (let i = 0; i < 3; i++) {
    plan = await nimJSON(prompt, quizSchema, { maxTokens: 3000 });
    if (Array.isArray(plan?.answers) && plan.answers.length >= 3 && plan.prompt) break;
  }
  if (!plan?.answers?.length) throw new Error('Quiz planı eksik geldi');
  // Doğrulama: her cevabı ayrı bir çağrıda kontrol et, yanlışları at
  const check = await nimJSON(`Soru: "${plan.prompt}". Aşağıdaki her isim için, bu kişinin/öğenin soruya GERÇEKTEN uyup uymadığını kontrol et. Emin değilsen false de.
${plan.answers.map((a, i) => `${i + 1}. ${a.name}`).join('\n')}`,
    { type: 'object', properties: { results: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, correct: { type: 'boolean' } }, required: ['name', 'correct'] } } }, required: ['results'] },
    { maxTokens: 1500, temperature: 0.1 });
  const ok = new Set((check?.results || []).filter((r) => r.correct === true).map((r) => String(r.name).toLowerCase().trim()));
  const answers = plan.answers.filter((a) => ok.has(String(a.name).toLowerCase().trim()) && POINTS[a.tier]);
  if (answers.length < 3) throw new Error(`Quiz doğrulamadan geçemedi (${answers.length} doğru cevap)`);
  const order = ['tapin', 'volley', 'curler', 'topbins'];
  answers.sort((a, b) => order.indexOf(a.tier) - order.indexOf(b.tier));
  return { ...plan, answers: answers.slice(0, 5).map((a) => ({ ...a, points: POINTS[a.tier] })) };
}

// ---------------- İnteraktif piksel RPG dizisi ----------------
export const RPG_SCENES = ['village', 'forest', 'night_town', 'dungeon', 'cave', 'castle', 'arena', 'beach'];
export const RPG_NPCS = ['old_man', 'knight', 'merchant', 'wizard', 'slime', 'cat', 'rival'];

export async function rpgEpisode(ch, series) {
  const eps = series.episodes || [];
  const last = eps[eps.length - 1];
  const memory = eps.slice(-6).map((e) => `Bölüm ${e.n}: ${e.summary} Seçim: A) ${e.choice.a} / B) ${e.choice.b} → izleyiciler ${e.picked || '?'} seçti.`).join('\n') || '(ilk bölüm)';
  const schema = {
    type: 'object',
    properties: {
      title: { type: 'string', description: '40-60 karakter, "Episode N" içersin, merak uyandırsın, sonuna #Shorts' },
      description: { type: 'string', description: '1-2 cümle + "Comment A or B" + en fazla 3 hashtag' },
      tags: { type: 'array', items: { type: 'string' } },
      beats: { type: 'array', items: { type: 'object', properties: {
        scene: { type: 'string', enum: RPG_SCENES }, speaker: { type: 'string', description: 'NARRATOR, ' + series.hero + ' ya da NPC adı (örn. OLD MAN)' },
        npc: { type: 'string', enum: [...RPG_NPCS, 'none'] }, line: { type: 'string', description: '8-22 kelime, İngilizce' } }, required: ['scene', 'speaker', 'npc', 'line'] } },
      choice: { type: 'object', properties: { question: { type: 'string', description: 'En fazla 6 kelime, örn. What should Kai do?' }, a: { type: 'string', description: 'En fazla 7 kelime' }, b: { type: 'string', description: 'En fazla 7 kelime' } }, required: ['question', 'a', 'b'] },
      summary: { type: 'string', description: 'Bu bölümün 2 cümlelik özeti (dizi hafızası için, Türkçe olabilir)' }
    },
    required: ['title', 'description', 'tags', 'beats', 'choice', 'summary']
  };
  const prompt = `"${series.title}" adlı interaktif retro piksel RPG Shorts dizisinin ${eps.length + 1}. bölümünü yaz. Kanal: ${ch.name}. Dil: İngilizce.
DÜNYA: ${series.world}
KAHRAMAN: ${series.hero} (${series.heroDesc})
ŞİMDİYE KADAR:
${memory}
${last ? `BU BÖLÜM, izleyicilerin seçtiği "${last.picked === 'B' ? last.choice.b : last.choice.a}" seçeneğinin SONUCUYLA başlasın (ilk replikte bunu açıkça göster).` : 'İlk bölüm: kahramanı ve büyük gizemi 1-2 replikte tanıt, hemen bir olaya gir.'}
KURALLAR:
- 5-7 replik (beats). İlk replik çok çarpıcı bir kanca olsun. Her replik kısa ve sesli okunacak.
- Gerilim artsın; sonda iki ilginç ve gerçekten farklı sonuca gidecek seçenek (A/B) sun, ikisi de cazip olsun.
- Tamamen özgün dünya ve karakterler; gerçek oyun, marka ya da telifli karakter adı KULLANMA. Şiddet çocuk dostu seviyede.
- npc: sahnede kahramanla birlikte görünen karakter (yoksa "none"). speaker NPC ise npc o karakter olsun.`;
  let ep;
  for (let i = 0; i < 3; i++) {
    ep = await nimJSON(prompt, schema, { maxTokens: 3000 });
    if (Array.isArray(ep?.beats) && ep.beats.length >= 3 && ep.choice?.a && ep.choice?.b) break;
  }
  if (!ep?.beats?.length || !ep.choice) throw new Error('RPG bölümü eksik geldi');
  ep.beats = ep.beats.slice(0, 8).map((b) => ({ ...b, scene: RPG_SCENES.includes(b.scene) ? b.scene : 'village', npc: RPG_NPCS.includes(b.npc) ? b.npc : null }));
  return ep;
}

// ---------------- Piksel hikâye (anlatıcı + büyük bilgi kartı) ----------------
export async function pixelStory(ch, opts = {}) {
  const scenes = [...RPG_SCENES, 'stadium'];
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const schema = {
    type: 'object',
    properties: {
      title: { type: 'string', description: '40-60 karakter, merak uyandıran, dürüst, sonuna #Shorts' },
      description: { type: 'string', description: '1-2 cümle + en fazla 3 hashtag' },
      tags: { type: 'array', items: { type: 'string' } },
      beats: { type: 'array', items: { type: 'object', properties: {
        scene: { type: 'string', enum: scenes },
        card: { type: 'string', description: 'Ekranda kocaman duracak 1-3 kelime ya da sayı (en fazla 14 karakter), örn. "20 YEARS", "131 GOALS", "SECRET ROOM"' },
        line: { type: 'string', description: 'Anlatıcının bu sahnede okuyacağı 10-18 kelime' } }, required: ['scene', 'card', 'line'] } }
    },
    required: ['title', 'description', 'tags', 'beats']
  };
  const prompt = `"${ch.name}" YouTube Shorts kanalı için retro piksel tarzında anlatımlı bir bilgi videosu yaz. Dil: İngilizce.
KANAL KONUSU: ${ch.topic}
ÜSLUP: ${ch.style || 'doğal'}
${ch.instructions ? `KANAL KURALLARI:\n${ch.instructions}\n` : ''}
YAPI (izleyici sonuna kadar kalsın): 6-7 sahne, toplam 75-95 kelime.
1. sahne: en şaşırtıcı iddia ya da soru, cevabı verme. Ortadaki sahneler: her biri yeni ve daha ilginç bir ayrıntı. Sondan bir önceki: dönüş. Son sahne: cevabı ver, başa bağla, tek kolay soruyla bitir.
card: o sahnenin en önemli sayısı ya da anahtar kelimesi (ekranda kocaman yazacak). Her sahnede farklı olsun.
scene: sahnenin geçtiği piksel mekân (${scenes.join(', ')}). ${ch.id === 'goallore' ? 'Futbol konularında çoğunlukla stadium kullan.' : 'Konuya uygun mekânlar seç, sık sık değiştir.'}
Sadece doğru, kontrol edilebilir bilgi. Uydurma sayı ya da alıntı YOK.
Daha önce yapılan videolar (TEKRARLAMA):
${avoid}`;
  let plan, why = '';
  for (let i = 0; i < 3; i++) {
    plan = await nimJSON(prompt + (why ? `\n\nÖNCEKİ DENEME REDDEDİLDİ: ${why}` : ''), schema, { maxTokens: 3000 });
    const words = (plan?.beats || []).reduce((n, b) => n + String(b.line || '').split(/\s+/).filter(Boolean).length, 0);
    if (!plan?.beats?.length) why = 'sahne yok';
    else if (words < 60 && i < 2) why = `çok kısa (${words} kelime), 75-95 kelime yaz`;
    else break;
  }
  if (!plan?.beats?.length) throw new Error('Piksel hikâye planı boş geldi');
  plan.beats = plan.beats.slice(0, 8).map((b) => ({ scene: scenes.includes(b.scene) ? b.scene : (ch.id === 'goallore' ? 'stadium' : 'village'), card: String(b.card || '').slice(0, 16), line: b.line }));
  return plan;
}

// ---------------- 3D gerilim dizisi ----------------
export const H3D = {
  sets: ['bedroom', 'hallway', 'street_night', 'forest_night'],
  shots: ['wide', 'closeup', 'door', 'window', 'pov', 'over_shoulder', 'phone'],
  poses: ['in_bed', 'sitting', 'standing', 'walking', 'hiding'],
  events: ['none', 'phone_buzz', 'door_open', 'knock', 'flicker', 'lights_out', 'figure'],
};
export const MOODS = ['calm', 'uneasy', 'whisper', 'panic', 'shock'];
export async function horrorEpisode(ch, series) {
  const eps = series.episodes || [];
  const last = eps[eps.length - 1];
  const memory = eps.slice(-6).map((e) => `Bölüm ${e.n}: ${e.summary} Seçim: A) ${e.choice.a} / B) ${e.choice.b} → izleyiciler ${e.picked || '?'} seçti.`).join('\n') || '(ilk bölüm)';
  const schema = {
    type: 'object',
    properties: {
      title: { type: 'string', description: '40-60 karakter, "Episode N" ya da "Part N" içersin, merak uyandırsın, sonuna #Shorts' },
      description: { type: 'string', description: '1-2 cümle + "Comment A or B" + en fazla 3 hashtag' },
      tags: { type: 'array', items: { type: 'string' } },
      beats: { type: 'array', items: { type: 'object', properties: {
        set: { type: 'string', enum: H3D.sets }, shot: { type: 'string', enum: H3D.shots }, pose: { type: 'string', enum: H3D.poses },
        event: { type: 'string', enum: H3D.events }, mood: { type: 'string', enum: MOODS, description: 'Bu cümlenin nasıl söyleneceği: calm (sakin anlatım), uneasy (tedirgin), whisper (fısıltı, saklanırken/sessiz anlarda), panic (hızlı, titrek, korku anı), shock (ani irkilme)' }, line: { type: 'string', description: 'Kahramanın kendi ağzından, yaşadığını anlatır gibi birinci tekil şahıs, geçmiş zaman, 8-18 kelime, İngilizce' },
        phone_text: { type: 'string', description: 'Sadece shot=phone ise: telefonda görünen kısa mesaj (en fazla 12 kelime), yoksa boş' } },
        required: ['set', 'shot', 'pose', 'event', 'line'] } },
      choice: { type: 'object', properties: { question: { type: 'string', description: 'En fazla 6 kelime, örn. What should I do?' }, a: { type: 'string', description: 'En fazla 7 kelime' }, b: { type: 'string', description: 'En fazla 7 kelime' } }, required: ['question', 'a', 'b'] },
      summary: { type: 'string', description: 'Bu bölümün 2 cümlelik özeti (dizi hafızası, Türkçe olabilir)' }
    },
    required: ['title', 'description', 'tags', 'beats', 'choice', 'summary']
  };
  const prompt = `"${series.title}" adlı interaktif 3D low-poly GERİLİM dizisinin ${eps.length + 1}. bölümünü yaz. Dil: İngilizce. Anlatıcı kahramanın KENDİSİ: olayı bizzat yaşamış biri gibi, birinci tekil şahısla ve geçmiş zamanla anlatıyor ("I was home alone that night...", "I swear I heard..."). Duyusal ayrıntılar (ses, soğuk, nefes, ışık) ve kendi korkusunu anlatsın; izleyiciyle konuşur gibi samimi olsun.
ÖNCÜL: ${series.premise}
KAHRAMAN: ${series.hero} (${series.heroDesc})
ŞİMDİYE KADAR:
${memory}
${last ? `Bölüm, izleyicilerin seçtiği "${last.picked === 'B' ? last.choice.b : last.choice.a}" seçeneğinin SONUCUYLA başlasın.` : 'İlk bölüm: ilk cümle direkt tuhaf olayla başlasın (selam, tanıtım yok).'}
KURALLAR:
- SES PERFORMANSI: anlatıcı olayı yeniden yaşıyormuş gibi konuşsun. Her sahneye mood ver: başta calm/uneasy, saklanma ve sessizlik anlarında whisper, kaçış/korku zirvesinde panic, ani olaylarda (figure, knock, lights_out) shock. Cümlelerde nefes alır gibi duraklamalar olsun: '...' ve kısa kesik parçalar kullan (örn. "I froze. Someone... was breathing. Right behind the door."). Bölüm boyunca en az 3 farklı mood olsun.
- 6-8 sahne (beats). Her sahne 1 kısa cümle. Gerilim adım adım artsın; en korkutucu an sona yakın.
- Korku gerilim/gizem düzeyinde: kan, şiddet, ölüm YOK. 13+ izleyici için uygun.
- Görsel dil: set/shot/pose/event alanlarını anlatıma uygun seç. "figure" olayı (karanlık siluet) bölüm başına en fazla 2 kez. phone shot'ında phone_text yaz.
- Son: iki farklı, cazip seçenek (A/B). Seçimler gerçekten hikâyeyi değiştirecek türden olsun.
- Gerçek marka, kişi, telifli karakter KULLANMA.`;
  let ep;
  for (let i = 0; i < 3; i++) {
    ep = await nimJSON(prompt, schema, { maxTokens: 3000 });
    if (Array.isArray(ep?.beats) && ep.beats.length >= 4 && ep.choice?.a && ep.choice?.b) break;
  }
  if (!ep?.beats?.length || !ep.choice) throw new Error('3D bölüm eksik geldi');
  const pick = (v, list, d) => (list.includes(v) ? v : d);
  ep.beats = ep.beats.slice(0, 9).map((b) => ({ set: pick(b.set, H3D.sets, 'bedroom'), shot: pick(b.shot, H3D.shots, 'wide'), pose: pick(b.pose, H3D.poses, b.set === 'bedroom' ? 'in_bed' : 'standing'),
    event: pick(b.event, H3D.events, 'none'), mood: pick(b.mood, MOODS, 'calm'), line: String(b.line || ''), phone_text: b.shot === 'phone' ? String(b.phone_text || '').slice(0, 90) : '' }));
  const hk = await boostHook(ep.beats[0].line, { context: ep.beats.slice(0, 4).map((b) => b.line).join(' '), voice: 'first-person horror narrator (I/me), tense, whispered, short broken sentences with ...' });
  ep.beats[0].line = hk.line; ep.hookScore = hk.score;
  return ep;
}

// Tek bölümlük, sonu bağlanan korku hikâyesi (dizi oyu gelmezse yedek video)
export async function horrorOneShot(ch, opts = {}) {
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const schema = {
    type: 'object',
    properties: {
      title: { type: 'string', description: '40-60 karakter, birinci şahıs merak uyandıran başlık (örn. "I heard knocking from inside my closet"), "Part" YOK, sonuna #Shorts' },
      description: { type: 'string', description: '1-2 cümle + "Would you have stayed?" gibi yorum sorusu + en fazla 3 hashtag' },
      tags: { type: 'array', items: { type: 'string' } },
      beats: { type: 'array', items: { type: 'object', properties: {
        set: { type: 'string', enum: H3D.sets }, shot: { type: 'string', enum: H3D.shots }, pose: { type: 'string', enum: H3D.poses },
        event: { type: 'string', enum: H3D.events }, mood: { type: 'string', enum: MOODS, description: 'calm / uneasy / whisper / panic / shock' }, line: { type: 'string', description: 'Birinci tekil şahıs, geçmiş zaman, 8-18 kelime, İngilizce' },
        phone_text: { type: 'string', description: 'Sadece shot=phone ise kısa mesaj (en fazla 12 kelime), yoksa boş' } },
        required: ['set', 'shot', 'pose', 'event', 'line'] } }
    },
    required: ['title', 'description', 'tags', 'beats']
  };
  const prompt = `"${opts.label || 'NIGHT STORIES'}" adlı hikâye antolojisi için TEK BÖLÜMLÜK, başı ve sonu olan kısa bir 3D low-poly hikâye yaz. TÜR: ${opts.genre || 'gerilim'}. Dil: İngilizce. Ana dizinin (${opts.seriesTitle || '3:17 AM'}) karakterleriyle İLGİSİZ, bağımsız bir hikâye; o dizinin konusunu (3:17 mesajları) KULLANMA.
Anlatıcı olayı bizzat yaşamış biri: birinci tekil şahıs, geçmiş zaman ("I was babysitting alone that night...", "I swear the door was locked..."). Duyusal ayrıntılar (ses, soğuk, nefes, ışık) ve kendi korkusu; samimi, izleyiciyle konuşur gibi.
SES PERFORMANSI: anlatıcı olayı yeniden yaşıyormuş gibi konuşsun. Her sahneye mood ver: başta calm/uneasy, saklanma ve sessizlik anlarında whisper, kaçış/korku zirvesinde panic, ani olaylarda (figure, knock, lights_out) shock. Cümlelerde nefes alır gibi duraklamalar olsun: '...' ve kısa kesik parçalar kullan (örn. "I froze. Someone... was breathing. Right behind the door."). Bölüm boyunca en az 3 farklı mood olsun.
YAPI: 7-9 sahne, her sahne 1 kısa cümle. 1. cümle direkt tuhaf olayla başlasın (selam yok). Gerilim adım adım artsın. Son 2 sahnede akılda kalan bir DÖNÜŞ (twist) olsun ve hikâye BİTSİN; son cümle ürpertici bir kapanış.
Mekânlar sadece şunlar olabilir: yatak odası, koridor, gece sokak, gece orman. Kahraman yalnız bir genç.
Merak ve gerilim olsun ama kan, şiddet, ölüm YOK. 13+ uygun. Gerçek marka, kişi, telifli karakter YOK. Bilinen hikâyeleri/creepypasta'ları kopyalama, özgün olsun.
"figure" olayı en fazla 2 kez. phone shot'ında phone_text yaz.
Daha önce yapılanlar (TEKRARLAMA):
${avoid}`;
  let ep;
  for (let i = 0; i < 3; i++) {
    ep = await nimJSON(prompt, schema, { maxTokens: 3000 });
    if (Array.isArray(ep?.beats) && ep.beats.length >= 5) break;
  }
  if (!ep?.beats?.length) throw new Error('Tek bölümlük hikâye eksik geldi');
  const pick = (v, list, d) => (list.includes(v) ? v : d);
  ep.beats = ep.beats.slice(0, 10).map((b) => ({ set: pick(b.set, H3D.sets, 'bedroom'), shot: pick(b.shot, H3D.shots, 'wide'), pose: pick(b.pose, H3D.poses, b.set === 'bedroom' ? 'in_bed' : 'standing'),
    event: pick(b.event, H3D.events, 'none'), mood: pick(b.mood, MOODS, 'calm'), line: String(b.line || ''), phone_text: b.shot === 'phone' ? String(b.phone_text || '').slice(0, 90) : '' }));
  const hk = await boostHook(ep.beats[0].line, { context: ep.beats.slice(0, 4).map((b) => b.line).join(' '), voice: 'first-person horror narrator (I/me), tense, whispered, short broken sentences with ...' });
  ep.beats[0].line = hk.line; ep.hookScore = hk.score;
  return ep;
}

export async function nimText(prompt, opts = {}) { return nim(prompt, { maxTokens: 2000, temperature: 0.4, ...opts }); }

// ---------------- KANCA GÜÇLENDİRME ----------------
// İlk cümle hookscore.py ile puanlanır (yt-script skill'i, MIT, Jake Schincariol). Zayıfsa model aynı bilgilerle
// 6 alternatif yazar; yeni sayı/ölüm kelimesi eklemeyen en yüksek puanlı seçilir. Hedef: 62+.
import { spawnSync as _hkSpawn } from 'node:child_process';
import _hkFs from 'node:fs';
import _hkOs from 'node:os';
import _hkPath from 'node:path';
import { fileURLToPath as _hkUrl } from 'node:url';
const HOOK_PY = _hkPath.resolve(_hkPath.dirname(_hkUrl(import.meta.url)), '..', 'tools', 'hookscore', 'hookscore.py');
const HOOK_TIP = { SPECIFICITY: 'bir sıfat yerine yıl, yer ya da somut bir ayrıntı koy', ADDRESS: 'ilk 6 kelimede izleyiciye "you" diye seslen', STAKES: 'neyin tehlikede olduğunu ya da ters giden şeyi söyle', CURIOSITY: 'kendi sorusunu cevaplayan yarıyı kes; "but / why / how / nobody" ile kapanmayan bir soru bırak', BREVITY: '9-24 kelime' };
export function scoreHooks(lines) {
  const f = _hkPath.join(_hkOs.tmpdir(), `hooks_${process.pid}_${Date.now()}.txt`);
  _hkFs.writeFileSync(f, lines.map((l) => String(l).replace(/\s+/g, ' ').trim()).join('\n'));
  const r = _hkSpawn(process.env.PYTHON_BIN || 'python3', ['-I', HOOK_PY, '--json', f], { encoding: 'utf8' });
  _hkFs.rmSync(f, { force: true });
  try { return JSON.parse(r.stdout); } catch { return []; }
}
export async function boostHook(first, { context = '', voice = '', hide = '', min = 62, rounds = 3 } = {}) {
  first = String(first || '').trim(); if (!first) return { line: first, score: 0 };
  const digits = (t) => new Set(String(t).match(/\d+/g) || []);
  const okDigits = digits(first + ' ' + context);
  const BAD = /\b(die|dies|died|dying|dead|death|kill|killed|blood|murder)\b/i;
  const NUMW = /\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|hundred|thousand|million|billion|dozens?|half)\b/gi;
  const src = (first + ' ' + context).toLowerCase();
  const okNumW = new Set((src.match(NUMW) || []).map((x) => x.toLowerCase()));
  const caps = (t) => (t.match(/(?<=\s)[A-Z][a-zA-Z']+/g) || []).map((x) => x.replace(/'s$/, '').toLowerCase());
  const ok = (c) => { const w = c.split(/\s+/).length; if (w < 7 || w > 28) return false; for (const d of digits(c)) if (!okDigits.has(d)) return false;
    for (const n of (c.match(NUMW) || [])) if (!okNumW.has(n.toLowerCase())) return false;           // "five", "eight" gibi yazıyla sayı uydurmasın
    for (const n of caps(c)) if (!src.includes(n) && !['i', 'you', 'but', 'and', 'why', 'how', 'what', 'nobody', 'if', 'then', 'one', 'am', 'pm'].includes(n)) return false; // yeni isim/yer uydurmasın
    if (BAD.test(c) && !BAD.test(first)) return false; if (hide && c.toLowerCase().includes(hide.toLowerCase())) return false;
    return !/in today's video|welcome|subscribe|won'?t believe|wouldn'?t believe|the secret|tell(s)? (another|a different) story|mind[- ]blowing|insane|crazy/i.test(c); };
  const tried = [];
  let all = scoreHooks([first]); let best = all[0] ? { line: first, score: all[0].verdict, panel: all[0] } : { line: first, score: 0 };
  const startScore = best.score;
  for (let r = 0; r < rounds && best.score < min; r++) {
    const weak = best.panel ? Object.entries(best.panel.properties).sort((a, b) => a[1] - b[1]).slice(0, 2).map(([k]) => HOOK_TIP[k]).join('; ') : '';
    const txt = await nim(`Bir YouTube Shorts/video açılış cümlesini (kanca) güçlendir. İngilizce.
MEVCUT AÇILIŞ: "${best.line}"
BAĞLAM (sadece buradaki bilgiler kullanılabilir): ${context}
SES: ${voice}
ZAYIF YANLARI: ${weak}
${tried.length ? `ŞİMDİYE KADARKİ EN İYİLER (puan/100, bunları GEÇ): ${tried.sort((a, b) => b.score - a.score).slice(0, 3).map((t) => `${t.score}: "${t.line}"`).join(' | ')}` : ''}
YÜKSEK PUAN ALAN KALIPLAR: "You have never heard of [somut şey], but in [yıl] it really happened... and nobody knew why." / "Why did [somut olay] happen in [yer], and why did nobody stop it?" / "If you [somut durum], you would [somut sonuç]... but that is exactly what happened in [yıl]." / bağlamdaki gerçek bir sayıyla açılış + "but".
YASAK (boş vaat): "you won't believe", "the secret", "the stats tell another story", "insane", "crazy", "mind-blowing". Her alternatif bağlamdan en az bir SOMUT ayrıntı (yıl, yer, sayı, nesne) içersin.
Kurallar: 6 farklı alternatif yaz, her biri ayrı satırda, 10-22 kelime. Aynı olayı/anı anlatsın, sonucu tam vermesin, izleyicinin "sonra ne oldu?" diye merak edeceği bir boşluk açsın. Farklı yollar dene: imkânsız gibi duran gerçek, soru, "you" ile doğrudan hitap, tehlike/risk, somut yıl+yer. YENİ SAYI ya da bilgi UYDURMA (bağlamda olmayan sayı yazma). Ölüm/kan kelimesi yok. Selam, "in today's video", abone çağrısı yok.${hide ? ` "${hide}" adını SÖYLEME.` : ''} Sadece 6 satırı yaz, numara ve tırnak yok.`, { maxTokens: 900, temperature: 0.9 });
    const cands = String(txt).split(/\n+/).map((l) => l.replace(/^\s*(?:\d+[.)]|[-*•])\s*/, '').replace(/^["']|["']$/g, '').trim()).filter(ok);
    if (!cands.length) continue;
    for (const s of scoreHooks(cands)) { tried.push({ line: s.hook, score: s.verdict }); if (s.verdict > best.score) best = { line: s.hook, score: s.verdict, panel: s }; }
  }
  console.log(`  kanca: ${startScore} -> ${best.score} | ${best.line}`);
  return best;
}

// ---------------- HUMANIZER: açıklamalardaki yapay zekâ izlerini temizle ----------------
// Kurallar blader/humanizer skill'inden (MIT) özetlendi. Sayı, isim, iddia ve hashtag değişmez; değişmezse orijinal kalır.
export async function humanizeDesc(text, { title = '', hide = '' } = {}) {
  const orig = String(text || '').trim(); if (!orig || useNim() === false) return orig;
  const tags = (orig.match(/#[\p{L}\p{N}_]+/gu) || []);
  const body = orig.replace(/#[\p{L}\p{N}_]+/gu, '').replace(/[ \t]+\n/g, '\n').trim();
  if (body.split(/\s+/).length < 6) return orig;
  for (let attempt = 0; attempt < 2; attempt++) try {
    const out = String(await nim((attempt ? 'STRICT: use ONLY facts, names and places already in the TEXT. Remove AI phrases, do not explain anything new.\n' : '') + `Rewrite this YouTube description so it reads like a person wrote it, not an AI. Keep what it says.
Video title (do not repeat it): ${title}
RULES: Start with the most concrete, surprising detail. Cut "not just X, but Y" contrasts nobody argued, one-line morals ("Let that sink in", "This matters because"), staged run-ups ("Here's the thing", "Get ready"), forced lists of three, sales words (incredible, mind-blowing, unforgettable, journey, epic), stock AI words (delve, testament, tapestry, landscape, unravel, intricate, pivotal, showcase), stacked hedges, decorative emojis and dashes as connectors. Keep every name, date, number, claim and the final question or call to action. Do NOT add facts or numbers. Do NOT add hashtags.${hide ? ` Never mention "${hide}".` : ''} Plain, friendly English, about the same length as the original. If it is a teaser, keep it a teaser: do not explain the story or give away the ending. Return ONLY the rewritten text.
TEXT:
${body}`, { maxTokens: 600, temperature: attempt ? 0.2 : 0.4 })).replace(/^["'\s]+|["'\s]+$/g, '').replace(/#[\p{L}\p{N}_]+/gu, '').trim();
    const nums = (t) => new Set(t.match(/\d+/g) || []);
    const on = nums(body);
    // yeni bilgi eklemesin: orijinalde ve başlıkta olmayan içerik kelimeleri en fazla %20 olabilir
    const W = (t) => (t.toLowerCase().match(/[a-z']{4,}/g) || []).map((w) => w.replace(/(ing|ed|es|s)$/, ''));
    const known = new Set([...W(body), ...W(title), 'this', 'that', 'what', 'with', 'from', 'about', 'they', 'their', 'there', 'were', 'have', 'your', 'when', 'then', 'just', 'tell', 'comment', 'know', 'story', 'video', 'happen', 'really', 'true']);
    const ow = W(out), fresh = ow.filter((w) => !known.has(w));
    const bw = [...new Set(W(body))].filter((w) => !/^(incredible|journey|mind|blow|testament|delve|epic|unforgettable|ready)/.test(w)), kept = bw.filter((w) => ow.includes(w)).length;
    const why = !out ? 'boş' : out.length < body.length * 0.4 ? 'çok kısa' : out.length > body.length * 1.5 ? 'çok uzun' : [...nums(out)].some((n) => !on.has(n)) ? 'yeni sayı' : (hide && out.toLowerCase().includes(String(hide).toLowerCase())) ? 'gizli adı söylüyor' : /^(here|sure|rewritten)\b/i.test(out) ? 'giriş cümlesi' : (ow.length && fresh.length / ow.length > 0.2) ? `yeni bilgi (${fresh.slice(0, 6).join(', ')})` : (bw.length && kept / bw.length < 0.4) ? 'içerik kayboldu' : '';
    if (why) { console.log(`  humanizer reddedildi (${why})${attempt ? ', orijinal kaldı' : ', tekrar deneniyor'}`); continue; }
    console.log(`  humanizer: ${body.slice(0, 60)}… -> ${out.replace(/\s+/g, ' ')}`);
    return tags.length ? `${out}\n\n${tags.join(' ')}` : out;
  } catch (e) { console.warn('humanizer:', e.message); return orig; }
  return orig;
}

// ---------------- TRUE STORIES: gerçek tarihî olay / etki, sonunda "bu olayın adı ne?" ----------------
export const TS = { sets: ['town', 'city', 'farm', 'office', 'camp', 'harbor'], actions: ['talk', 'announce', 'crowd', 'dance', 'run', 'chase', 'flee', 'animals', 'breed', 'release', 'reward', 'money', 'flood', 'think', 'wide'],
  creatures: ['bird', 'snake', 'rat', 'rabbit'], roles: ['villager', 'official', 'soldier', 'scientist', 'worker'], colors: ['brown', 'white', 'red', 'blue'] };
export async function trueStory(ch, opts = {}) {
  const avoid = (opts.recentAnswers || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const schema = { type: 'object', properties: {
    answer: { type: 'string', description: 'Olayın/etkinin bilinen adı (örn. "The Cobra Effect", "The Great Emu War")' },
    creature: { type: 'string', enum: TS.creatures, description: 'Hikâyede hayvan varsa ana hayvan (yılan/kobra=snake, emu/kuş=bird, fare=rat, tavşan=rabbit); yoksa boş bırak' },
    year: { type: 'string', description: 'Ekranda köşede görünecek yıl/dönem, en fazla 8 karakter (örn. "1932", "1800s")' },
    place: { type: 'string', description: 'Yer (ülke/şehir)' },
    title: { type: 'string', description: '30-55 karakter, Why/How/The ... That kalıbında, olayın ADINI SÖYLEMEYEN merak başlığı (örn. "Why Paying for Dead Snakes Backfired"), sonuna #Shorts' },
    description: { type: 'string', description: '1-2 cümle, olayın adını SÖYLEME, "Did you know this story? 👇" ile bitsin, + en fazla 3 hashtag' },
    tags: { type: 'array', items: { type: 'string' } },
    facts: { type: 'array', items: { type: 'string' }, description: 'Hikâyedeki kontrol edilebilir 3-5 temel bilgi (yıl, yer, sayı), İngilizce' },
    beats: { type: 'array', items: { type: 'object', properties: {
      set: { type: 'string', enum: TS.sets }, action: { type: 'string', enum: TS.actions, description: 'talk=iki kişi konuşur, announce=yetkili kürsüde duyuru, crowd=kalabalık, dance=dans eden kalabalık, run=kaçan insanlar, chase=insanlar arkadan hayvanları KOVALAR (hayvanlar önde kaçar), flee=insanlar hayvanlardan KAÇAR (hayvanlar arkadan gelir), animals=hayvan sürüsü, breed=kafes/kasalarda hayvan yetiştirme, release=kasalardan hayvanları sokağa salma, reward=yetkili birine para/ödül verir, money=para yağmuru/zenginlik, flood=sokağı basan sıvı dalgası, think=düşünen kişi, wide=genel plan' },
      role: { type: 'string', enum: TS.roles }, creature: { type: 'string', enum: TS.creatures, description: 'animals/chase için hayvan; emu/devekuşu=bird' },
      color: { type: 'string', enum: TS.colors, description: 'flood sıvısının rengi (pekmez=brown, süt/kar=white)' },
      card: { type: 'string', description: 'Ekranda büyük yazacak anahtar sayı/kelime, en fazla 18 karakter, olayın adını VERMEDEN (örn. "$1 PER SNAKE")' },
      tone: { type: 'string', enum: ['mystery', 'build', 'hype', 'calm'] },
      line: { type: 'string', description: 'Anlatıcının okuyacağı 9-18 kelime, İngilizce' } }, required: ['set', 'action', 'role', 'card', 'tone', 'line'] } } },
    required: ['answer', 'year', 'title', 'description', 'tags', 'facts', 'beats'] };
  const prompt = `"${ch.name}" YouTube Shorts kanalının TRUE STORIES serisi için 3D animasyonlu, anlatımlı kısa bir hikâye yaz. Dil: İngilizce.
KONU: Gerçek ve iyi belgelenmiş bir "NEDEN/NASIL" mekanizması: adı konmuş bir etki (Cobra Effect, risk compensation, Streisand Effect), akıllıca ya da ters tepen bir çözüm, şaşırtıcı bir tarihî olay ya da bir şeyin neden öyle tasarlandığı. İzleyicinin "haa, demek bu yüzden!" diyeceği bir şey olsun.
KAZANAN YAPI (viral örneklerden çıkarıldı): bir karakterin net bir SORUNU var -> akıllıca ya da tuhaf bir ÇÖZÜM dener -> çözüm GÖRSEL olarak işe yarar gibi görünür -> beklenmedik bir DÖNÜŞ/yan etki ya da şaşırtıcı sonuç -> mekanizmanın bir cümlelik açıklaması. Soyut anlatma, her adımı sahnede bir şey olarak GÖSTER.
BAŞLIK FORMÜLÜ: "Why ...", "How ... ", "The ... That ..." kalıplarından biri; merak boşluğu açsın, cevabı/etkinin adını vermesin (örn. "Why Paying for Dead Snakes Backfired", "How One Bird Beat an Army").
TON: Arkadaşına inanılmaz bir gerçek hikâye anlatır gibi; merak uyandıran, eğlenceli, öğretici. Ders kitabı gibi değil. '...' ile merak duraklamaları kullan.
YAPI: 7-9 sahne, toplam 100-130 kelime (yaklaşık 45-60 sn). 1. sahne: sorunla direkt aç (selam yok, 'In 1902...' gibi kuru tarih açılışı yok; önce sorun). Ortada: çözüm, işe yarıyor gibi görünmesi, dönüş. Sondan bir önceki: mekanizma tek cümleyle. SON sahne MUTLAKA şu anlamda olsun: "This really happened... but do you know what it's called?" (cevap ve yorum çağrısı ondan sonra otomatik eklenecek). OLAYIN ADINI HİÇBİR YERDE SÖYLEME (başlık, açıklama, cümleler, kartlar).
GÖRSEL: HER SAHNENİN action'ı o cümlede anlatılanı BİREBİR göstermeli (ödül teklifi=announce/reward, yetiştirme=breed, serbest bırakma=release, para=money/reward, kaçış=run, insanlar hayvanı kovalıyorsa=chase, hayvanlar insanları kaçırıyorsa=flee, kalabalık=crowd, karar/şaşkınlık=think). Hayvan geçen her sahnede creature doldur. Sahneler sadece şu setlerde geçebilir: ${TS.sets.join(', ')}. Aksiyonları olaya en uygun şekilde seç. Yetkili/hükümet=official, ordu=soldier, araştırmacı=scientist.
DOĞRULUK: Sadece iyi belgelenmiş, gerçek olaylar. Yıl, yer, sayı DOĞRU olsun. Kesin bilmediğin sayıyı ASLA yazma (kartlarda da); sayı yerine kelime kullan ("thousands", "a huge lawsuit"). Abartma yok. Şiddet/kan/ölüm ayrıntısı verme; 13+ uygun. Gerçek kişi adı gerekmiyorsa verme.
Daha önce anlatılan olaylar (TEKRARLAMA):
${avoid}`;
  let plan, why = '';
  for (let i = 0; i < 3; i++) {
    plan = await nimJSON(prompt + (why ? `\n\nÖNCEKİ DENEME REDDEDİLDİ: ${why}` : ''), schema, { maxTokens: 3500 });
    if (!plan?.beats?.length || !plan.answer) { why = 'eksik alan'; continue; }
    const text = [plan.title, plan.description, ...plan.beats.map((b) => b.line + ' ' + b.card)].join(' ').toLowerCase();
    const key = String(plan.answer).toLowerCase().replace(/^the\s+/, '').replace(/[^a-z0-9 ]/g, '').trim();
    if (key && text.includes(key)) { why = `olayın adı ("${plan.answer}") metinde geçiyor, gizle`; continue; }
    // ayrı çağrıda bilgi kontrolü
    const chk = await nimJSON(`Şu tarihî olay hakkında verilen bilgiler DOĞRU mu? Olay: "${plan.answer}" (${plan.year}, ${plan.place || ''}).
${[...(plan.facts || []), ...plan.beats.map((b) => b.line), ...plan.beats.filter((b) => b.card).map((b) => `Ekranda büyük yazı: "${b.card}"`)].map((f, k) => `${k + 1}. ${f}`).join('\n')}
Her maddeyi SIKI kontrol et: sayılar (kaç fotoğraf, kaç kişi, kaç para, kaç gün), yıllar, yerler ve abartılar ("millions" gibi). Kesin olarak bilinmeyen ya da abartılmış bir sayı varsa YANLIŞ say. Yanlış ya da şüpheli olanları listele. Hepsi doğruysa wrong boş olsun.`,
      { type: 'object', properties: { real_event: { type: 'boolean' }, wrong: { type: 'array', items: { type: 'string' } } }, required: ['real_event', 'wrong'] }, { maxTokens: 1500, temperature: 0.1 });
    if (chk?.real_event === false) { why = 'olay gerçek değil ya da yanlış adlandırılmış'; continue; }
    if ((chk?.wrong || []).length) { why = 'yanlış bilgiler: ' + chk.wrong.join(' | ').slice(0, 400); continue; }
    why = ''; break;
  }
  if (why) throw new Error('TRUE STORIES doğrulamadan geçemedi: ' + why);
  const pick = (v, list, d) => (list.includes(v) ? v : d);
  const guess = (txt) => /snake|cobra|serpent/i.test(txt) ? 'snake' : /emu|bird|ostrich|pigeon|sparrow|chicken/i.test(txt) ? 'bird' : /rat|mice|mouse/i.test(txt) ? 'rat' : /rabbit|bunn/i.test(txt) ? 'rabbit' : '';
  const mainC = TS.creatures.includes(plan.creature) ? plan.creature : guess([plan.answer, plan.title, plan.description, ...plan.beats.map((b) => b.line)].join(' '));
  const ANIM = ['chase', 'flee', 'animals', 'breed', 'release'];
  plan.beats = plan.beats.slice(0, 9).map((b, k) => ({ set: pick(b.set, TS.sets, 'town'), action: (ANIM.includes(b.action) && !mainC && !guess(b.line)) ? (b.action === 'release' || b.action === 'flee' ? 'run' : 'crowd') : pick(b.action, TS.actions, 'wide'), role: pick(b.role, TS.roles, 'villager'),
    creature: guess(b.line) || mainC || pick(b.creature, TS.creatures, 'bird'), color: pick(b.color, TS.colors, 'brown'), card: String(b.card || '').slice(0, 18), tone: pick(b.tone, ['mystery', 'build', 'hype', 'calm'], 'calm'), line: String(b.line || ''), year: String(plan.year || '').slice(0, 8) }));
  const lb = plan.beats[plan.beats.length - 1]; lb.kind = 'question'; lb.card = ''; lb.action = lb.action === 'think' ? 'think' : 'wide';
  // cevap: düşünme payından sonra adı göster, "biliyor muydun?" diye sor
  plan.beats.push({ ...lb, kind: 'reveal', action: 'crowd', set: plan.beats[0].set, card: String(plan.answer).toUpperCase().slice(0, 28), tone: 'hype',
    line: `It's called ${plan.answer}. Did you know this? Tell me in the comments.` });
  const hk = await boostHook(plan.beats[0].line, { context: `${plan.year} ${plan.place || ''}. ${plan.beats.slice(0, 4).map((b) => b.line).join(' ')} ${(plan.facts || []).join(' ')}`, hide: String(plan.answer).replace(/^the\s+/i, ''), voice: 'friend telling an unbelievable true story, curious, fun' });
  plan.beats[0].line = hk.line; plan.hookScore = hk.score;
  return plan;
}

// ---------------- UZUN VİDEO (16:9, 8-10 dk) ----------------
// Bir derleme videosunun tek bölümü: verilen GERÇEK olayı 14-20 sahnede anlatır, sonunda adını açıklar.
export async function longSegment(ch, { topic, rank, total, series = 'TRUE STORIES' }) {
  // 1) Anlatım DÜZ METİN olarak yazılır (model JSON'da kısa kesiyor, düz metinde uzunluğa uyuyor)
  const wc = (t) => String(t).split(/\s+/).filter(Boolean).length;
  const NAME = topic.split('(')[0].split(':')[0].trim(), SAY = NAME.replace(/^The\s/, 'the ');
  const common = `Bir YouTube belgesel anlatımının BİR BÖLÜMÜNÜ yazıyorsun ("${ch.name}" kanalı, ${series}). Dil: İngilizce.
OLAY (değiştirme, başka olaydan bahsetme): ${topic}
BİÇİM: her satıra TEK cümle, 9-16 kelime. Başlık, numara, açıklama, tırnak YOK; sadece anlatım satırları.
TON: arkadaşına inanılmaz bir gerçek hikâye anlatır gibi; merak uyandıran, eğlenceli. '...' ile merak duraklamaları kullanabilirsin.
DOĞRULUK: sadece iyi belgelenmiş bilgiler. Kesin bilmediğin sayıyı ASLA yazma, yerine "thousands", "a lot" gibi kelime kullan. Abartma yok ("every single day" gibi genellemeler yok). Şiddet/kan/ölüm ayrıntısı yok. Gerçek kişi ADI VERME ("a photographer", "an army major" de). Geçmiş zamanla anlat.`;
  const PH = [
    `BU BÖLÜM = 1/3, GİRİŞ VE SORUN (8-10 satır, 100-120 kelime): İlk satır tam olarak "Number ${rank}." olsun. Sonra yeri ve zamanı ver, sorunu ve insanların hayatını nasıl etkilediğini anlat. Çözümden HENÜZ bahsetme.`,
    `BU BÖLÜM = 2/3, PLAN (8-10 satır, 100-120 kelime): Yetkililerin/insanların bulduğu çözümü, nasıl uygulandığını, ilk başta işe yarar gibi görünmesini ve insanların tepkisini anlat. Sorunu yeniden ANLATMA, "Number" deme. Dönüşü HENÜZ söyleme; son satır merak bıraksın ("But then...").`,
    `BU BÖLÜM = 3/3, DÖNÜŞ VE SONUÇ (8-10 satır, 100-120 kelime): Beklenmedik dönüşü, işlerin nasıl kötüye gittiğini, sonucu ve bunun nasıl fark edildiğini anlat; mekanizmayı tek cümleyle açıkla. Önceki bölümleri TEKRARLAMA, "Number" deme. Son satır AYNEN: "And that's why it's called ${SAY}."`];
  let lines = [], meta = null, why = '';
  for (let i = 0; i < 4; i++) {
    // model ~150 kelimede duruyor ve uzun istekte hikâyeyi baştan anlatıyor: üç ayrı bölümde, her biri sadece kendi kısmını yazar
    const fix = why ? `\n\nÖNCEKİ DENEME REDDEDİLDİ: ${why}` : '';
    const parts = [];
    for (let k = 0; k < 3; k++) {
      const prev = parts.join('\n').trim();
      parts.push(String(await nim(common + (prev ? `\n\nDAHA ÖNCE ANLATILANLAR (bunları TEKRARLAMA, kaldığı yerden devam et):\n${prev}` : '') + `\n\n${PH[k]}` + fix, { maxTokens: 1500, temperature: 0.7 })).trim());
    }
    const [p1, p2] = [parts[0], parts.slice(1).join('\n')];
    const clean = (txt) => String(txt).replace(/```[a-z]*/g, '').split(/\n+/).map((l) => l.replace(/^\s*(?:\d+[.)]|[-*•])\s+/, '').replace(/^["']|["']$/g, '').trim())
      .filter((l) => l && wc(l) >= 2 && !/^(here|sure|narration|title|first half|second half|part \d)\b/i.test(l))
      .flatMap((l) => (wc(l) > 24 ? l.match(/[^.!?]+[.!?]+(\s|$)/g)?.map((x) => x.trim()) || [l] : [l]));
    // model ikinci yarıda hikâyeyi baştan anlatabiliyor: ilk yarıya benzeyen ya da "Number N" ile yeniden başlayan satırları at
    const toks = (l) => new Set(l.toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter((w) => w.length > 2));
    const sim = (a, b) => { const A = toks(a), B = toks(b); if (!A.size || !B.size) return 0; let n = 0; for (const w of A) if (B.has(w)) n++; return n / Math.min(A.size, B.size); };
    const l1 = clean(p1); let dropped = 0;
    const l2 = clean(p2).filter((l) => { const bad = /^number\s+\w+\b/i.test(l) || l1.some((x) => sim(x, l) >= 0.6); if (bad) dropped++; return !bad; });
    lines = [];
    for (const l of [...l1, ...l2]) { if (lines.some((x) => sim(x, l) >= 0.75)) { dropped++; continue; } lines.push(l); }
    if (dropped) console.log(`    #${rank} tekrar eden ${dropped} satır atıldı`);
    if (lines.filter((l) => /^number\s+\w+/i.test(l)).length > 1 || lines.filter((l) => /it'?s called/i.test(l)).length > 1) { why = 'hikâye iki kez anlatılmış (Number ya da "it\'s called" birden fazla)'; continue; }
    const words = wc(lines.join(' '));
    console.log(`    #${rank} taslak: ${lines.length} satır, ${words} kelime`);
    if (words < 170 || lines.length < 12) { why = `ÇOK KISA: ${words} kelime (tekrarlar atıldıktan sonra). Her yarıyı istenen uzunlukta yaz, ikinci yarıda ilk yarıyı TEKRARLAMA.`; continue; }
    // 2) sahne bilgileri: satır başına "no|set|action|role|creature|card|tone" (JSON değil, düz metin)
    const ann = await nim(`Aşağıdaki gerçek olay anlatımının her satırı için 3D animasyon sahnesi seç. Önce ŞU satırı yaz:
META|<olayın bilinen adı>|<yıl ya da dönem, en fazla 8 karakter>|<yer>
Sonra her satır için TEK satır:
<no>|<set>|<action>|<role>|<creature>|<card>|<tone>
set: ${TS.sets.join(', ')}
action (cümlede anlatılanı birebir göstersin): talk=iki kişi konuşur, announce=yetkili duyuru, crowd=kalabalık, dance=dans, run=kaçan insanlar, chase=insanlar hayvanları kovalar, flee=insanlar hayvanlardan kaçar, animals=hayvan sürüsü, breed=kafeslerde yetiştirme, release=kasalardan hayvan salma, reward=para/ödül verme, money=para yağmuru, flood=sokağı basan sıvı, think=düşünen kişi, wide=genel plan
role: ${TS.roles.join(', ')} (yetkili=official, ordu=soldier, araştırmacı=scientist)
creature: ${TS.creatures.join(', ')} ya da - (hayvan yoksa -)
card: ekranda büyük yazı, en fazla 18 karakter, emin olunmayan sayı YOK; çoğu satırda - (boş) bırak, sadece önemli anlarda yaz
tone: mystery, build, hype, calm
Başka hiçbir şey yazma.
ANLATIM:
${lines.map((l, k) => `${k + 1}. ${l}`).join('\n')}`, { maxTokens: 2500, temperature: 0.3 });
    const rows = {}; meta = null;
    for (const raw of String(ann).split(/\n+/)) {
      const f = raw.split('|').map((x) => x.trim());
      if (/^META$/i.test(f[0])) meta = { answer: f[1], year: f[2] || '', place: f[3] || '' };
      else if (/^\d+$/.test(f[0])) rows[Number(f[0]) - 1] = f;
    }
    meta = { year: '', place: '', ...(meta || {}), answer: NAME };
    if (!meta?.answer) { const m = lines[lines.length - 1].match(/called\s+(?:the\s+)?(.+?)[.!]*$/i); meta = { answer: m ? (/^the\b/i.test(m[0].split('called ')[1]) ? 'The ' : '') + m[1] : topic.split('(')[0].trim(), year: '', place: '' }; }
    if (!/called/i.test(lines[lines.length - 1])) lines.push(`And that's why it's called ${SAY}.`);
    else lines[lines.length - 1] = lines[lines.length - 1].replace(/called\s+.+$/i, `called ${SAY}.`);
    // 3) bilgi kontrolü
    const chk = await nimJSON(`Şu tarihî olay hakkında verilen bilgiler DOĞRU mu? Olay: "${meta.answer}" (${meta.year}, ${meta.place}).
${[...lines, ...Object.values(rows).filter((f) => f[5] && f[5] !== '-').map((f) => `Ekranda büyük yazı: "${f[5]}"`)].map((f, k) => `${k + 1}. ${f}`).join('\n')}
Her maddeyi SIKI kontrol et: sayılar, yıllar, yerler ve abartılar. Kesin bilinmeyen ya da abartılmış sayı varsa YANLIŞ say. Yanlış ya da şüpheli olanları listele. Hepsi doğruysa wrong boş olsun.`,
      { type: 'object', properties: { real_event: { type: 'boolean' }, wrong: { type: 'array', items: { type: 'string' } } }, required: ['real_event', 'wrong'] }, { maxTokens: 2000, temperature: 0.1 });
    if (chk?.real_event === false) { why = 'olay gerçek değil ya da yanlış adlandırılmış'; continue; }
    if ((chk?.wrong || []).length) { why = 'yanlış bilgiler: ' + chk.wrong.join(' | ').slice(0, 500); console.log(`    #${rank} reddedildi: ${why.slice(0, 200)}`); continue; }
    why = '';
    const pick = (v, list, d) => (list.includes(v) ? v : d);
    const guess = (t) => /snake|cobra|serpent/i.test(t) ? 'snake' : /emu|bird|ostrich|pigeon|sparrow|chicken/i.test(t) ? 'bird' : /\brats?\b|mice|mouse/i.test(t) ? 'rat' : /rabbit|bunn/i.test(t) ? 'rabbit' : '';
    const mainC = guess([meta.answer, topic, ...lines].join(' '));
    const ANIM = ['chase', 'flee', 'animals', 'breed', 'release'];
    const beats = lines.map((line, k) => {
      const f = rows[k] || [];
      let action = pick(f[2], TS.actions, k % 3 === 0 ? 'wide' : k % 3 === 1 ? 'talk' : 'crowd');
      if (ANIM.includes(action) && !mainC && !guess(line)) action = action === 'release' || action === 'flee' ? 'run' : 'crowd';
      return { set: pick(f[1], TS.sets, 'town'), action, role: pick(f[3], TS.roles, 'villager'), creature: guess(line) || mainC || pick(f[4], TS.creatures, 'bird'), color: 'brown',
        card: f[5] && f[5] !== '-' ? f[5].replace(/["]/g, '').slice(0, 18) : '', tone: pick(f[6], ['mystery', 'build', 'hype', 'calm'], 'calm'), line, year: String(meta.year || '').slice(0, 8) };
    });
    beats[0].card = `#${rank}`;
    const lb = beats[beats.length - 1]; lb.kind = 'reveal'; lb.card = String(meta.answer).toUpperCase().slice(0, 28); lb.action = 'crowd'; lb.tone = 'hype';
    console.log(`    ${meta.answer}: ${beats.length} sahne, ${wc(lines.join(' '))} kelime`);
    return { ...meta, facts: [], beats };
  }
  throw new Error(`Uzun video bölümü (${topic}) doğrulamadan geçemedi: ` + why);
}

// Uzun videonun açılışı ve kapanışı (kanca + abone çağrısı)
export async function longWrap(ch, { title, answers }) {
  const schema = { type: 'object', properties: {
    intro: { type: 'array', items: { type: 'string' }, description: '3-4 cümle, her biri 10-18 kelime: güçlü kanca, olayların adını VERME' },
    outro: { type: 'array', items: { type: 'string' }, description: '2-3 cümle: hangisi en çılgıncaydı diye yorum sorusu + abone çağrısı' },
    description: { type: 'string', description: '2-3 cümlelik YouTube açıklaması, olay adlarını verebilir, sonunda 3 hashtag' },
    thumb: { type: 'string', description: 'Kapak görseli yazısı: 2-4 kelime, büyük harf, merak uyandıran (örn. "IT BACKFIRED")' },
    tags: { type: 'array', items: { type: 'string' } } }, required: ['intro', 'outro', 'description', 'thumb', 'tags'] };
  for (let i = 0; i < 3; i++) {
    const r = await nimJSON(`"${ch.name}" kanalının uzun videosu: "${title}". İçindeki gerçek olaylar: ${answers.join(', ')}. İngilizce açılış (intro, 3-4 cümle) ve kapanış (outro, 2-3 cümle) cümleleri yaz.
AÇILIŞ KANCASI: İlk cümle videonun başlığını OKUMAZ, selam vermez, "in this video" demez. Listedeki EN TUHAF ve somut bir anı (yıl + ne oldu) merak boşluğu bırakarak anlatır, sonucu tam vermez ya da çarpıcı sonucu söyleyip "nasıl?" sorusunu açık bırakır. İkinci cümle: "and that's not even the strangest one" gibi listeye çeker. Abartı ve uydurma bilgi yok, sadece kesin bilinenler.
thumb: başlığı TEKRARLAMAYAN 2-3 kelimelik kapak yazısı (başlık merakı açar, kapak sonucu ima eder; örn. "THE BIRDS WON").
Ton: merak uyandıran, eğlenceli, arkadaşça. JSON alanlarının hepsini doldur.`, schema, { maxTokens: 2000 });
    if (Array.isArray(r?.intro) && r.intro.length && Array.isArray(r?.outro) && r.outro.length) {
      const hk = await boostHook(r.intro[0], { context: `${title}. ${answers.join(', ')}. ${r.intro.slice(1).join(' ')}`, voice: 'friend telling an unbelievable true story, curious, fun', min: 65, rounds: 3 });
      r.intro[0] = hk.line; r.hookScore = hk.score; return r;
    }
  }
  return { intro: [`These ${answers.length} plans were supposed to fix a problem... and every single one made it worse.`, 'Some of these sound made up. They are not.', 'Stick around for number one, because it gave the whole idea its name.'],
    outro: ['So, which one was the craziest? Tell me in the comments.', 'And subscribe, because there are a lot more true stories like these.'],
    description: `${title}. ${answers.join(', ')}. #truestories #history #didyouknow`, thumb: 'IT BACKFIRED', tags: ['true stories', 'history', ...answers] };
}

// ---------------- GOAT kapışması: Messi (10) vs Ronaldo (7) ----------------
// İstatistikler model tarafından UYDURULMAZ: sadece bu sabit, artık değişmeyen ve kontrol edilmiş bankadan seçilir.
// (Kariyer golü, milli takım golü, hat-trick gibi hâlâ değişen sayılar bilerek yok.)
export const GOAT_STATS = [
  { id: 'ballon', label: "BALLON D'OR", messi: 8, ronaldo: 5, note: "Ballon d'Or awards" },
  { id: 'wc', label: 'WORLD CUPS', messi: 1, ronaldo: 0, note: 'FIFA World Cup wins (Messi 2022)' },
  { id: 'ucl', label: 'UCL TITLES', messi: 4, ronaldo: 5, note: 'Champions League titles' },
  { id: 'uclgoals', label: 'UCL GOALS', messi: 129, ronaldo: 140, note: 'Champions League career goals (both have left the competition)' },
  { id: 'uclscorer', label: 'UCL TOP SCORER', messi: 6, ronaldo: 7, note: 'seasons as Champions League top scorer' },
  { id: 'intl', label: 'COPA / EURO WINS', messi: 2, ronaldo: 1, note: 'continental titles: Messi Copa America 2021 and 2024, Ronaldo Euro 2016' },
  { id: 'shoe', label: 'GOLDEN SHOES', messi: 6, ronaldo: 4, note: 'European Golden Shoe awards' },
  { id: 'wcball', label: 'WC GOLDEN BALLS', messi: 2, ronaldo: 0, note: 'World Cup Golden Ball awards (Messi 2014, 2022)' },
  { id: 'cwc', label: 'CLUB WORLD CUPS', messi: 3, ronaldo: 4, note: 'FIFA Club World Cup titles' },
  { id: 'laliga', label: 'LA LIGA TITLES', messi: 10, ronaldo: 2, note: 'Spanish league titles' },
  { id: 'clasico', label: 'EL CLASICO GOALS', messi: 26, ronaldo: 18, note: 'goals in El Clasico' },
  { id: 'leagues', label: 'LEAGUES WON IN', messi: 2, ronaldo: 3, note: 'different European top leagues won: Messi Spain and France, Ronaldo England, Spain and Italy' },
];
export async function goatBattle(ch, opts = {}) {
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const recentSets = (opts.recentSets || []).map((x) => x.join(',')).join(' | ') || '(yok)';
  const bank = GOAT_STATS.map((x) => `${x.id}: ${x.label} — Messi ${x.messi}, Ronaldo ${x.ronaldo} (${x.note})`).join('\n');
  const schema = { type: 'object', properties: {
    title: { type: 'string', description: '40-60 karakter, merak/tartışma uyandıran, sonuna #Shorts' },
    description: { type: 'string', description: '1-2 cümle, "Who is the GOAT? Comment 10 or 7 👇" ile bitsin + en fazla 3 hashtag' },
    tags: { type: 'array', items: { type: 'string' } },
    intro: { type: 'string', description: 'Açılış 8-14 kelime, merak uyandırır (selam yok)' },
    rounds: { type: 'array', items: { type: 'object', properties: {
      stat: { type: 'string', enum: GOAT_STATS.map((x) => x.id), description: 'Bankadaki istatistik id' },
      action: { type: 'string', enum: ['shot', 'header', 'dribble', 'celebrate', 'trophy'] },
      tone: { type: 'string', enum: ['mystery', 'build', 'hype', 'calm'] },
      line: { type: 'string', description: 'Anlatıcı cümlesi 8-15 kelime. Sayıları KENDİN YAZMA; sayıların yerine {M} (Messi) ve {R} (Ronaldo) yaz.' } }, required: ['stat', 'action', 'tone', 'line'] } },
    outro: { type: 'string', description: 'Kapanış 8-14 kelime, "Who is the GOAT? Comment ten or seven." der' } },
    required: ['title', 'description', 'tags', 'intro', 'rounds', 'outro'] };
  const prompt = `"${ch.name}" YouTube Shorts kanalı için Messi vs Ronaldo istatistik kapışması yaz. Dil: İngilizce.
İSTATİSTİKLER SADECE BU BANKADAN seçilebilir (başka sayı, başka kategori YOK):
${bank}
FORMAT: 4 tur, 4 FARKLI istatistik. Skor dengeli olsun (tercihen 2-2 ya da 3-1), biri sürpriz olsun. Taraf tutma.
Cümlelerde sayıları rakamla yazma; {M} ve {R} yer tutucularını kullan (örn. "Champions League titles? Ronaldo leads, {R} to {M}!").
TON: maç spikeri gibi heyecanlı, kısa vurucu cümleler, '...' ile duraklamalar.
Yakın zamanda kullanılan istatistik grupları (aynı 4'lüyü tekrarlama): ${recentSets}
Daha önce yapılan başlıklar (tekrarlama):
${avoid}`;
  let plan, R = [];
  for (let i = 0; i < 3; i++) {
    plan = await nimJSON(prompt, schema, { maxTokens: 2000 });
    const seen = new Set();
    R = (plan?.rounds || []).filter((r) => GOAT_STATS.some((x) => x.id === r.stat) && !seen.has(r.stat) && seen.add(r.stat));
    if (R.length >= 3) break;
  }
  if (R.length < 3) throw new Error('GOAT: bankadan en az 3 farklı istatistik seçilmedi');
  const pick = (v, l, d) => (l.includes(v) ? v : d);
  const fill = (line, st) => String(line).replace(/\{M\}/g, String(st.messi)).replace(/\{R\}/g, String(st.ronaldo)).replace(/\b(\d{1,3})\b/g, (m) => ([st.messi, st.ronaldo].map(String).includes(m) ? m : ''));
  const beats = [{ action: 'duel', card: 'MESSI VS RONALDO', tone: 'mystery', line: plan.intro }];
  let sa = 0, sb = 0;
  for (const r of R.slice(0, 4)) {
    const st = GOAT_STATS.find((x) => x.id === r.stat); if (st.messi > st.ronaldo) sa++; else if (st.ronaldo > st.messi) sb++;
    const win = st.messi > st.ronaldo ? 'arg' : st.ronaldo > st.messi ? 'por' : '';
    beats.push({ action: win ? pick(r.action, ['shot', 'header', 'dribble', 'celebrate', 'trophy'], 'shot') : 'duel', kit: win || undefined, winner: win || undefined,
      stat: { label: st.label, a: String(st.messi), b: String(st.ronaldo) }, score: [sa, sb], tone: pick(r.tone, ['mystery', 'build', 'hype', 'calm'], 'build'), line: fill(r.line, st).replace(/\s{2,}/g, ' '), card: '' });
  }
  beats.push({ action: 'duel', kind: 'question', score: [sa, sb], tone: 'hype', line: plan.outro, card: '' });
  const hk = await boostHook(beats[0].line, { context: `Messi (number 10, Argentina) versus Ronaldo (number 7, Portugal) stat battle. ${beats.slice(1, 3).map((b) => b.line).join(' ')}`, voice: 'hype sports narrator, punchy' });
  beats[0].line = hk.line;
  return { ...plan, rounds: R, statSet: R.slice(0, 4).map((r) => r.stat), beats, hookScore: hk.score };
}

// ---------------- 3D futbol hikâyesi ----------------
export const FB_TONES = ['mystery', 'build', 'hype', 'calm'];
export const FB_ACTIONS = ['shot', 'save', 'header', 'dribble', 'celebrate', 'trophy', 'crowd', 'keeper_goal', 'wide'];
export async function footballStory3d(ch, opts = {}) {
  const avoid = (opts.recentTitles || []).map((t) => `- ${t}`).join('\n') || '(henüz yok)';
  const schema = { type: 'object', properties: {
    title: { type: 'string', description: '40-60 karakter, merak uyandıran, dürüst, sonuna #Shorts' },
    description: { type: 'string', description: '1-2 cümle + en fazla 3 hashtag' }, tags: { type: 'array', items: { type: 'string' } },
    beats: { type: 'array', items: { type: 'object', properties: {
      action: { type: 'string', enum: FB_ACTIONS, description: 'Sahnede canlandırılacak an' },
      tone: { type: 'string', enum: FB_TONES, description: 'Anlatım tonu: mystery (alçak sesle sır anlatır gibi), build (merak artıyor), hype (heyecan: gol/rekor anı), calm (normal)' },
      card: { type: 'string', description: 'Ekranda büyük yazacak sayı/anahtar kelime, en fazla 18 karakter (örn. "131 GOALS")' },
      line: { type: 'string', description: 'Anlatıcının okuyacağı 10-18 kelime' } }, required: ['action', 'card', 'line'] } } },
    required: ['title', 'description', 'tags', 'beats'] };
  const prompt = `"${ch.name}" YouTube Shorts kanalı için 3D animasyonlu, anlatımlı bir futbol hikâyesi yaz. Dil: İngilizce.
KANAL KONUSU: ${ch.topic}
${ch.instructions ? `KANAL KURALLARI:\n${ch.instructions}\n` : ''}
ANLATIM TONU: Çok ciddi belgesel değil; arkadaşına inanılmaz bir sırrı anlatır gibi. Başta mystery ("Nobody talks about this...", "Here's the crazy part..."), ortada build, gol/rekor/dönüş anında hype, sonda calm ya da mystery. Her sahneye tone ver; en az 3 farklı ton olsun. '...' ile merak duraklamaları kullan.
YAPI: 6-7 sahne, toplam 75-95 kelime. 1. sahne: en şaşırtıcı iddia (cevabı verme). Ortada: her sahne yeni, daha ilginç ayrıntı. Sondan bir önceki: dönüş. Son: cevap + başa bağla + tek kolay soru.
action: anlatılan ana uygun canlandırma (${FB_ACTIONS.join(', ')}). keeper_goal = kalecinin attığı gol, trophy = kupa/ödül, crowd = taraftar/atmosfer, wide = genel stadyum.
card: o sahnenin en önemli sayısı ya da anahtar kelimesi; her sahnede farklı.
Sadece doğru, kontrol edilebilir bilgi; uydurma sayı yok. Kulüp arması, gerçek kişi görseli tarif etme (görseller zaten genel figür).
Daha önce yapılanlar (TEKRARLAMA):
${avoid}`;
  let plan, why = '';
  for (let i = 0; i < 3; i++) {
    plan = await nimJSON(prompt + (why ? `\n\nÖNCEKİ DENEME REDDEDİLDİ: ${why}` : ''), schema, { maxTokens: 3000 });
    const words = (plan?.beats || []).reduce((n, b) => n + String(b.line || '').split(/\s+/).filter(Boolean).length, 0);
    const toks = (x) => new Set(String(x).toLowerCase().replace(/#\w+/g, '').match(/[a-z0-9']+/g) || []);
    const sim = (a, b) => { const A = toks(a), B = toks(b); let k = 0; for (const w of A) if (B.has(w)) k++; return k / Math.max(1, Math.min(A.size, B.size)); };
    const dup = (opts.recentTitles || []).find((r) => sim(r, plan?.title || '') >= 0.6 || ((String(plan?.title).match(/\d{2,}/g) || []).some((d) => String(r).includes(d)) && sim(r, plan?.title || '') >= 0.4));
    if (!plan?.beats?.length) why = 'sahne yok'; else if (dup && i < 2) why = `bu konu daha önce yapıldı ("${dup}"), TAMAMEN FARKLI bir oyuncu/olay seç`; else if (words < 60 && i < 2) why = `çok kısa (${words} kelime)`; else break;
  }
  if (!plan?.beats?.length) throw new Error('3D futbol planı boş');
  plan.beats = plan.beats.slice(0, 8).map((b) => ({ action: FB_ACTIONS.includes(b.action) ? b.action : 'shot', tone: FB_TONES.includes(b.tone) ? b.tone : 'calm', card: String(b.card || '').slice(0, 18), line: String(b.line || '') }));
  { const hk = await boostHook(plan.beats[0].line, { context: plan.beats.slice(0, 4).map((b) => b.line).join(' '), voice: 'mysterious football storyteller' }); plan.beats[0].line = hk.line; plan.hookScore = hk.score; }
  return plan;
}

// TS2 yarı otomatik: 2D video için anlatım senaryosu (animasyonu JARVIS Blender'da elle yapar)
export async function ts2Script(idea, { channel, feedback = '' } = {}) {
  const prompt = `You write narration for a 35-50 second animated YouTube Short on the channel "${channel}".
Story: ${idea.title}. Facts to build on: ${idea.facts}
Rules:
- 8 to 10 beats, each one short spoken sentence or two (max 22 words). Total 90-125 words.
- Beat 1 is the hook: under 20 words, start with "You" or a shocking concrete detail, include a number or year if the facts have one, end with a question or "but". Put the most extreme moment FIRST.
- Beats 2 and 3 (seconds 6-13) are where most viewers leave. NEVER start beat 2 with a date, a place or background ("20 December 1914...", "This is X..."). Beat 2 must continue the hook with an action or a new problem; slip the year in later as a few words. Something surprising must happen before second 10.
- The hook must NOT reveal how the story ends.
- Story arc: doubted/impossible -> turning point -> payoff. Make the viewer feel something.
- ONLY use facts that are well documented. Never invent names, numbers, quotes or dates. If unsure, leave the detail out.
- No real player faces or club logos are shown, so do not say "look at his face" etc.
- Last beat: one-line payoff plus a direct question to the viewer (for comments).
- Plain spoken English, no hashtags, no emojis inside beats.
${feedback ? 'Fix this from the previous attempt: ' + feedback : ''}`;
  return nimJSON(prompt, { beats: ['string'], title: 'YouTube title under 60 chars with one emoji, curiosity, no hashtags', description: '2-3 sentence description with the key facts', visuals: ['one short scene idea per beat for the animator'] }, { temperature: 0.8 });
}
