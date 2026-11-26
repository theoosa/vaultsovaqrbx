// Comparação dos cenários (Claude, 26/11/2026). Uso: node compare.js
'use strict';
const { loadConfig, simulate } = require('./sim');
const { build } = require('./report');
const { score } = require('./optimize_score');
const base = loadConfig();
const mmss = (t) => (t == null ? '—' : `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`);

// Gates de cada escada: a ativa é global 0/1/2/3/5/7; as outras usam gates espalhados por mundo.
const G_GATES = [0, 2, 5, 8, 11, 13];
const M_GATES = [0, 17, 20, 23, 25, 27]; // M1 abre ao entrar no mundo (entrada já exige etapa 15)
const SCENARIOS = {
  'ATIVO (Config hoje)': null,
  'Painel do Théo + rebirth 3×/1,6×': { first: 110, gq: 3, gm: 1.6, g: [1, 2, 3.5, 6, 10, 16], gg: G_GATES, m: [16, 22, 30, 42, 58, 80], mg: M_GATES },
  'Painel do Théo + rebirth 2,5×/1,45×': { first: 60, gq: 2.5, gm: 1.45, g: [1, 2, 3.5, 6, 10, 16], gg: G_GATES, m: [16, 22, 30, 42, 58, 80], mg: M_GATES },
  'Escada ativa por mundo + rebirth 2,5×/1,45×': { first: 60, gq: 2.5, gm: 1.45, g: [1, 4, 10, 20, 35, 50], gg: G_GATES, m: [16, 40, 100, 200, 350, 500], mg: M_GATES },
  'RECOMENDADO': { first: 60, gq: 2.5, gm: 1.45, g: [1, 2, 3.5, 7, 13, 25], gg: G_GATES, m: [16, 35, 75, 170, 375, 800], mg: M_GATES },
  'Recomendado com rebirth 4×/3× (ativo)': { first: 110, gq: 4, gm: 3, g: [1, 2, 3.5, 7, 13, 25], gg: G_GATES, m: [16, 35, 75, 170, 375, 800], mg: M_GATES },
};
module.exports = { SCENARIOS, G_GATES, M_GATES };

function metrics(cfg, p, profile) {
  const r = simulate(cfg, profile); r.cfg = cfg;
  const L = r.log, g = L.stages[15], e = L.stages[30];
  const cyc = L.rebirths.map((x) => x.cycle);
  let qmin = Infinity, qmax = 0;
  for (let i = 1; i < cyc.length; i++) { const q = cyc[i] / cyc[i - 1]; qmin = Math.min(qmin, q); qmax = Math.max(qmax, q); }
  let maxGap = 0, prev = 0;
  for (let n = 1; n <= 30; n++) { const s = L.stages[n]; if (!s) break; maxGap = Math.max(maxGap, s.t - prev); prev = s.t; }
  const maxReq = cfg.rebirth.first * Math.pow(cfg.rebirth.growth, r.final.R);
  return {
    r, R1: L.rebirths[0] && L.rebirths[0].t, s6: L.stages[6] && L.stages[6].t, gotham: g && g.t, metro: e && L.world2 ? e.t - L.world2.t : null, total: e && e.t,
    rG: g && g.R, rEnd: r.final.R, cycMax: Math.max(...cyc), qmin, qmax, maxGap, trainG: g ? r.final.trainT1 / g.t : 0,
    trainM: e && L.world2 ? r.final.trainT2 / (e.t - L.world2.t) : 0, maxReq, score: p ? score(r, 'full', p).total : null,
  };
}

if (require.main === module) {
  const profile = { clicks: 3, pets: 'plausible', maxMinutes: 300, trainCap: 300 };
  console.log('cenário | 1º rebirth | etapa 6 | fim Gotham | Metrópolis | total | R fim Gotham | R final | maior ciclo | q min–máx | maior parede | treino G/M | maior requisito | erro');
  for (const [name, p] of Object.entries(SCENARIOS)) {
    const cfg = build(base, p);
    const m = metrics(cfg, p, profile);
    console.log([name, mmss(m.R1), mmss(m.s6), mmss(m.gotham), mmss(m.metro), mmss(m.total), m.rG, m.rEnd, mmss(m.cycMax),
      `${m.qmin.toFixed(2)}–${m.qmax.toFixed(2)}`, mmss(m.maxGap), `${Math.round(m.trainG * 100)}%/${Math.round(m.trainM * 100)}%`, m.maxReq.toExponential(1), m.score == null ? '—' : m.score.toFixed(2)].join(' | '));
  }
}
module.exports.metrics = metrics;
