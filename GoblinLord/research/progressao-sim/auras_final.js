// Candidato final de auras + rebalance (28/11). Uso: node auras_final.js > auras_final.txt
const A=require('./aura_sim');
const AUR=[1.5,2,3,4,5.5,7,9,11,13,16,19,22];
const PR=[0,3,8,20,50,120,300,450,3000,12000,40000,250000];
const ramp=(st)=>{const c=st.map(s=>Object.assign({},s));c.forEach((s,i)=>{if(i>=15)s.rec*=1+(i-15)/14});return c;};
const FINAL={auras:AUR,heroPrices:PR,stages:ramp};
module.exports={FINAL,AUR,PR};
if(require.main===module){
 console.log('cenário | Gotham | Metrópolis | R | 10 min (h/a/o/r) | 15 min (h/a/o/r/e) | maior vazio 15 min | treino Gotham | treino ≤15→15-fim');
 console.log(A.line(A.summary('v63 (antes, sem auras)',{})));
 console.log(A.line(A.summary('v63 + auras, sem ajuste',{auras:AUR})));
 for(const [n,p] of Object.entries({'FINAL base':{},'FINAL sem pets':{pets:'none'},'FINAL sorte alta':{pets:'lucky'},'FINAL sem clicar':{clicks:0},'FINAL 4 cliques/s':{clicks:4},'FINAL grupo 2×':{group:true},'FINAL boost 2×':{boost:true}}))
  console.log(A.line(A.summary(n,FINAL,p)));
 console.log('\n--- Linha do tempo FINAL (base) até o fim de Gotham ---');
 console.log(A.timeline(A.summary('',FINAL),43*60));
}
