// Busca com a meta de 26/11 (Gotham ~40 min, total ~60 min). Gotham fica perto do recomendado anterior; Metrópolis e gm livres.
'use strict';
const { loadConfig, simulate } = require('./sim');
const { build } = require('./report');
const { score } = require('./optimize_score');
const base = loadConfig();
const PROFILE = { clicks: 3, pets: 'plausible', maxMinutes: 150, trainCap: 300 };
const geo = (a, r) => [0, 1, 2, 3, 4, 5].map((i) => a * Math.pow(r, i));
let best = null, n = 0;
for (const first of [50, 60]) for (const gq of [2.3, 2.4, 2.5]) for (const gm of [1.4, 1.45, 1.5, 1.6, 1.7])
 for (const r1 of [1.9, 2.0, 2.1, 2.2]) for (const a of [1, 2]) for (const s of [2, 3])
  for (const m0 of [16, 32, 64, 128]) for (const r2 of [2.0, 2.4, 2.8, 3.2, 3.6]) for (const sM of [1, 2]) for (const d of [0, 1]) {
    const gg = [0, a, a + s, a + 2 * s, a + 3 * s, a + 4 * s];
    const p = { first, gq, gm, g: geo(1, r1), gg, m: geo(m0, r2), mg: [0, 1, 2, 3, 4, 5].map((i) => (i === 0 ? 0 : 15 + d + sM * i)) };
    const cfg = build(base, p);
    const r = simulate(cfg, PROFILE); r.cfg = cfg; n++;
    const sc = score(r, 'full', p);
    if (!best || sc.total < best.s.total) best = { p, s: sc };
  }
console.log(n, 'simulações. Melhor:', JSON.stringify(best));
require('fs').writeFileSync(require('path').join(__dirname, 'melhor_meta60.json'), JSON.stringify(best, null, 1));
