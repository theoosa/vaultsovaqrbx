// Relatório de uma configuração: linha do tempo por etapa e por rebirth. Uso: node report.js [melhor|ativo] [perfil]
'use strict';
const { loadConfig, simulate } = require('./sim');
const fs = require('fs');
const path = require('path');

function build(base, p) {
  const cfg = JSON.parse(JSON.stringify(base));
  if (!p) return cfg;
  cfg.rebirth.first = p.first;
  cfg.rebirth.growth = p.gq;
  cfg.training.rebirthMult = { Base: 1, PerRebirth: 0, Growth: p.gm };
  const st = [];
  const gates = p.gg || [0, 2, 8, 14, 20, 26];
  for (let i = 0; i < 6; i++) st.push({ id: 'G' + (i + 1), world: 1, mult: p.g[i], minR: gates[i], group: false });
  if (p.m) for (let i = 0; i < 6; i++) st.push({ id: 'M' + (i + 1), world: 2, mult: p.m[i], minR: p.mg[i], group: false });
  st.push({ id: 'Grupo', mult: 2, minR: 0, group: true });
  cfg.training.stations = st;
  return cfg;
}
const mmss = (t) => `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`;
const sci = (x) => (x >= 1e6 ? x.toExponential(2) : String(Math.round(x)));

function report(cfg, profile, label) {
  const r = simulate(cfg, profile);
  const L = r.log;
  console.log(`\n=== ${label} | perfil ${JSON.stringify(profile)} ===`);
  console.log('Etapa | 1ª vitória | R | Força/Rec | herói | pets | estação');
  for (let n = 1; n <= 30; n++) {
    const s = L.stages[n];
    if (!s) { console.log(`${n} | não alcançou em ${profile.maxMinutes || 300} min`); break; }
    console.log(`${n} | ${mmss(s.t)} | ${s.R} | ${(s.F / s.rec).toFixed(2)} | ×${s.heroMult} | ×${s.petMult.toFixed(2)} | ×${s.station}`);
  }
  console.log('Rebirth | em | ciclo | etapa máx | próx. requisito');
  for (const x of L.rebirths) console.log(`R${x.R} | ${mmss(x.t)} | ${mmss(x.cycle)} | ${x.etapaMax} | ${sci(x.nextReq)}`);
  console.log('Estações liberadas:', L.stations.map((x) => `${mmss(x.t)} M${x.world} R${x.R} ×${x.from}→×${x.mult}`).join(' · '));
  console.log('Heróis:', L.heroes.map((h) => `${mmss(h.t)} ×${h.mult}`).join(' · '));
  console.log('Ovos:', L.eggs.map((e) => `${mmss(e.t)} ${e.egg.replace('Egg', '')}:${e.rarity}`).join(' · '));
  if (L.world2) console.log('Metrópolis em', mmss(L.world2.t), 'R', L.world2.R);
  return r;
}

if (require.main === module) {
  const base = loadConfig();
  const which = process.argv[2] || 'ativo';
  const prof = { clicks: 3, pets: 'plausible', maxMinutes: 300 };
  if (which === 'ativo') report(base, prof, 'Config ATIVO');
  else {
    const m = JSON.parse(fs.readFileSync(path.join(__dirname, which + '.json'), 'utf8'));
    report(build(base, m.B ? m.B.p : m.p), prof, which);
  }
}
module.exports = { build, report };
