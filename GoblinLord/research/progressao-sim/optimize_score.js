'use strict';
const ln2 = (x) => Math.log(x) * Math.log(x);
// Metas do Théo (26/11): Gotham ~40 min; Gotham+Metrópolis ~1 h acumulada (antes: proposta de 100 min).
// Metas do Théo (26/11), POR CONTEÚDO (não acumuladas): Gotham ~40 min; Metrópolis ~60 min desde a 1ª etapa de Metrópolis; Abismo ~3 h (fora daqui).
const TARGET = { firstRebirth: 60, gotham: 40 * 60, metro: 60 * 60, stage6By: 10 * 60, gapGotham: 6 * 60, gapMetro: 10 * 60 };
const PROFILE = { clicks: 3, pets: 'plausible', maxMinutes: 240, trainCap: 300 }; // jogador real: treina até conseguir a próxima etapa (teto 5 min)


function score(r, part, p) {
  const L = r.log, terms = {};
  const add = (k, v) => { terms[k] = (terms[k] || 0) + v; };
  const R1 = L.rebirths[0];
  add('rebirth1', R1 ? 4 * ln2(R1.t / TARGET.firstRebirth) : 50);
  const g = L.stages[15];
  add('gotham', g ? 4 * ln2(g.t / TARGET.gotham) : 50);
  const s6 = L.stages[6];
  if (!s6 || s6.t > TARGET.stage6By) add('inicio', s6 ? 2 * ln2(s6.t / TARGET.stage6By) : 10);
  const rG = g ? g.R : 0;
  if (rG < p.gg[5]) add('estacoes', 4 * (p.gg[5] - rG) / Math.max(1, p.gg[5]));
  const cyc = L.rebirths.filter((x) => part === 'full' || !g || x.t <= g.t).map((x) => x.cycle);
  for (let i = 1; i < cyc.length; i++) {
    const q = cyc[i] / cyc[i - 1];
    if (q < 0.8) add('ciclos', ln2(q / 0.8));
    if (q > 1.6) add('ciclos', ln2(q / 1.6));
  }
  let prev = 0;
  for (let n = 1; n <= (part === 'full' ? 30 : 15); n++) {
    const s = L.stages[n];
    if (!s) { add('travou', 20); break; }
    const lim = n <= 15 ? TARGET.gapGotham : TARGET.gapMetro;
    if (s.t - prev > lim) add('paredes', ln2((s.t - prev) / lim));
    prev = s.t;
  }
  let lastMax = 0;
  for (const pad of L.pads) { if (pad.stage - lastMax >= 3 && pad.stage > 3) add('pulos', 0.3); lastMax = Math.max(lastMax, pad.stage); }
  // treino: o jogador deve passar ~35–65% do tempo de cada mundo treinando (Venom: alterna treino e etapas)
  const share = (x) => (x < 0.35 ? ln2(x / 0.35) : x > 0.65 ? ln2(x / 0.65) : 0);
  if (g) add('treino', 4 * share(r.final.trainT1 / g.t));
  // estações espalhadas pelo mundo: a i-ésima (i = 1..5 depois da inicial) perto de i/6 da duração do mundo
  const unlockTimes = (world, mults, t0, dur) => {
    let s = 0;
    for (let i = 1; i < 6; i++) {
      const ev = L.stations.find((x) => x.world === world && Math.abs(x.mult - mults[i]) < 1e-9);
      const tt = ev ? ev.t - t0 : dur * 1.5;
      s += 0.5 * ln2((tt + 60) / ((dur * i) / 6 + 60));
    }
    return s;
  };
  if (g) add('espalhamento', unlockTimes(1, p.g, 0, g.t));
  if (part === 'full' && L.world2 && L.stages[30]) {
    const dM = L.stages[30].t - L.world2.t;
    add('espalhamento', unlockTimes(2, p.m, L.world2.t, dM));
    add('treino', 4 * share(r.final.trainT2 / dM));
  }
  if (part === 'full') {
    const e = L.stages[30];
    add('metro', e && L.world2 ? 4 * ln2((e.t - L.world2.t) / TARGET.metro) : 50);
    if (L.world2) {
      const rM = L.rebirths.length ? L.rebirths[L.rebirths.length - 1].R : 0;
      if (rM < p.mg[5]) add('estacoes', 4 * (p.mg[5] - rM) / Math.max(1, p.mg[5]));
      // salto de treino na entrada: estação de Metrópolis disponível × mundo 2,5 contra a última de Gotham disponível
      const gStation = Math.max(...p.g.filter((_, i) => L.world2.R >= p.gg[i]));
      const mAvail = p.m.filter((_, i) => L.world2.R >= p.mg[i]);
      const mStation = mAvail.length ? Math.max(...mAvail) : 1;
      const jump = (2.5 * mStation) / gStation;
      if (jump > 3) add('entrada', ln2(jump / 3));
      if (jump < 1) add('entrada', ln2(jump));
    }
    const lastReq = r.cfg.rebirth.first * Math.pow(r.cfg.rebirth.growth, r.final.R + 1);
    if (lastReq > 1e15) add('precisao', 10 * Math.log10(lastReq / 1e15));
  }
  return { terms, total: Object.values(terms).reduce((a, b) => a + b, 0) };
}


module.exports = { score, TARGET };
