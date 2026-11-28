// Simulação determinística da progressão do JLE (Claude, 26/11/2026).
// Lê o Config exportado do place (config_ativo.json) e aplica "overrides" de candidatos SEM copiar números à mão.
// Reproduz a ordem real do jogo:
//   treino: ganho/s = Base × Mundo × Estação × Rebirth × Herói × Pets × Boost; clique = ganho/s × ClickEquivalentSeconds
//   rebirth: req(n) = First × Growth^n; mult(n) = (Base + n×PerRebirth) × Growth^n
//   combate: dano = max(Força×0,1, MinDamage); inimigo normal HP = 0,3×Rec (2 waves × 4); chefe HP = 3×Rec (sozinho)
//   pad: paga WinsReward da última etapa limpa da corrida (um pad por corrida) e volta ao lobby
//   heróis: compra em ordem dentro do mundo; equipa o melhor. Pets: soma dos bônus nos slots (1/2/3 em R0/R2/R5).
// Política do jogador = a do robô que jogou no Studio em 25/11 (para calibrar contra o tempo REAL medido).
'use strict';
const fs = require('fs');
const path = require('path');

function loadConfig(file) {
  return JSON.parse(fs.readFileSync(file || path.join(__dirname, 'config_ativo.json'), 'utf8'));
}

// Tempos de deslocamento/combate calibrados no robô do Studio (ver calibrate()).
const DEFAULT_TIMING = {
  normalStageOverhead: 19, // s por etapa normal com inimigos de 1 golpe (andar 100 studs + 8 alvos + wave)
  bossStageOverhead: 9, // s por etapa de chefe com chefe de 1 golpe
  firstStageExtra: 5, // do spawn/lobby até a 1ª etapa
  padWalk: 6, // da última etapa até o pad
  stationWalk: 6, // lobby → estação
  hitRate: 5.2, // golpes/s (clique ~3,7/s + auto 1/0,65)
  normalTravel: 10, // s andando dentro da etapa normal (entra, 4 posições × 2 waves)
  bossTravel: 3,
};

// Perfil: cliques/s no treino, pets ("none" | "plausible" | "lucky"), boost (comparação), grupo
function makeProfile(o) {
  return Object.assign({ trainCap: 60, name: 'F2P', clicks: 3, pets: 'plausible', boost: false, group: false, maxMinutes: 300 }, o || {});
}

// Sequência determinística de resultados de ovo (quantis de baixa discrepância, sem RNG).
function eggOutcome(egg, k, mode) {
  let q;
  if (mode === 'lucky') q = 0.97 + 0.03 * ((k * 0.6180339887) % 1); // sempre no topo da tabela
  else q = (k * 0.6180339887 + 0.31) % 1; // "plausível": percorre a distribuição de forma uniforme
  let acc = 0;
  for (const p of egg.pool) {
    acc += p.weight / 10000;
    if (q < acc) return p;
  }
  return egg.pool[egg.pool.length - 1];
}

