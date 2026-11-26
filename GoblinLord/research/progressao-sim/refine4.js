// Viabilidade da meta 40 + 20 min: (a) corrida sequencial com rebirth mais barato que as etapas; (b) com Patrulha Rápida.
'use strict';
const { loadConfig, simulate } = require('./sim');
const { build } = require('./report');
const { score } = require('./optimize_score');
const base = loadConfig();
const patrulha = process.argv[2] === 'patrulha' ? 3 : undefined;
const PROFILE = { clicks: 3, pets: 'plausible', maxMinutes: 150, trainCap: 300, patrulha };
const geo = (a, r) => [0, 1, 2, 3, 4, 5].map((i) => a * Math.pow(r, i));
let best = null, minMetro = null, n = 0;
for (const first of [40, 60, 90]) for (const gq of [1.8, 2.0, 2.2, 2.5, 2.8, 3.2]) for (const gm of [1.3, 1.45, 1.6, 1.8, 2.0])
 for (const r1 of [1.6, 1.9, 2.2]) for (const a of [1, 2, 3]) for (const s of [2, 3, 4])
  for (const m0 of [16, 48, 128]) for (const r2 of [1.6, 2.2, 2.8, 3.6]) for (const sM of [1, 2, 3]) {
    const gg = [0, a, a + s, a + 2 * s, a + 3 * s, a + 4 * s];
    const p = { first, gq, gm, g: geo(1, r1), gg, m: geo(m0, r2), mg: [0, 1, 2, 3, 4, 5].map((i) => (i === 0 ? 0 : 15 + sM * i)) };
    const cfg = build(base, p);
    const r = simulate(cfg, PROFILE); r.cfg = cfg; n++;
    const sc = score(r, 'full', p); { const L0 = r.log; const dm = L0.stages[30] && L0.world2 ? (L0.stages[30].t - L0.world2.t) / 60 : 999; sc.terms.metro = 4 * Math.log(dm / 20) ** 2; sc.total += sc.terms.metro; }
    const L = r.log; const dM = L.stages[30] && L.world2 ? L.stages[30].t - L.world2.t : Infinity;
    if (!best || sc.total < best.s.total) best = { p, s: sc, g: L.stages[15] && L.stages[15].t / 60, m: dM / 60 };
    if (L.stages[15] && Math.abs(L.stages[15].t / 60 - 40) < 6 && (!minMetro || dM / 60 < minMetro.m)) minMetro = { p, m: dM / 60, g: L.stages[15].t / 60 };
  }
console.log(n, patrulha ? 'COM Patrulha' : 'SEQUENCIAL', '| melhor erro:', best.s.total.toFixed(2), 'G', best.g.toFixed(1), 'M', best.m.toFixed(1), JSON.stringify(best.p), JSON.stringify(best.s.terms));
console.log('menor Metrópolis com Gotham 34–46 min:', minMetro && minMetro.m.toFixed(1), 'min (G', minMetro && minMetro.g.toFixed(1), ')', JSON.stringify(minMetro && minMetro.p));
require('fs').writeFileSync(require('path').join(__dirname, 'meta60b_' + (patrulha ? 'patrulha' : 'sequencial') + '.json'), JSON.stringify({ best, minMetro }, null, 1));
