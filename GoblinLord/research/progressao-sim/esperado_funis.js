// Tempo ESPERADO de cada passo dos funis de progresso (config aplicada v79+: auras fortes, rampa Metrópolis 1→2).
// Uso: node esperado_funis.js > esperado_funis.txt — compara com a mediana real do value (segundos de jogo da conta).
const A=require('./aura_sim'); const F=require('./auras_fortes');
const mm=(t)=>{if(t==null)return '—';const s=Math.round(t);return `${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;};
const prof={base:{},semPets:{pets:'none'},semClicar:{clicks:0}};
const runs={}; for(const [k,p] of Object.entries(prof)) runs[k]=A.summary(k,{auras:F.AUR,heroPrices:F.PR,stages:F.ramp(1,2)},p).r.log;
const cfg=A.build({auras:F.AUR,heroPrices:F.PR,stages:F.ramp(1,2)});
console.log('## StageProgress (1ª vez que limpa a etapa) — tempo de jogo acumulado');
console.log('| Passo | base | sem pets | sem clicar | intervalo desde o passo anterior (base) |');console.log('|---|---|---|---|---|');
let prev=0;for(let n=1;n<=30;n++){const b=runs.base.stages[n];console.log(`| Stage ${String(n).padStart(2,'0')}${[5,10,15,20,25,30].includes(n)?' (chefe)':''} | ${mm(b&&b.t)} | ${mm(runs.semPets.stages[n]&&runs.semPets.stages[n].t)} | ${mm(runs.semClicar.stages[n]&&runs.semClicar.stages[n].t)} | ${b?mm(b.t-prev):'—'} |`);if(b)prev=b.t;}
console.log('\n## Heróis (HeroesGotham 1–12, HeroesMetropolis 1–12)');
console.log('| Herói | base | sem pets | sem clicar |');console.log('|---|---|---|---|');
for(const h of cfg.heroes){const f=(L)=>{const x=L.heroes.find(y=>y.id===h.id);return x?mm(x.t):'—'};console.log(`| ${h.id} | ${f(runs.base)} | ${f(runs.semPets)} | ${f(runs.semClicar)} |`);}
console.log('\n## Rebirths');
console.log('| Passo | base | sem pets | sem clicar |');console.log('|---|---|---|---|');
const maxR=Math.max(...Object.values(runs).map(L=>L.rebirths.length));
for(let i=0;i<maxR;i++){const f=(L)=>L.rebirths[i]?mm(L.rebirths[i].t):'—';console.log(`| Rebirth ${String(i+1).padStart(2,'0')} | ${f(runs.base)} | ${f(runs.semPets)} | ${f(runs.semClicar)} |`);}
console.log('\n## Auras (AuraUnlocked)');
for(const a of runs.base.auras||[]) console.log(`- ${a.id} ×${a.mult}: ${mm(a.t)}`);
