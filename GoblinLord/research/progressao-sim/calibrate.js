// Calibração: a simulação, com o Config ATIVO e a política do robô (4 cliques/s, sem ovos), contra os tempos REAIS
// que o robô mediu no Studio em 25/11 (nota T09 - Pets - Execução 25-11, seção 3).
'use strict';
const { loadConfig, simulate } = require('./sim');
const cfg = loadConfig();
const real = {
  rebirths: { 1: 96, 2: 180, 3: 400, 4: 517 },
  stages: { 1: 24, 3: 165, 5: 292, 6: 512, 8: 674 },
  earned: [[171, 10], [306, 49], [411, 88], [517, 186], [682, 796]],
};
const r = simulate(cfg, { clicks: 4, pets: 'none', maxMinutes: 12 });
const earnedAt = (t) => { let e = 0; for (const p of r.log.pads) if (p.t <= t) e = p.earned; return e; };
const rows = [];
for (const [n, t] of Object.entries(real.rebirths)) {
  const s = r.log.rebirths.find((x) => x.R === Number(n));
  rows.push(['Rebirth ' + n, t, s ? Math.round(s.t) : '—']);
}
for (const [n, t] of Object.entries(real.stages)) {
  const s = r.log.stages[n];
  rows.push(['Etapa ' + n + ' (1ª vez)', t, s ? Math.round(s.t) : '—']);
}
for (const [t, e] of real.earned) rows.push(['Vitórias ganhas até ' + t + ' s', e, earnedAt(t)]);
console.log('marco | robô no Studio | simulação');
for (const row of rows) console.log(row.join(' | '));

// Metrópolis: chegada simulada igual à do robô (R8, 12 heróis de Gotham com Batman 32×, Força = Rec da etapa 15, 0 Vitórias)
const realM = { earned: [[110, 931323], [186, 3259629], [306, 17811544], [456, 245185219], [622, 813619408]], rebirths: { 9: 55, 10: 108, 11: 180, 12: 292, 13: 446, 14: 609 } };
const rm = simulate(cfg, { clicks: 4, pets: 'none', maxMinutes: 10.5, startState: (c) => ({
  R: 8, F: c.stages[14].rec, world: 2, etapaMax: 15, heroMult: 32, heroes: new Set(c.heroes.filter((h) => h.w === 1).map((h) => h.id)),
}) });
const earnedM = (t) => { let e = 0; for (const p of rm.log.pads) if (p.t <= t) e = p.earned; return e; };
console.log('\nMetrópolis (desde a chegada) | robô | simulação');
for (const [n, t] of Object.entries(realM.rebirths)) { const s = rm.log.rebirths.find((x) => x.R === Number(n)); console.log('Rebirth ' + n + ' | ' + t + ' | ' + (s ? Math.round(s.t) : '—')); }
for (const [t, e] of realM.earned) console.log('Vitórias até ' + t + ' s | ' + e.toLocaleString('pt-BR') + ' | ' + earnedM(t).toLocaleString('pt-BR'));
