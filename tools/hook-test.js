// Kanca güçlendirmeyi örnek açılışlarla dener: node tools/hook-test.js
const { boostHook } = await import('../server/lib/claude.js');
const samples = [
  ['In 1932, farmers in Western Australia had a big problem with birds eating their wheat.', 'Great Emu War 1932 Western Australia, soldiers with machine guns sent against emus, emus won', 'Great Emu War'],
  ['I woke up at 3:17 AM because my phone buzzed.', 'first-person horror, unknown number texts at 3:17 AM, someone breathing behind the door', ''],
  ['Messi and Ronaldo have been compared for years, so let us look at the stats.', 'Messi 8 Ballon d Or, Ronaldo 5 Ballon d Or', ''],
];
for (const [line, context, hide] of samples) await boostHook(line, { context, hide, voice: 'faceless narrator' });
const { humanizeDesc } = await import('../server/lib/claude.js');
for (const [d, title, hide] of [
  ['Get ready for an incredible journey! This mind-blowing story is not just about snakes, it is a testament to how good intentions can backfire. Did you know this story? 👇 #history #truestories', 'Why Paying for Dead Snakes Backfired #Shorts', 'Cobra Effect'],
  ['Messi vs Ronaldo: who is the real GOAT? Let\'s delve into the stats and settle this epic debate once and for all. Comment 10 or 7! #messi #ronaldo #goat', 'Messi vs Ronaldo: GOAT Stat War #Shorts', ''],
]) console.log('ÖNCE: ' + d + '\nSONRA: ' + (await humanizeDesc(d, { title, hide })) + '\n');
