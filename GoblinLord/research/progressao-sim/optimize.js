// Busca determinística dos parâmetros de progressão (Claude, 26/11/2026). Uso: node optimize.js
// Fixos (Config/decisões): etapas e prêmios (×2,5/etapa), heróis, ovos, pets, slots, mundo 2 ×2,5, regra de Metrópolis
// (R1 + etapa 15), estação de grupo 2× fora da escada (só em comparação).
// Livres: requisito inicial (f) e crescimento (gq) do rebirth; crescimento do multiplicador de rebirth (gm);
// escada de Gotham 1·r1^i e gates 0, sG, 2sG…; escada de Metrópolis m0·r2^i e gates G0 + sM·i.
// Perfil base: F2P, 3 cliques/s, pets plausíveis (sequência determinística), sem grupo, sem boost.
//
// Função de erro (soma; menor é melhor). ln² = (ln(medido/alvo))²:
//   rebirth1   4·ln²(t_R1 / 60 s)                       meta aprovada: 1º rebirth ≈ 1 min
//   gotham     4·ln²(t_etapa15 / 40 min)                meta vigente 30–45 min (centro 40)
//   total      4·ln²(t_etapa30 / 100 min)               PROPOSTA: Metrópolis ≈ 60 min ("fim pesado" = 1,5× Gotham)
//   inicio     2·ln²(t_etapa6 / 10 min) se passar        "primeiros ~10 min fáceis; dificuldade sobe perto da 6–7"
//   ciclos     Σ ln²(q/0,8) se q<0,8 e ln²(q/1,6) se q>1,6, q = ciclo(i+1)/ciclo(i)   sem apagar esforço nem parede
//   paredes    Σ ln²(intervalo/limite) entre 1ªs vitórias seguidas (6 min Gotham, 10 min Metrópolis)
//   pulos      0,3 por corrida que libera 3+ etapas novas de uma vez (depois da 3ª)
//   estacoes   4·falta/26 se a última estação do mundo não abre antes de sair dele
//   entrada    ln²(salto/3) se o treino ao entrar em Metrópolis multiplicar mais de 3× (ou cair)
//   precisao   10·log10(req/1e15) se o requisito passar de 1e15 (precisão do número e do ranking)
'use strict';
const { loadConfig, simulate } = require('./sim');
const { build } = require('./report');
const base = loadConfig();

const TARGET = { firstRebirth: 60, gotham: 40 * 60, total: 100 * 60, stage6By: 10 * 60, gapGotham: 6 * 60, gapMetro: 10 * 60 };
const PROFILE = { clicks: 3, pets: 'plausible', maxMinutes: 240, trainCap: 300 }; // jogador real: treina até conseguir a próxima etapa (teto 5 min)
const ln2 = (x) => Math.log(x) * Math.log(x);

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
    add('total', e ? 4 * ln2(e.t / TARGET.total) : 50);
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

const range = (a, b, s) => { const o = []; for (let x = a; x <= b + 1e-9; x += s) o.push(Math.round(x * 1000) / 1000); return o; };
const geo = (a, r) => [0, 1, 2, 3, 4, 5].map((i) => a * Math.pow(r, i));
const gatesStep = (start, step) => [0, 1, 2, 3, 4, 5].map((i) => (i === 0 ? start : start + step * i));

function run(p, part) {
  const cfg = build(base, p);
  const r = simulate(cfg, part === 'full' ? PROFILE : Object.assign({}, PROFILE, { maxMinutes: 90 }));
  r.cfg = cfg;
  return { r, s: score(r, part, p) };
}

// ── Etapa A: Gotham ──
let bestA = null, nA = 0;
for (const first of range(20, 110, 10)) for (const gq of range(1.4, 3.0, 0.1)) for (const gm of range(1.2, 3.2, 0.1))
  for (const r1 of range(1.3, 2.5, 0.1)) for (const sG of [1, 2, 3, 4, 5]) {
    const p = { first, gq, gm, g: geo(1, r1), gg: gatesStep(0, sG) };
    const { s } = run(p, 'gotham'); nA++;
    if (!bestA || s.total < bestA.s.total) bestA = { p, s, r1, sG };
  }
console.log(`A: ${nA} simulações. Melhor Gotham:`, JSON.stringify({ first: bestA.p.first, gq: bestA.p.gq, gm: bestA.p.gm, r1: bestA.r1, sG: bestA.sG, erro: bestA.s }));

// ── Etapa B: Metrópolis + reajuste fino ──
let bestB = null, nB = 0;
const rEntry = run(bestA.p, 'gotham').r.log.stages[15].R;
for (const dq of [-0.1, 0, 0.1]) for (const dm of [-0.1, 0, 0.1]) for (const m0 of [2, 4, 6, 8, 12, 16, 24, 32, 48, 64])
  for (const r2 of range(1.2, 2.0, 0.1)) for (const d of [-4, -2, 0, 2]) for (const sM of [1, 2, 3, 4, 5, 6]) {
    const p = Object.assign({}, bestA.p, { gq: Math.round((bestA.p.gq + dq) * 100) / 100, gm: Math.round((bestA.p.gm + dm) * 100) / 100, m: geo(m0, r2), mg: gatesStep(Math.max(1, rEntry + d), sM) });
    const { s } = run(p, 'full'); nB++;
    if (!bestB || s.total < bestB.s.total) bestB = { p, s, m0, r2, d, sM };
  }
console.log(`B: ${nB} simulações. Melhor jogo todo:`, JSON.stringify({ gq: bestB.p.gq, gm: bestB.p.gm, m0: bestB.m0, r2: bestB.r2, gates: bestB.p.mg, erro: bestB.s }));
require('fs').writeFileSync(require('path').join(__dirname, 'melhor.json'), JSON.stringify({ A: { p: bestA.p, s: bestA.s }, B: { p: bestB.p, s: bestB.s } }, null, 1));
module.exports = { score, run };
