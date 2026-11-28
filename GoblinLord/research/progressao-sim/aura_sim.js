// Auras + rebalance (Claude, 28/11/2026). Uso: node aura_sim.js
// Base: config_aplicado_2611.json (place v63/v65). Cada cenário aplica overrides SEM tocar no arquivo base.
'use strict';
const { loadConfig, simulate } = require('./sim');
const path = require('path');
const base = loadConfig(path.join(__dirname, 'config_aplicado_2611.json'));
const mm = (t) => (t == null ? '—' : `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`);
const HERO_ORDER = base.heroes.map((h) => h.id);
const AURA_IDS = ['Batgirl', 'Batwoman', 'Catwoman', 'GreenArrow', 'WonderWoman', 'Batman', 'Shazam', 'Aquaman', 'MartianManhunter', 'GreenArrowDawn', 'WonderWomanEagle', 'DarkestKnight'];

function build(o) {
  const cfg = JSON.parse(JSON.stringify(base));
  if (o.auras) cfg.auras = o.auras.map((m, i) => ({ id: AURA_IDS[i], at: 2 * (i + 1), mult: m }));
  if (o.heroPrices) cfg.heroes.forEach((h, i) => { if (o.heroPrices[i] != null) h.price = o.heroPrices[i]; });
  if (o.heroMults) cfg.heroes.forEach((h, i) => { if (o.heroMults[i] != null) h.mult = o.heroMults[i]; });
  if (o.eggPrices) cfg.eggs.forEach((e) => { if (o.eggPrices[e.id] != null) e.price = o.eggPrices[e.id]; });
  if (o.rebirth) Object.assign(cfg.rebirth, o.rebirth);
  if (o.rebirthMult) cfg.training.rebirthMult = o.rebirthMult;
  if (o.stations) cfg.training.stations = cfg.training.stations.map((s) => {
    if (s.group) return s;
    const k = s.world + ':' + s.id; return o.stations[k] ? Object.assign({}, s, o.stations[k]) : s;
  });
  if (o.stages) Object.assign(cfg.stages, o.stages(cfg.stages));
  return cfg;
}

function summary(name, o, profile) {
  const P = Object.assign({ clicks: 3, pets: 'plausible', maxMinutes: 400, trainCap: 300 }, profile || {});
  const r = simulate(build(o), P);
  const L = r.log, g = L.stages[15], e = L.stages[30];
  const at = (arr, t) => (arr || []).filter((x) => x.t <= t).length;
  const ev15 = { heroes: at(L.heroes, 900), auras: at(L.auras, 900), eggs: at(L.eggs, 900), rebirths: at(L.rebirths, 900), stations: at(L.stations, 900) };
  const ev10 = { heroes: at(L.heroes, 600), auras: at(L.auras, 600), eggs: at(L.eggs, 600), rebirths: at(L.rebirths, 600) };
  // maior intervalo sem NENHUMA recompensa (herói, aura, ovo, rebirth, estação, etapa nova) nos primeiros 15 min
  const times = [0, ...L.heroes.map((x) => x.t), ...(L.auras || []).map((x) => x.t), ...L.eggs.map((x) => x.t), ...L.rebirths.map((x) => x.t), ...L.stations.map((x) => x.t), ...Object.values(L.stages).map((x) => x.t)].filter((t) => t <= 900).sort((a, b) => a - b);
  let gap = 0; for (let i = 1; i < times.length; i++) gap = Math.max(gap, times[i] - times[i - 1]); gap = Math.max(gap, 900 - times[times.length - 1]);
  const metro = e && L.world2 && L.world2.firstRunT != null ? e.t - L.world2.firstRunT : null;
  const tr = (L.train || []); const trainAfter15 = g ? tr.filter((x) => x.w === 1 && x.t > 900 && x.t <= g.t).reduce((a, x) => a + x.dur, 0) / Math.max(1, g.t - 900) : 0;
  const tr15 = tr.filter((x) => x.t <= 900).reduce((a, x) => a + x.dur, 0) / 900;
  return { trainAfter15, tr15, name, gotham: g && g.t, metro, total: e && e.t, rG: g && g.R, rEnd: r.final.R, ev10, ev15, gap15: gap, trainG: g ? r.final.trainT1 / g.t : 0, r };
}
function line(s) {
  return [s.name, mm(s.gotham), mm(s.metro), s.rG + '→' + s.rEnd,
    `${s.ev10.heroes}h/${s.ev10.auras}a/${s.ev10.eggs}o/${s.ev10.rebirths}r`,
    `${s.ev15.heroes}h/${s.ev15.auras}a/${s.ev15.eggs}o/${s.ev15.rebirths}r/${s.ev15.stations}e`,
    mm(s.gap15), Math.round(s.trainG * 100) + '%', Math.round(s.tr15 * 100) + '%→' + Math.round(s.trainAfter15 * 100) + '%'].join(' | ');
}
function timeline(s, until) {
  const L = s.r.log, ev = [];
  for (const h of L.heroes) ev.push([h.t, `herói ${h.id} ×${h.mult} (${h.price} V)`]);
  for (const a of L.auras || []) ev.push([a.t, `AURA ${a.id} ×${a.mult}`]);
  for (const x of L.eggs) ev.push([x.t, `ovo ${x.egg} → ${x.rarity}`]);
  for (const x of L.rebirths) ev.push([x.t, `rebirth R${x.R}`]);
  for (const x of L.stations) ev.push([x.t, `estação M${x.world} ×${x.mult}`]);
  for (const [n, x] of Object.entries(L.stages)) ev.push([x.t, `etapa ${n}`]);
  ev.sort((a, b) => a[0] - b[0]);
  return ev.filter((x) => x[0] <= until).map((x) => mm(x[0]) + ' ' + x[1]).join('\n');
}
module.exports = { build, summary, line, timeline, base, HERO_ORDER, AURA_IDS };
if (require.main === module) {
  console.log('cenário | Gotham | Metrópolis | R | 10 min (h/a/o/r) | 15 min (h/a/o/r/e) | maior vazio 15 min | treino Gotham');
  const S = {
    'v63 sem auras': {},
    'v63 + auras A (Eyes-like)': { auras: [1.5, 2, 3, 4, 5.5, 7, 9, 11, 13, 16, 19, 22] },
  };
  for (const [k, o] of Object.entries(S)) console.log(line(summary(k, o)));
}
