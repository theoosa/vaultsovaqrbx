// Auras "mais fortes" (Théo 28/11): Gotham ×2·3·5·8·12·18, Metrópolis ×25·35·50·70·85·100. Recalibra a rampa de Metrópolis.
const A=require('./aura_sim');
const AUR=[2,3,5,8,12,18,25,35,50,70,85,100];
const PR=[0,3,8,20,50,120,300,450,3000,12000,40000,250000];
const ramp=(a,b)=>(st)=>{const c=st.map(s=>Object.assign({},s));c.forEach((s,i)=>{if(i>=15)s.rec*=a+(b-a)*(i-15)/14});return c;};
module.exports={AUR,PR,ramp};
if(require.main===module){
 const arg=process.argv[2];
 if(arg==='busca'){
  for(const [a,b] of [[1,2],[1,3],[1,4],[1,5],[1,6],[1.5,5],[2,5],[2,6],[1,8],[2,8],[3,8]]){const r=[];for(const p of [{},{pets:'none'},{pets:'lucky'},{clicks:0}]){r.push(A.line(A.summary('',{auras:AUR,heroPrices:PR,stages:ramp(a,b)},p)).split(' | ')[2])}console.log(a+'→'+b, A.line(A.summary('',{auras:AUR,heroPrices:PR,stages:ramp(a,b)})).split(' | ')[1], r.join(' / '))}
 } else {
  const [a,b]=(arg||'1,2').split(',').map(Number);
  const F={auras:AUR,heroPrices:PR,stages:ramp(a,b)};
  console.log('cenário | Gotham | Metrópolis | R | 10 min (h/a/o/r) | 15 min (h/a/o/r/e) | maior vazio 15 min | treino Gotham | treino ≤15→15-fim');
  console.log(A.line(A.summary('auras v1 (×1,5→×22, rampa 1→2)',{auras:[1.5,2,3,4,5.5,7,9,11,13,16,19,22],heroPrices:PR,stages:ramp(1,2)})));
  console.log(A.line(A.summary('fortes, sem nova rampa (1→2)',{auras:AUR,heroPrices:PR,stages:ramp(1,2)})));
  for(const [n,p] of Object.entries({'FORTES base':{},'FORTES sem pets':{pets:'none'},'FORTES sorte alta':{pets:'lucky'},'FORTES sem clicar':{clicks:0},'FORTES 4 cliques/s':{clicks:4},'FORTES grupo 2×':{group:true},'FORTES boost 2×':{boost:true}}))
   console.log(A.line(A.summary(n+' rampa '+a+'→'+b,F,p)));
 }
}
