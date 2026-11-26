// Variações arredondadas em volta do ótimo por conteúdo (Gotham 40 / Metrópolis 60).
'use strict';
const { loadConfig } = require('./sim');
const { build } = require('./report');
const { metrics } = require('./compare');
const base = loadConfig();
const mm = (t) => (t == null ? '—' : `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`);
const M = [12, 30, 70, 165, 400, 950], MG = [0, 19, 21, 23, 25, 27];
const V = {
  'ótimo bruto': require('./melhor_porconteudo.json').p,
  'A gm1.4 G25 gates 0/3/6/9/12/15': { first: 60, gq: 2.5, gm: 1.4, g: [1, 2, 3.5, 7, 13, 25], gg: [0, 3, 6, 9, 12, 15], m: M, mg: MG },
  'B gm1.45 G25 gates 0/2/5/8/11/13': { first: 60, gq: 2.5, gm: 1.45, g: [1, 2, 3.5, 7, 13, 25], gg: [0, 2, 5, 8, 11, 13], m: M, mg: MG },
  'C gm1.45 G30 gates 0/2/4/7/10/12': { first: 60, gq: 2.5, gm: 1.45, g: [1, 2, 4, 8, 15, 30], gg: [0, 2, 4, 7, 10, 12], m: M, mg: MG },
  'D gm1.5 G25 gates 0/2/5/8/11/13': { first: 60, gq: 2.5, gm: 1.5, g: [1, 2, 3.5, 7, 13, 25], gg: [0, 2, 5, 8, 11, 13], m: M, mg: MG },
  'E gm1.45 G40 gates 0/2/4/6/9/12': { first: 60, gq: 2.5, gm: 1.45, g: [1, 2.5, 5, 10, 20, 40], gg: [0, 2, 4, 6, 9, 12], m: M, mg: MG },
};
console.log('variante | R1 | etapa 6 | Gotham | Metrópolis (desde a entrada) | soma | R entrada→fim | q | treino G/M | erro');
for (const [k, p] of Object.entries(V)) {
  const m = metrics(build(base, p), p, { clicks: 3, pets: 'plausible', maxMinutes: 300, trainCap: 300 });
  console.log([k, mm(m.R1), mm(m.s6), mm(m.gotham), mm(m.metro), mm(m.total), `${m.rG}→${m.rEnd}`, `${m.qmin.toFixed(2)}–${m.qmax.toFixed(2)}`, `${Math.round(m.trainG * 100)}/${Math.round(m.trainM * 100)}%`, m.score.toFixed(2)].join(' | '));
}
