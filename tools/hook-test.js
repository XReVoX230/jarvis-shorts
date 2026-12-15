// Kanca güçlendirmeyi örnek açılışlarla dener: node tools/hook-test.js
const { boostHook } = await import('../server/lib/claude.js');
const samples = [
  ['In 1932, farmers in Western Australia had a big problem with birds eating their wheat.', 'Great Emu War 1932 Western Australia, soldiers with machine guns sent against emus, emus won', 'Great Emu War'],
  ['I woke up at 3:17 AM because my phone buzzed.', 'first-person horror, unknown number texts at 3:17 AM, someone breathing behind the door', ''],
  ['Messi and Ronaldo have been compared for years, so let us look at the stats.', 'Messi 8 Ballon d Or, Ronaldo 5 Ballon d Or', ''],
];
for (const [line, context, hide] of samples) await boostHook(line, { context, hide, voice: 'faceless narrator' });