function simulate(cfg, profile, timing) {
  const T = Object.assign({}, DEFAULT_TIMING, timing || {});
  const P = makeProfile(profile);
  const tr = cfg.training, rb = cfg.rebirth, cb = cfg.combat;
  const req = (n) => rb.first * Math.pow(rb.growth, n);
  const rmult = (n) => (tr.rebirthMult.Base + n * tr.rebirthMult.PerRebirth) * Math.pow(tr.rebirthMult.Growth || 1, n);
  const slots = (n) => rb.slotsBase + rb.slotsBonus.filter((s) => n >= s.r).reduce((a, s) => a + s.add, 0);
  const st = { trainT: 0, runT: 0, t: 0, F: 0, R: 0, wins: 0, earned: 0, etapaMax: 0, world: 1, heroes: new Set(), heroMult: 1, pets: [], eggsBought: 0 };
  const log = { stages: {}, rebirths: [], heroes: [], stations: [], eggs: [], cycles: [], pads: [] };
  if (P.startState) Object.assign(st, P.startState(cfg)); // ex.: chegada em Metrópolis
  const boost = P.boost ? 2 : 1;
  // estações: formato antigo (global) ou por mundo ({world})
  const stationsFor = (w, R) => tr.stations.filter((s) => !s.group && (s.world == null || s.world === w) && R >= s.minR);
  const stationMult = (w, R) => {
    let best = 0;
    for (const s of stationsFor(w, R)) best = Math.max(best, s.mult);
    if (P.group) for (const s of tr.stations) if (s.group && (s.world == null || s.world === w)) best = Math.max(best, s.mult);
    return best || 1;
  };
  const petMult = () => {
    const n = slots(st.R);
    const top = st.pets.map((p) => p.bonus).sort((a, b) => b - a).slice(0, n);
    return 1 + top.reduce((a, b) => a + b, 0);
  };
  // Auras (28/11): 1 aura a cada 2 heróis possuídos (contagem global); só a melhor (equipada) conta; multiplica o treino.
  const auraMult = () => { let m = 1; for (const a of (cfg.auras || [])) if (st.heroes.size >= a.at) m = Math.max(m, a.mult); return m; };
  const rate = () => tr.base * tr.worldMult[st.world - 1] * stationMult(st.world, st.R) * rmult(st.R) * st.heroMult * auraMult() * petMult() * boost;
  const trainRate = () => rate() * (1 + P.clicks * tr.clickSec); // passivo + cliques
  const dmg = () => Math.max(st.F * cb.dmgPerF, cb.minDmg);
  const stageList = cfg.stages;
  const W = (w) => cfg.worlds[w - 1];
  const fightEst = (s) => { // mesma estimativa do robô
    const hp = s.boss ? cb.bossHp * s.rec : cb.normalHp * s.rec * 8;
    return hp / (dmg() * 4) + (s.boss ? 0 : 10);
  };
  const stageHits = (s) => {
    const d = dmg();
    return s.boss ? Math.ceil((cb.bossHp * s.rec) / d) : 8 * Math.ceil((cb.normalHp * s.rec) / d);
  };
  const stageTime = (s) => {
    const hits = stageHits(s);
    // golpes acontecem durante o trajeto (auto-ataque por proximidade): o maior dos dois manda
    return s.boss ? Math.max(T.bossStageOverhead, T.bossTravel + hits / T.hitRate)
      : Math.max(T.normalStageOverhead, T.normalTravel + hits / T.hitRate);
  };
  let lastStation = stationMult(1, 0);
  const noteStation = () => {
    const m = stationMult(st.world, st.R);
    if (m !== lastStation) { log.stations.push({ t: st.t, world: st.world, R: st.R, mult: m, from: lastStation }); lastStation = m; }
  };
  const buyHeroes = () => {
    for (const h of cfg.heroes) {
      if (h.w !== st.world || st.heroes.has(h.id)) continue;
      if (st.wins >= h.price) {
        st.wins -= h.price; st.heroes.add(h.id); st.heroMult = Math.max(st.heroMult, h.mult);
        log.heroes.push({ t: st.t, id: h.id, mult: h.mult, price: h.price, R: st.R });
        const au = (cfg.auras || []).find((a) => a.at === st.heroes.size); if (au) (log.auras = log.auras || []).push({ t: st.t, id: au.id, mult: au.mult });
      } else break; // em ordem
    }
  };
  const buyEggs = () => {
    if (P.pets === 'none') return;
    // compra ovo barato/caro do mundo se, depois dos heróis, sobrar e ainda faltar pet melhor que o pior equipado
    const eggs = cfg.eggs.filter((e) => e.kind === 'Wins' && e.w === st.world).sort((a, b) => b.price - a.price);
    for (let guard = 0; guard < 6; guard++) {
      const n = slots(st.R);
      const worst = st.pets.length < n ? 0 : st.pets.map((p) => p.bonus).sort((a, b) => b - a)[n - 1];
      const egg = eggs.find((e) => st.wins >= e.price && e.pool[e.pool.length - 1].bonus > worst);
      if (!egg) return;
      const nextHero = cfg.heroes.find((h) => h.w === st.world && !st.heroes.has(h.id));
      if (nextHero && st.wins - egg.price < nextHero.price * 0.5 && st.pets.length >= n) return; // não atrasa herói à toa
      st.wins -= egg.price;
      const p = eggOutcome(egg, st.eggsBought++, P.pets);
      st.pets.push({ bonus: p.bonus, rarity: p.rarity, egg: egg.id });
      log.eggs.push({ t: st.t, egg: egg.id, rarity: p.rarity, bonus: p.bonus });
    }
  };
  const train = (seconds, target) => {
    st.t += T.stationWalk;
    const r = trainRate();
    let need = seconds;
    const goal = Math.min(target == null ? Infinity : target, req(st.R));
    if (goal > st.F) need = Math.min(seconds, (goal - st.F) / r);
    else need = 0;
    st.F += r * need; st.t += need; (log.train = log.train || []).push({ t: st.t, dur: need + T.stationWalk, w: st.world }); st.trainT += need + T.stationWalk; (st.world === 1 ? (st.trainT1 = (st.trainT1 || 0) + need + T.stationWalk) : (st.trainT2 = (st.trainT2 || 0) + need + T.stationWalk));
  };
  const run = () => {
    const w = W(st.world);
    let cleared = null;
    if (st.world === 2 && log.world2 && log.world2.firstRunT == null) log.world2.firstRunT = st.t; // relógio de Metrópolis: início da 1ª etapa
    st.t += T.firstStageExtra;
    let start = w.first;
    if (P.patrulha) for (let n = w.first; n <= Math.min(st.etapaMax, w.last); n++) if (st.F >= P.patrulha * stageList[n - 1].rec) start = n; // Patrulha Rápida (proposta)
    for (let n = start; n <= w.last; n++) {
      const s = stageList[n - 1];
      if (n > start && fightEst(s) > 25) break;
      const time = stageTime(s);
      if (time > 90) break; // o robô desiste depois de 90 s
      const hits = stageHits(s);
      st.t += time;
      st.F += cb.gainPerHit * stationMult(st.world, st.R) * hits; // CombatService: um ganho por golpe que acertou
      cleared = n;
      if (n > st.etapaMax) { st.etapaMax = n; if (!log.stages[n]) log.stages[n] = { t: st.t, R: st.R, F: st.F, rec: s.rec, heroMult: st.heroMult, auraMult: auraMult(), petMult: petMult(), station: stationMult(st.world, st.R) }; }
    }
    if (cleared) {
      st.t += T.padWalk;
      const reward = stageList[cleared - 1].wins * boost;
      st.wins += reward; st.earned += reward;
      log.pads.push({ t: st.t, stage: cleared, earned: st.earned, R: st.R });
    }
    return cleared;
  };
  const tryRebirth = () => {
    if (st.F >= req(st.R)) {
      const prevT = log.rebirths.length ? log.rebirths[log.rebirths.length - 1].t : 0;
      st.F = 0; st.R += 1;
      log.rebirths.push({ t: st.t, R: st.R, cycle: st.t - prevT, nextReq: req(st.R), etapaMax: st.etapaMax });
      noteStation();
    }
  };
  const maybeChangeWorld = () => {
    const w2 = cfg.worlds[1];
    if (st.world === 1 && st.R >= w2.unlockR && st.etapaMax >= w2.unlockStage) {
      st.world = 2; log.world2 = { t: st.t, R: st.R, F: st.F, heroMult: st.heroMult, petMult: petMult() }; noteStation();
    }
  };
  let first = true;
  const limit = P.maxMinutes * 60;
  buyHeroes(); // Robin grátis logo no começo (o robô e o tutorial fazem isso)
  while (st.t < limit && st.etapaMax < 30) {
    if (!first) {
      const w = W(st.world);
      const next = stageList[Math.min(Math.max(w.first, st.etapaMax + 1), 30) - 1];
      train(P.trainCap, next.rec * 0.6);
    }
    first = false;
    run();
    buyHeroes();
    buyEggs();
    tryRebirth();
    buyHeroes();
    maybeChangeWorld();
    noteStation();
  }
  return { log, final: { trainT1: st.trainT1 || 0, trainT2: st.trainT2 || 0, trainT: st.trainT, t: st.t, R: st.R, etapaMax: st.etapaMax, wins: st.wins, earned: st.earned, heroes: st.heroes.size, pets: st.pets.length }, cfg, profile: P };
}

// Vitórias ganhas até o tempo t (para comparar com o robô)
function earnedAt(result, cfg, t) { return null; }

module.exports = { loadConfig, simulate, DEFAULT_TIMING, makeProfile };
