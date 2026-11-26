// Sensibilidade do RECOMENDADO e do ATIVO por perfil (Claude, 26/11/2026). Uso: node sensitivity.js
'use strict';
const { loadConfig } = require('./sim');
const { build } = require('./report');
const { SCENARIOS, metrics } = require('./compare');
const base = loadConfig();
const mmss = (t) => (t == null ? '—' : `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`);
const PROFILES = {
  'F2P sem pets, 3 cliques/s': { clicks: 3, pets: 'none' },
  'F2P pets plausíveis (base)': { clicks: 3, pets: 'plausible' },
  'Sorte alta (topo 3% dos ovos)': { clicks: 3, pets: 'lucky' },
  'Sem clicar (só passivo)': { clicks: 0, pets: 'plausible' },
  '4 cliques/s': { clicks: 4, pets: 'plausible' },
  'Grupo 2× (comparação)': { clicks: 3, pets: 'plausible', group: true },
  'Boost 2× sempre (comparação)': { clicks: 3, pets: 'plausible', boost: true },
};
for (const name of ['ATIVO (Config hoje)', 'RECOMENDADO']) {
  const p = SCENARIOS[name];
  console.log(`\n== ${name} ==\nperfil | 1º rebirth | etapa 6 | fim Gotham | Metrópolis | total | R final`);
  for (const [pn, prof] of Object.entries(PROFILES)) {
    const m = metrics(build(base, p), p, Object.assign({ maxMinutes: 400, trainCap: 300 }, prof));
    console.log([pn, mmss(m.R1), mmss(m.s6), mmss(m.gotham), mmss(m.metro), mmss(m.total), m.rEnd].join(' | '));
  }
}
