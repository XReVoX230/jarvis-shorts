/* Frostfang — rol kartları. Her rol için özgün portre; çerçeve, isim şeridi ve takım rengiyle fiziksel kart hissi. */
(function () {
  const OL = '#24160f';
  const s = (w = 2) => `stroke="${OL}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const koyu = (hex, k = .75) => { const n = parseInt(String(hex).slice(1), 16); return '#' + [n >> 16, n >> 8 & 255, n & 255].map((x) => Math.round(x * k).toString(16).padStart(2, '0')).join(''); };

  // ---------- arka planlar ----------
  function arkaPlan(takim, id) {
    if (takim === 'vampir') return `<defs><radialGradient id="ay${id}" cx="72%" cy="22%" r="70%"><stop offset="0" stop-color="#6b1d2e"/><stop offset=".55" stop-color="#2a0c18"/><stop offset="1" stop-color="#12060c"/></radialGradient></defs>
      <rect width="200" height="220" fill="url(#ay${id})"/><circle cx="150" cy="44" r="26" fill="#f2d7c2" opacity=".9"/><circle cx="160" cy="38" r="24" fill="#3a1020" opacity=".25"/>
      <path d="M0 175 L18 150 L30 168 L44 140 L58 170 L70 150 L84 178 L0 190Z" fill="#0b0408"/><path d="M200 168 L186 146 L176 160 L162 132 L150 166 L140 150 L128 176 L200 190Z" fill="#0b0408"/>
      ${[[40, 40], [64, 28], [118, 70]].map(([x, y]) => `<path d="M${x} ${y} q4 -5 8 0 q4 -5 8 0 q-4 1 -8 5 q-4 -4 -8 -5z" fill="#0b0408"/>`).join('')}`;
    if (takim === 'tarafsiz') return `<defs><radialGradient id="ay${id}" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#5b3f86"/><stop offset=".6" stop-color="#2a1c42"/><stop offset="1" stop-color="#140d22"/></radialGradient></defs>
      <rect width="200" height="220" fill="url(#ay${id})"/>${[...Array(18)].map((_, i) => `<circle cx="${(i * 47) % 200}" cy="${(i * 31) % 120 + 8}" r="${i % 3 ? 1.2 : 2}" fill="#e8dcff" opacity=".7"/>`).join('')}
      <path d="M-10 160 Q50 130 100 150 T210 140 L210 220 L-10 220Z" fill="#1a1230" opacity=".9"/><path d="M-10 175 Q60 150 120 170 T210 160" fill="none" stroke="#b79cf0" stroke-width="2" opacity=".25"/>`;
    return `<defs><linearGradient id="ay${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c98b"/><stop offset=".55" stop-color="#d98a5a"/><stop offset="1" stop-color="#7a4a3a"/></linearGradient></defs>
      <rect width="200" height="220" fill="url(#ay${id})"/><circle cx="46" cy="56" r="22" fill="#fff1c8" opacity=".85"/>
      <path d="M0 150 L0 128 L16 128 L16 116 L30 104 L44 116 L44 150Z M150 150 L150 120 L166 106 L182 120 L182 132 L200 132 L200 150Z" fill="#6b3f33" opacity=".75"/>
      <path d="M20 126 h6 v6 h-6z M164 124 h6 v6 h-6z" fill="#ffd77a" opacity=".8"/><rect y="148" width="200" height="72" fill="#5a3a2e" opacity=".55"/>`;
  }

  // ---------- yüz parçaları ----------
  function gozler(t) {
    const L = 80, Rr = 120, y = 98;
    switch (t) {
      case 'kirmizi': return [L, Rr].map((x) => `<ellipse cx="${x}" cy="${y}" rx="9" ry="7" fill="#fff6f0" ${s(1.6)}/><circle cx="${x + 1}" cy="${y}" r="4.6" fill="#d11a2a"/><circle cx="${x + 1}" cy="${y}" r="2" fill="#2a0006"/><circle cx="${x - 1}" cy="${y - 2}" r="1.3" fill="#fff"/>`).join('');
      case 'sari': return [L, Rr].map((x) => `<ellipse cx="${x}" cy="${y}" rx="9" ry="6.5" fill="#ffd23f" ${s(1.6)}/><ellipse cx="${x}" cy="${y}" rx="1.8" ry="5.5" fill="#1b1206"/>`).join('');
      case 'kisik': return [L, Rr].map((x) => `<path d="M${x - 9} ${y + 1} Q${x} ${y - 5} ${x + 9} ${y + 1} Q${x} ${y + 3} ${x - 9} ${y + 1}Z" fill="#fff" ${s(1.6)}/><circle cx="${x + 1}" cy="${y}" r="2.6" fill="${OL}"/>`).join('');
      case 'kapali': return [L, Rr].map((x) => `<path d="M${x - 8} ${y} Q${x} ${y + 6} ${x + 8} ${y}" fill="none" ${s(2.2)}/>`).join('');
      case 'deli': return `<ellipse cx="${L}" cy="${y}" rx="11" ry="10" fill="#fff" ${s(1.6)}/><circle cx="${L + 2}" cy="${y + 1}" r="3" fill="${OL}"/><ellipse cx="${Rr}" cy="${y}" rx="7" ry="6" fill="#fff" ${s(1.6)}/><circle cx="${Rr - 1}" cy="${y}" r="2.2" fill="${OL}"/>`;
      case 'bos': return [L, Rr].map((x) => `<ellipse cx="${x}" cy="${y}" rx="8" ry="7" fill="#fff" ${s(1.6)}/><circle cx="${x}" cy="${y}" r="1.6" fill="${OL}"/>`).join('');
      default: return [L, Rr].map((x) => `<ellipse cx="${x}" cy="${y}" rx="8.5" ry="8" fill="#fff" ${s(1.6)}/><circle cx="${x + 1.5}" cy="${y + .5}" r="4.4" fill="#4a3020"/><circle cx="${x + 1.5}" cy="${y + .5}" r="2.2" fill="#120a05"/><circle cx="${x - .5}" cy="${y - 1.8}" r="1.4" fill="#fff"/>`).join('');
    }
  }
  function kaslar(t, renk = '#3a2414') {
    const y = 84;
    switch (t) {
      case 'kizgin': return `<path d="M68 ${y - 2} L90 ${y + 5}" stroke="${renk}" stroke-width="5" stroke-linecap="round"/><path d="M132 ${y - 2} L110 ${y + 5}" stroke="${renk}" stroke-width="5" stroke-linecap="round"/>`;
      case 'kalkik': return `<path d="M70 ${y} Q80 ${y - 8} 90 ${y - 2}" fill="none" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/><path d="M110 ${y - 2} Q120 ${y - 8} 130 ${y}" fill="none" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/>`;
      case 'uzgun': return `<path d="M70 ${y + 2} L90 ${y - 3}" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/><path d="M110 ${y - 3} L130 ${y + 2}" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/>`;
      case 'yok': return '';
      default: return `<path d="M70 ${y} Q80 ${y - 4} 90 ${y}" fill="none" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/><path d="M110 ${y} Q120 ${y - 4} 130 ${y}" fill="none" stroke="${renk}" stroke-width="4.5" stroke-linecap="round"/>`;
    }
  }
  function agiz(t) {
    switch (t) {
      case 'dis': return `<path d="M86 124 Q100 132 114 124 Q100 128 86 124Z" fill="#5a0a14" ${s(1.6)}/><path d="M90 125 l3 7 l3 -6 M104 126 l3 6 l3 -7" fill="#fff" ${s(1.2)}/>`;
      case 'sirit': return `<path d="M80 118 Q100 140 120 118Z" fill="#5a0a14" ${s(1.8)}/><path d="M84 120 Q100 126 116 120 L114 124 Q100 128 86 124Z" fill="#fff"/>`;
      case 'kizgin': return `<path d="M88 128 Q100 120 112 128" fill="none" ${s(2.4)}/>`;
      case 'duz': return `<path d="M90 125 h20" ${s(2.4)}/>`;
      case 'o': return `<ellipse cx="100" cy="125" rx="5" ry="6" fill="#5a0a14" ${s(1.8)}/>`;
      case 'sinsi': return `<path d="M86 124 Q100 130 116 118" fill="none" ${s(2.4)}/>`;
      default: return `<path d="M88 122 Q100 132 112 122" fill="none" ${s(2.4)}/>`;
    }
  }

  // ---------- rol ayarları ----------
  // b: başlık/saç, g: göz, k: kaş, a: ağız, u: kıyafet, y: yaka, e: ekler (önde), arka: arkada, ten
  const ROL = {
    'Köylü': { ten: '#f0c49a', g: 'normal', a: 'gulum', u: '#7a9a4a', y: 'gomlek', b: 'hasir', e: 'dirgen', sac: '#6b3e1f' },
    'Komiser': { ten: '#e8bd94', g: 'kisik', k: 'kizgin', a: 'duz', u: '#2c3e66', y: 'uniforma', b: 'polis', e: 'rozet', sac: '#2b1d14', biyik: true },
    'Vekil': { ten: '#f2cba6', g: 'normal', k: 'kalkik', a: 'gulum', u: '#55613a', y: 'uniforma', b: 'asker', e: 'madalya', sac: '#6b3e1f' },
    'Dedektif': { ten: '#efc7a1', g: 'kisik', k: 'kalkik', a: 'sinsi', u: '#8a6a44', y: 'palto', b: 'dedektif', e: 'buyutec', sac: '#6b3e1f' },
    'Âlim': { ten: '#e9c29c', g: 'bos', k: 'normal', a: 'duz', u: '#4a3a6b', y: 'cubbe', b: 'alim', e: 'parsomen', sac: '#bbb', sakal: '#ddd', gozluk: true },
    'Doktor': { ten: '#f3cfab', g: 'normal', a: 'gulum', u: '#f2f2f2', y: 'onluk', b: 'doktor', e: 'steteskop', sac: '#2b1d14' },
    'Koruma': { ten: '#d9a77c', g: 'kisik', k: 'kizgin', a: 'duz', u: '#5d6670', y: 'zirh', b: 'migfer', e: 'kalkan' },
    'Gazi': { ten: '#e2b48a', g: 'kisik', k: 'kizgin', a: 'duz', u: '#4d5a32', y: 'uniforma', b: 'bere', e: 'madalya', sac: '#999', biyik: true, yara: true },
    'Okçu': { ten: '#e9bf96', g: 'kisik', a: 'duz', u: '#3f6b3a', y: 'pelerin', b: 'kapsonYesil', e: 'yay', arka: 'okluk' },
    'Baltalı': { ten: '#d39a6e', g: 'normal', k: 'kizgin', a: 'sirit', u: '#9b2f2f', y: 'oduncu', b: 'bandana', e: 'balta', sakal: '#7a3b1b' },
    'Medyum': { ten: '#e8c1a0', g: 'kapali', k: 'kalkik', a: 'duz', u: '#6b3f86', y: 'cubbe', b: 'yazmaMor', e: 'kure', kupe: true },
    'Başkan': { ten: '#f0c8a2', g: 'normal', k: 'kalkik', a: 'gulum', u: '#2a2a2a', y: 'takim', b: 'silindir', e: 'kusak', sac: '#888', biyik: true },
    'Siyasetçi': { ten: '#efc49c', g: 'kisik', k: 'kalkik', a: 'sirit', u: '#3a4a7a', y: 'takim', b: 'jole', e: 'mikrofon', sac: '#1b1b1b' },
    'Kindar': { ten: '#e2b08a', g: 'kisik', k: 'kizgin', a: 'kizgin', u: '#5a3a3a', y: 'gomlek', b: 'daginik', e: 'yumruk', sac: '#2b1d14', yara: true },
    'İyimser': { ten: '#f5d3b2', g: 'kapali', k: 'kalkik', a: 'gulum', u: '#e8d9a8', y: 'gomlek', b: 'hale', e: 'dua', sac: '#c9a15b' },
    'Drakula': { ten: '#e7e2ec', g: 'kirmizi', k: 'kizgin', a: 'dis', u: '#1b1b22', y: 'yakaDik', b: 'drakula', arka: 'pelerin', e: 'tilsim', sac: '#141018' },
    'Vampir': { ten: '#dcd6e2', g: 'kirmizi', k: 'kalkik', a: 'dis', u: '#5a1220', y: 'yakaDik', b: 'geriTarali', e: 'yarasa', sac: '#2a1d2e' },
    'Cadı': { ten: '#a9c98a', g: 'deli', k: 'kizgin', a: 'sirit', u: '#2e2a3a', y: 'cubbe', b: 'cadi', e: 'iksir', sac: '#5a2a6b', ben: true },
    'Şantajcı': { ten: '#e6bd96', g: 'kisik', k: 'kalkik', a: 'sinsi', u: '#33302a', y: 'palto', b: 'fotr', e: 'zarf', biyik: true },
    'Aklayıcı': { ten: '#efc7a3', g: 'normal', k: 'kalkik', a: 'sinsi', u: '#7aa6b8', y: 'onluk', b: 'bone', e: 'sabun' },
    'Tetikçi': { ten: '#dcb08a', g: 'kisik', k: 'kizgin', a: 'duz', u: '#1f1f24', y: 'palto', b: 'kar', e: 'tabanca', maske: true },
    'Seri Katil': { ten: '#e9d7c8', g: 'deli', k: 'yok', a: 'sirit', u: '#2a2a2a', y: 'palto', b: 'kapsonSiyah', e: 'bicak' },
    'Kurt Adam': { ten: '#8a6a4a', g: 'sari', k: 'kizgin', a: 'dis', u: '#4a3a2a', y: 'yirtik', b: 'kurt', e: 'pence', kurt: true },
    'Cellat': { ten: '#cfa07a', g: 'kirmizi', k: 'yok', a: 'duz', u: '#2a1a1a', y: 'zirh', b: 'cellat', e: 'ilmik' },
    'Soytarı': { ten: '#f7e0cf', g: 'deli', k: 'kalkik', a: 'sirit', u: '#b5303f', y: 'soytari', b: 'soytari', e: 'cingirak', yanak: true },
    'Unutkan': { ten: '#efcaa6', g: 'bos', k: 'uzgun', a: 'o', u: '#7a8a9a', y: 'gomlek', b: 'sargi', e: 'soru', sac: '#6b3e1f' },
  };

  function baslik(t, c) {
    const sac = c.sac || '#3a2414';
    switch (t) {
      case 'hasir': return { on: `<ellipse cx="100" cy="66" rx="70" ry="12" fill="#e6c26a" ${s()}/><path d="M60 64 Q62 26 100 24 Q138 26 140 64Z" fill="#edcf7c" ${s()}/><path d="M61 56 h78" stroke="#9e2a3c" stroke-width="7"/><path d="M70 40 l8 -4 M120 36 l6 6" stroke="#b9953f" stroke-width="2"/>` };
      case 'polis': return { on: `<path d="M56 70 Q54 34 100 30 Q146 34 144 70Z" fill="#22335a" ${s()}/><path d="M54 70 h92 l8 10 h-108z" fill="#111a30" ${s()}/><circle cx="100" cy="52" r="8" fill="#e0b64a" ${s(1.4)}/><path d="M60 64 h80" stroke="#e0b64a" stroke-width="2"/>` };
      case 'asker': return { on: `<path d="M58 70 Q56 36 100 32 Q144 36 142 70Z" fill="#55613a" ${s()}/><path d="M56 70 h88 l4 8 h-96z" fill="#3a4428" ${s()}/><path d="M92 46 l8 -6 l8 6 l-3 9 h-10z" fill="#e0b64a" ${s(1.2)}/>` };
      case 'dedektif': return { on: `<path d="M56 72 Q52 30 100 28 Q148 30 144 72Z" fill="#8a6a44" ${s()}/>${[60, 74, 88, 102, 116, 130].map((x) => `<path d="M${x} 34 v36" stroke="#6b4f30" stroke-width="2"/>`).join('')}${[40, 52, 64].map((y) => `<path d="M58 ${y} h84" stroke="#6b4f30" stroke-width="2"/>`).join('')}<path d="M144 64 l18 12 l-16 2z M56 64 l-18 12 l16 2z" fill="#7a5c38" ${s(1.6)}/>` };
      case 'alim': return { arka: `<path d="M56 96 Q54 50 100 46 Q146 50 144 96" fill="${sac}" ${s()}/>`, on: `<path d="M58 60 L100 34 L142 60 L100 74Z" fill="#2a2440" ${s()}/><path d="M142 60 v22" stroke="#d8b062" stroke-width="2.5"/><circle cx="142" cy="84" r="4" fill="#d8b062"/>` };
      case 'doktor': return { on: `<path d="M58 72 Q56 44 100 40 Q144 44 142 72 Q120 58 100 60 Q78 58 58 72Z" fill="${sac}" ${s()}/><path d="M64 60 Q100 42 136 60" fill="none" stroke="#bbb" stroke-width="4"/><circle cx="100" cy="50" r="10" fill="#dfe8ee" ${s(1.6)}/><circle cx="100" cy="50" r="4" fill="#9fb6c4"/>` };
      case 'migfer': return { on: `<path d="M52 92 Q48 30 100 26 Q152 30 148 92 L136 92 Q134 50 100 48 Q66 50 64 92Z" fill="#9aa3ad" ${s()}/><path d="M96 26 v66 h8 v-66" fill="#7a838d" ${s(1.4)}/><path d="M100 26 Q94 10 100 4 Q106 10 100 26" fill="#c43a52" ${s(1.4)}/>` };
      case 'bere': return { on: `<path d="M56 68 Q50 36 98 32 Q150 30 150 58 Q140 70 56 68Z" fill="#7a2f2f" ${s()}/><circle cx="72" cy="56" r="7" fill="#e0b64a" ${s(1.2)}/>` };
      case 'kapsonYesil': return { arka: `<path d="M40 150 Q34 40 100 30 Q166 40 160 150Z" fill="#2f5a2c" ${s()}/>`, on: `<path d="M54 100 Q54 50 100 44 Q146 50 146 100 Q140 60 100 58 Q60 60 54 100Z" fill="#3f6b3a" ${s()}/>` };
      case 'bandana': return { on: `<path d="M56 70 Q56 42 100 40 Q144 42 144 70 Q100 60 56 70Z" fill="#c0392b" ${s()}/>${[70, 90, 110, 130].map((x) => `<circle cx="${x}" cy="56" r="2.2" fill="#fff"/>`).join('')}<path d="M144 66 l14 6 l-6 10 M144 66 l16 -2 l-4 12" fill="#c0392b" ${s(1.6)}/>` };
      case 'yazmaMor': return { arka: `<path d="M46 140 Q38 40 100 34 Q162 40 154 140Z" fill="#6b3f86" ${s()}/>`, on: `<path d="M54 82 Q54 44 100 42 Q146 44 146 82 Q124 64 100 66 Q76 64 54 82Z" fill="#8a55a8" ${s()}/>${[70, 100, 130].map((x) => `<circle cx="${x}" cy="${x === 100 ? 50 : 60}" r="3" fill="#d8b062"/>`).join('')}` };
      case 'silindir': return { on: `<ellipse cx="100" cy="66" rx="56" ry="10" fill="#151515" ${s()}/><rect x="66" y="10" width="68" height="56" rx="4" fill="#202020" ${s()}/><rect x="66" y="52" width="68" height="9" fill="#9e2a3c"/>` };
      case 'jole': return { on: `<path d="M56 86 Q50 40 100 38 Q150 40 144 86 Q140 58 112 56 Q130 52 140 64 Q120 46 86 52 Q66 56 56 86Z" fill="${sac}" ${s()}/><path d="M80 48 Q100 40 126 50" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/>` };
      case 'daginik': return { on: `<path d="M54 88 L50 60 L62 66 L60 44 L74 54 L80 34 L92 50 L100 30 L108 50 L120 34 L126 54 L140 44 L138 66 L150 60 L146 88 Q120 62 100 64 Q80 62 54 88Z" fill="${sac}" ${s()}/>` };
      case 'hale': return { arka: `<ellipse cx="100" cy="40" rx="40" ry="10" fill="none" stroke="#ffe27a" stroke-width="5" opacity=".9"/>`, on: `<path d="M56 84 Q52 44 100 42 Q148 44 144 84 Q140 62 120 58 Q100 66 80 58 Q60 62 56 84Z" fill="${sac}" ${s()}/>` };
      case 'drakula': return { on: `<path d="M54 90 Q50 44 100 40 Q150 44 146 90 Q142 62 122 58 L100 76 L78 58 Q58 62 54 90Z" fill="${sac}" ${s()}/><path d="M80 48 Q100 42 120 48" fill="none" stroke="#fff" stroke-width="1.6" opacity=".35"/>` };
      case 'geriTarali': return { on: `<path d="M56 86 Q50 42 100 38 Q150 42 144 86 Q138 56 100 56 Q62 56 56 86Z" fill="${sac}" ${s()}/>${[74, 90, 110, 126].map((x) => `<path d="M${x} 46 Q${x + 4} 54 ${x + 2} 62" fill="none" stroke="#5a4a5e" stroke-width="1.6"/>`).join('')}` };
      case 'cadi': return { arka: `<path d="M52 140 Q40 70 70 60 M148 140 Q160 70 130 60" fill="none" stroke="${sac}" stroke-width="16" stroke-linecap="round"/>`, on: `<ellipse cx="100" cy="64" rx="70" ry="12" fill="#1b1826" ${s()}/><path d="M62 62 L104 -6 Q110 4 118 0 L138 62Z" fill="#2a2440" ${s()}/><path d="M66 54 h70" stroke="#6b3f86" stroke-width="7"/><rect x="94" y="49" width="12" height="10" fill="none" stroke="#d8b062" stroke-width="2.4"/>` };
      case 'fotr': return { on: `<ellipse cx="100" cy="66" rx="64" ry="11" fill="#1f1d1a" ${s()}/><path d="M64 64 Q62 30 100 28 Q138 30 136 64Z" fill="#2c2924" ${s()}/><path d="M86 30 Q100 40 114 30" fill="none" stroke="#1b1916" stroke-width="3"/><path d="M64 58 h72" stroke="#7a2f4f" stroke-width="6"/>` };
      case 'bone': return { on: `<path d="M56 76 Q52 34 100 32 Q148 34 144 76 Q100 62 56 76Z" fill="#f4f4f4" ${s()}/><path d="M60 70 Q100 56 140 70" fill="none" stroke="#7aa6b8" stroke-width="5"/>` };
      case 'kar': return { on: `<path d="M54 92 Q50 34 100 30 Q150 34 146 92 L146 82 Q100 70 54 82Z" fill="#1f1f24" ${s()}/>${[60, 70, 80].map((y) => `<path d="M56 ${y} Q100 ${y - 8} 144 ${y}" fill="none" stroke="#33333b" stroke-width="2"/>`).join('')}` };
      case 'kapsonSiyah': return { arka: `<path d="M36 160 Q30 36 100 26 Q170 36 164 160Z" fill="#141416" ${s()}/>`, on: `<path d="M52 110 Q52 46 100 40 Q148 46 148 110 Q140 56 100 54 Q60 56 52 110Z" fill="#1d1d21" ${s()}/>` };
      case 'kurt': return { arka: `<path d="M56 70 L48 18 L84 50Z M144 70 L152 18 L116 50Z" fill="#6b4f35" ${s()}/><path d="M60 60 L54 30 L76 52Z M140 60 L146 30 L124 52Z" fill="#c9a07a"/>`, on: `<path d="M52 96 L46 74 L58 78 L56 60 L70 66 L74 48 L86 60 L100 46 L114 60 L126 48 L130 66 L144 60 L142 78 L154 74 L148 96 Q100 70 52 96Z" fill="#5a4230" ${s()}/>` };
      case 'cellat': return { on: `<path d="M50 150 Q42 36 100 22 Q158 36 150 150 L150 110 Q100 128 50 110Z" fill="#1a1414" ${s()}/><path d="M66 88 Q78 80 92 88 Q78 104 66 88Z M108 88 Q122 80 134 88 Q122 104 108 88Z" fill="#000"/>`, gozUst: true };
      case 'soytari': return { on: `<path d="M56 74 Q56 44 100 42 Q144 44 144 74Z" fill="#b5303f" ${s()}/><path d="M60 64 Q30 30 22 60 M100 44 Q100 0 112 4 M140 64 Q170 30 178 60" fill="none" stroke="${OL}" stroke-width="2"/><path d="M58 68 Q34 22 20 58 Q40 46 58 68Z" fill="#2f5bb5" ${s(1.8)}/><path d="M92 46 Q96 -2 116 6 Q104 22 108 46Z" fill="#e0b64a" ${s(1.8)}/><path d="M142 68 Q166 22 180 58 Q160 46 142 68Z" fill="#2f5bb5" ${s(1.8)}/>${[[20, 60], [116, 6], [180, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="#ffd23f" ${s(1.4)}/>`).join('')}` };
      case 'sargi': return { on: `<path d="M56 84 Q52 44 100 42 Q148 44 144 84 Q140 62 100 60 Q60 62 56 84Z" fill="${sac}" ${s()}/><path d="M56 70 Q100 52 146 64 L146 76 Q100 64 56 82Z" fill="#f2efe6" ${s(1.6)}/><path d="M140 64 l8 10" stroke="#c0392b" stroke-width="3"/>` };
      default: return { on: `<path d="M56 84 Q52 44 100 42 Q148 44 144 84 Q140 62 100 60 Q60 62 56 84Z" fill="${sac}" ${s()}/>` };
    }
  }
  function yaka(t, u) {
    const govde = `<path d="M22 220 Q24 162 100 150 Q176 162 178 220Z" fill="${u}" ${s()}/>`;
    switch (t) {
      case 'uniforma': return govde + `<path d="M100 152 v68" stroke="${koyu(u, .6)}" stroke-width="2"/>${[168, 186, 204].map((y) => `<circle cx="106" cy="${y}" r="3" fill="#e0b64a" ${s(1)}/>`).join('')}<path d="M70 156 l30 14 l30 -14" fill="none" stroke="${koyu(u, .6)}" stroke-width="4"/><path d="M34 172 h24 v6 h-24z" fill="#e0b64a" ${s(1)}/>`;
      case 'palto': return govde + `<path d="M76 152 L100 196 L124 152 L134 160 L104 220 M76 152 L66 160 L96 220" fill="${koyu(u, .8)}" ${s(1.6)}/><path d="M90 160 L100 182 L110 160Z" fill="#e8e0d0" ${s(1.2)}/>`;
      case 'cubbe': return govde + `<path d="M84 152 Q100 172 116 152" fill="none" stroke="#d8b062" stroke-width="3"/><path d="M100 160 v60" stroke="#d8b062" stroke-width="2"/>`;
      case 'onluk': return govde + `<path d="M70 156 L76 220 M130 156 L124 220" stroke="${koyu(u, .8)}" stroke-width="2"/><path d="M84 152 L100 170 L116 152" fill="#5a7a9a" ${s(1.4)}/>`;
      case 'zirh': return govde + `<path d="M40 190 Q100 170 160 190 M50 206 Q100 188 150 206" fill="none" stroke="${koyu(u, .6)}" stroke-width="3"/><circle cx="46" cy="172" r="12" fill="${koyu(u, 1.2 > 1 ? .9 : .9)}" ${s()}/><circle cx="154" cy="172" r="12" fill="${koyu(u, .9)}" ${s()}/>`;
      case 'pelerin': return `<path d="M18 220 Q20 158 100 148 Q180 158 182 220Z" fill="#2f5a2c" ${s()}/><path d="M60 158 Q100 196 140 158" fill="${u}" ${s(1.6)}/><circle cx="100" cy="176" r="5" fill="#d8b062" ${s(1)}/>`;
      case 'oduncu': return govde + [50, 75, 100, 125, 150].map((x) => `<path d="M${x} 156 v64" stroke="#5a1414" stroke-width="3" opacity=".7"/>`).join('') + [172, 196].map((y) => `<path d="M26 ${y} h148" stroke="#5a1414" stroke-width="3" opacity=".7"/>`).join('');
      case 'takim': return govde + `<path d="M80 152 L100 200 L120 152Z" fill="#f2f2f2" ${s(1.4)}/><path d="M96 162 l4 30 l4 -30 l-4 -6z" fill="#9e2a3c" ${s(1.2)}/><path d="M80 152 L96 210 L66 160 M120 152 L104 210 L134 160" fill="${koyu(u, .8)}" ${s(1.4)}/>`;
      case 'yakaDik': return govde + `<path d="M58 160 L44 112 L84 148Z M142 160 L156 112 L116 148Z" fill="#8a1424" ${s()}/><path d="M86 154 L100 176 L114 154" fill="#f2f2f2" ${s(1.4)}/>`;
      case 'yirtik': return `<path d="M22 220 Q24 162 100 150 Q176 162 178 220 L168 206 L160 220 L148 204 L140 220 L120 206 L110 220 L94 204 L84 220 L66 206 L56 220 L40 206 L32 220Z" fill="${u}" ${s()}/><path d="M60 156 Q100 150 140 156 L126 170 L114 160 L100 174 L86 160 L74 170Z" fill="#6b4f35" ${s(1.4)}/>`;
      case 'soytari': return `<path d="M22 220 Q24 162 100 150 L100 220Z" fill="#b5303f" ${s()}/><path d="M100 150 Q176 162 178 220 L100 220Z" fill="#2f5bb5" ${s()}/><path d="M60 156 L74 174 L88 158 L100 176 L112 158 L126 174 L140 156" fill="#ffd23f" ${s(1.6)}/>`;
      case 'gomlek': return govde + `<path d="M84 152 L100 168 L116 152" fill="none" stroke="${koyu(u, .6)}" stroke-width="3"/>`;
      default: return govde;
    }
  }
  function ek(t, c) {
    const el = (x, y) => `<circle cx="${x}" cy="${y}" r="9" fill="${c.ten}" ${s(1.6)}/>`;
    switch (t) {
      case 'dirgen': return `<path d="M164 220 L170 120" stroke="#6b4226" stroke-width="5"/><path d="M158 128 Q170 120 182 128 M158 128 L156 106 M170 122 L170 100 M182 128 L184 106" fill="none" stroke="#9aa3ad" stroke-width="3.4"/>${el(168, 176)}`;
      case 'rozet': return `<path d="M128 176 l8 -6 l8 6 l-2 10 h-12z" fill="#e0b64a" ${s(1.4)}/><circle cx="136" cy="179" r="2.6" fill="#a07a20"/>`;
      case 'madalya': return `<path d="M62 162 l6 14 l6 -14" fill="#9e2a3c" ${s(1)}/><circle cx="68" cy="182" r="7" fill="#e0b64a" ${s(1.2)}/><path d="M84 162 l6 14 l6 -14" fill="#2e86c1" ${s(1)}/><circle cx="90" cy="182" r="7" fill="#c9c9c9" ${s(1.2)}/>`;
      case 'buyutec': return `<path d="M164 214 L148 186" stroke="#5a3a22" stroke-width="7" stroke-linecap="round"/><circle cx="138" cy="170" r="20" fill="#cfe8ff66" stroke="#d8b062" stroke-width="5"/><path d="M130 160 q6 -4 12 0" stroke="#fff" stroke-width="2" fill="none"/>${el(158, 202)}`;
      case 'parsomen': return `<rect x="122" y="168" width="56" height="40" rx="4" fill="#f1e3c0" ${s(1.6)}/><path d="M130 178 h40 M130 186 h34 M130 194 h38" stroke="#8a6a44" stroke-width="2"/><circle cx="122" cy="188" r="7" fill="#e2cfa0" ${s(1.4)}/><circle cx="178" cy="188" r="7" fill="#e2cfa0" ${s(1.4)}/>`;
      case 'steteskop': return `<path d="M82 156 Q70 196 96 204 Q116 206 116 186" fill="none" stroke="#333" stroke-width="3.4"/><circle cx="116" cy="182" r="7" fill="#c9d2d8" ${s(1.6)}/><path d="M118 156 Q130 170 124 182" fill="none" stroke="#333" stroke-width="3.4"/><path d="M140 168 h8 v-8 h6 v8 h8 v6 h-8 v8 h-6 v-8 h-8z" fill="#c43a52" stroke="#24160f" stroke-width="1"/>`;
      case 'kalkan': return `<path d="M132 160 h46 v24 Q178 210 155 220 Q132 210 132 184Z" fill="#2e5a8a" ${s()}/><path d="M155 164 v52 M136 184 h38" stroke="#e0b64a" stroke-width="4"/>`;
      case 'yay': return `<path d="M154 120 Q192 170 154 220" fill="none" stroke="#7a4a22" stroke-width="5"/><path d="M154 120 L154 220" stroke="#eee" stroke-width="1.2"/>${el(166, 172)}`;
      case 'balta': return `<path d="M162 220 L150 128" stroke="#6b4226" stroke-width="7" stroke-linecap="round"/><path d="M146 128 Q176 112 186 140 Q166 136 152 150Z" fill="#b7bfc6" ${s(1.8)}/><path d="M178 122 Q186 130 186 140" stroke="#fff" stroke-width="2" fill="none"/>${el(158, 186)}`;
      case 'kure': return `<ellipse cx="100" cy="212" rx="34" ry="8" fill="#3a2a1a" ${s(1.6)}/><circle cx="100" cy="186" r="26" fill="#9fd8ff88" stroke="#d8b062" stroke-width="3"/><circle cx="92" cy="178" r="7" fill="#fff" opacity=".6"/><path d="M90 194 q10 -12 20 0" stroke="#b79cf0" stroke-width="2" fill="none"/>${el(70, 196)}${el(130, 196)}`;
      case 'kusak': return `<path d="M60 160 L150 214" stroke="#c43a52" stroke-width="12"/><path d="M60 160 L150 214" stroke="#d8b062" stroke-width="3"/><circle cx="104" cy="186" r="8" fill="#e0b64a" ${s(1.4)}/>`;
      case 'mikrofon': return `<path d="M150 220 L146 180" stroke="#333" stroke-width="5"/><rect x="136" y="150" width="20" height="30" rx="10" fill="#555" ${s(1.6)}/><path d="M140 160 h12 M140 166 h12" stroke="#888" stroke-width="2"/>${el(148, 190)}`;
      case 'yumruk': return `<rect x="132" y="168" width="34" height="30" rx="10" fill="${c.ten}" ${s(1.8)}/><path d="M140 168 v12 M148 168 v12 M156 168 v12" stroke="${OL}" stroke-width="1.6"/>`;
      case 'dua': return `<path d="M88 220 L96 168 Q100 160 104 168 L112 220Z" fill="${c.ten}" ${s(1.8)}/><path d="M100 166 v54" stroke="${OL}" stroke-width="1.4"/>${[[60, 150], [146, 150], [40, 130]].map(([x, y]) => `<path d="M${x} ${y} l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3z" fill="#ffe27a"/>`).join('')}`;
      case 'tilsim': return `<path d="M80 154 Q100 176 120 154" fill="none" stroke="#d8b062" stroke-width="2"/><circle cx="100" cy="178" r="9" fill="#c43a52" stroke="#d8b062" stroke-width="3"/><circle cx="97" cy="175" r="2.4" fill="#fff" opacity=".7"/>`;
      case 'yarasa': return `<path d="M140 176 q8 -12 16 0 q8 -12 16 0 q-8 2 -16 12 q-8 -10 -16 -12z" fill="#1b0d14" ${s(1.4)}/><circle cx="152" cy="178" r="1.4" fill="#d11a2a"/><circle cx="160" cy="178" r="1.4" fill="#d11a2a"/>`;
      case 'iksir': return `<path d="M140 186 Q140 172 150 168 v-10 h12 v10 Q172 172 172 186 Q172 210 156 210 Q140 210 140 186Z" fill="#7ad36b" ${s(1.8)}/><rect x="148" y="150" width="16" height="8" fill="#8a5a2b" ${s(1.4)}/><circle cx="152" cy="190" r="3" fill="#e8ffe0" opacity=".7"/><circle cx="160" cy="182" r="2" fill="#e8ffe0" opacity=".7"/>${el(144, 204)}`;
      case 'zarf': return `<rect x="132" y="170" width="46" height="32" rx="3" fill="#f4ead0" ${s(1.6)}/><path d="M132 170 L155 188 L178 170" fill="none" ${s(1.6)}/><circle cx="155" cy="188" r="5" fill="#9e2a3c" ${s(1)}/>${el(136, 200)}`;
      case 'sabun': return `<rect x="134" y="186" width="34" height="20" rx="6" fill="#bfe6f2" ${s(1.6)}/>${[[146, 172, 8], [160, 160, 6], [140, 150, 5], [170, 176, 4]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#e8f8ff66" stroke="#9fd8ff" stroke-width="1.6"/>`).join('')}`;
      case 'tabanca': return `<path d="M134 182 h40 v10 h-28 l-4 16 h-10 l2 -16 h-0z" fill="#3a3a40" ${s(1.6)}/>${el(140, 200)}`;
      case 'bicak': return `<path d="M156 214 L156 196" stroke="#4a2a1a" stroke-width="7" stroke-linecap="round"/><path d="M150 196 h12 M156 194 L150 150 Q162 160 162 194Z" fill="#d7dde2" ${s(1.6)}/>${el(156, 206)}`;
      case 'pence': return [[44, 196], [156, 196]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="13" fill="#6b4f35" ${s(1.6)}/>${[-8, 0, 8].map((d) => `<path d="M${x + d} ${y - 10} l-2 -10 l5 8z" fill="#f4f1e6" ${s(1)}/>`).join('')}`).join('');
      case 'ilmik': return `<path d="M160 120 v40" stroke="#c9a870" stroke-width="5"/><ellipse cx="160" cy="176" rx="14" ry="18" fill="none" stroke="#c9a870" stroke-width="5"/><path d="M154 156 h12 M154 162 h12" stroke="#8a6a44" stroke-width="2"/>`;
      case 'cingirak': return `<path d="M160 220 L150 168" stroke="#6b4226" stroke-width="5"/><circle cx="150" cy="160" r="12" fill="#f7e0cf" ${s(1.6)}/><path d="M138 152 l-8 -10 M150 148 v-12 M162 152 l8 -10" stroke="${OL}" stroke-width="2"/><circle cx="130" cy="142" r="4" fill="#ffd23f" ${s(1)}/><circle cx="150" cy="136" r="4" fill="#ffd23f" ${s(1)}/><circle cx="170" cy="142" r="4" fill="#ffd23f" ${s(1)}/>${el(158, 196)}`;
      case 'soru': return [[150, 60, 30], [42, 80, 22], [162, 140, 18]].map(([x, y, f]) => `<text x="${x}" y="${y}" font-size="${f}" font-weight="900" font-family="Georgia,serif" fill="#f2efe6" stroke="${OL}" stroke-width="1.4">?</text>`).join('');
      default: return '';
    }
  }

  let sayac = 0;
  function portre(rolAd, takim) {
    const c = ROL[rolAd] || ROL['Köylü'], id = 'k' + (++sayac);
    const b = baslik(c.b, c), ten = c.ten;
    const kulak = c.kurt ? '' : `<ellipse cx="52" cy="104" rx="8" ry="11" fill="${ten}" ${s()}/><ellipse cx="148" cy="104" rx="8" ry="11" fill="${ten}" ${s()}/>`;
    const yuz = `<path d="M54 100 Q52 56 100 52 Q148 56 146 100 Q146 146 100 148 Q54 146 54 100Z" fill="${ten}" ${s()}/>`;
    const kurtAgiz = c.kurt ? `<path d="M78 112 Q100 104 122 112 Q124 134 100 140 Q76 134 78 112Z" fill="#c9a07a" ${s(1.6)}/><ellipse cx="100" cy="114" rx="8" ry="5" fill="#1b1206"/>` : `<path d="M100 104 Q96 114 100 116" fill="none" stroke="${koyu(ten, .7)}" stroke-width="2.4"/>`;
    const yanak = `<ellipse cx="72" cy="116" rx="8" ry="4.5" fill="${c.yanak ? '#ff6b7a' : '#e88a8a'}" opacity="${c.yanak ? .9 : .4}"/><ellipse cx="128" cy="116" rx="8" ry="4.5" fill="${c.yanak ? '#ff6b7a' : '#e88a8a'}" opacity="${c.yanak ? .9 : .4}"/>`;
    const sakal = c.sakal ? `<path d="M64 120 Q64 158 100 166 Q136 158 136 120 Q120 140 100 136 Q80 140 64 120Z" fill="${c.sakal}" ${s()}/>` : '';
    const biyik = c.biyik ? `<path d="M80 118 Q90 110 100 116 Q110 110 120 118 Q110 122 100 119 Q90 122 80 118Z" fill="${c.sac === '#888' || c.sac === '#999' ? '#9a9a9a' : '#3a2414'}" ${s(1.4)}/>` : '';
    const yara = c.yara ? `<path d="M118 84 L130 106 M120 92 l6 -2 M124 100 l6 -2" stroke="#a0524a" stroke-width="2.2"/>` : '';
    const ben = c.ben ? `<circle cx="124" cy="122" r="2.6" fill="#3a2a1a"/>` : '';
    const kupe = c.kupe ? `<circle cx="50" cy="118" r="5" fill="none" stroke="#d8b062" stroke-width="2.4"/><circle cx="150" cy="118" r="5" fill="none" stroke="#d8b062" stroke-width="2.4"/>` : '';
    const gozluk = c.gozluk ? `<circle cx="80" cy="98" r="12" fill="#cfe8ff33" stroke="#d8b062" stroke-width="2.4"/><circle cx="120" cy="98" r="12" fill="#cfe8ff33" stroke="#d8b062" stroke-width="2.4"/><path d="M92 97 Q100 93 108 97" fill="none" stroke="#d8b062" stroke-width="2.4"/>` : '';
    const maske = c.maske ? `<path d="M58 116 Q100 108 142 116 L140 140 Q100 152 60 140Z" fill="#2a2a30" ${s()}/>` : '';
    const goz = b.gozUst ? '' : gozler(c.g);
    const arka = (c.arka === 'pelerin' ? `<path d="M10 220 Q8 140 40 120 L100 150 L160 120 Q192 140 190 220Z" fill="#8a1424" ${s()}/>` : '') + (c.arka === 'okluk' ? `<rect x="36" y="110" width="18" height="70" rx="4" transform="rotate(-20 45 145)" fill="#7a4a22" ${s()}/>${[0, 8, 16].map((d) => `<path d="M${30 + d} 112 l-8 -22" stroke="#eee" stroke-width="2"/><path d="M${22 + d} 90 l-4 -6 l8 2z" fill="#c43a52"/>`).join('')}` : '');
    return `<svg viewBox="0 0 200 220" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${arkaPlan(takim, id)}${arka}${b.arka || ''}${yaka(c.y, c.u)}
      <path d="M86 132 h28 v24 Q100 162 86 156Z" fill="${koyu(ten, .9)}" ${s()}/>${kulak}${yuz}${yanak}${kaslar(c.k)}${goz}${kurtAgiz}${maske}${sakal}${biyik}${agiz(c.a)}${yara}${ben}${kupe}${gozluk}${b.on}${ek(c.e, c)}</svg>`;
  }

  const TAKIM_AD = { kasaba: 'Kasaba', vampir: 'Vampir', tarafsiz: 'Tarafsız' };
  // Kartın ön yüzü: çerçeve + portre + isim şeridi + yetenek yazısı
  function kartOn(rolAd, takim, yazi, o = {}) {
    return `<div class="gk-kart gk-${takim}${o.kucuk ? ' gk-kucuk' : ''}">
      <div class="gk-cerceve"><div class="gk-ust"><span class="gk-takim">${TAKIM_AD[takim] || ''}</span></div>
      <div class="gk-resim">${portre(rolAd, takim)}</div>
      <div class="gk-serit"><b>${rolAd}</b></div>
      ${o.kucuk ? '' : `<p class="gk-yazi">${String(yazi || '').replace(/[<>&]/g, '')}</p>`}</div></div>`;
  }
  function kartArka(o = {}) {
    return `<div class="gk-kart gk-arka${o.kucuk ? ' gk-kucuk' : ''}"><div class="gk-cerceve"><svg viewBox="0 0 200 280" aria-hidden="true">
      <defs><pattern id="gkDesen" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M10 0 L20 10 L10 20 L0 10Z" fill="none" stroke="#d8b06233" stroke-width="1.2"/></pattern></defs>
      <rect width="200" height="280" fill="#2a1220"/><rect width="200" height="280" fill="url(#gkDesen)"/>
      <rect x="12" y="12" width="176" height="256" rx="10" fill="none" stroke="#d8b062" stroke-width="2"/><rect x="20" y="20" width="160" height="240" rx="8" fill="none" stroke="#d8b06288" stroke-width="1"/>
      <circle cx="100" cy="120" r="44" fill="#f2d7a0"/><circle cx="116" cy="108" r="40" fill="#2a1220"/>
      <path d="M60 176 L70 156 L80 170 L92 146 L104 170 L116 152 L128 172 L140 160 L144 176Z" fill="#12060c" stroke="#d8b062" stroke-width="1"/>
      <text x="100" y="212" text-anchor="middle" font-family="Alegreya SC, Georgia, serif" font-size="24" font-weight="700" fill="#d8b062">Frostfang</text></svg></div></div>`;
  }
  window.GK_KART = { portre, kartOn, kartArka };
})();
