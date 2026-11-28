const A=require('./aura_sim');
const AUR=[1.5,2,3,4,5.5,7,9,11,13,16,19,22];
const PR=[0,3,8,20,50,120,300,450,3000,12000,40000,250000];
const res=[];
for(const g4 of [3,4,5,7]) for(const g5 of [5,6,8,10,13]) for(const g6 of [8,10,12,16,25]) {
 if(!(g4<g5&&g5<g6)) continue;
 for(const k of [1,2,3,4,6,8]) {
  const o={auras:AUR,heroPrices:PR,stations:{'1:Station05':{mult:g4},'1:Station06':{mult:g5},'1:Station07':{mult:g6}},
   stages:(st)=>{const c=st.map(s=>Object.assign({},s));c.forEach((s,i)=>{if(i>=15)s.rec*=k});return c;}};
  const s=A.summary('x',o);
  if(!s.gotham||!s.metro) continue;
  const sc=Math.pow(Math.log(s.gotham/2520),2)*4+Math.pow(Math.log(s.metro/3600),2)*4+Math.pow(s.trainAfter15-0.3,2)*10;
  res.push({g4,g5,g6,k,sc,s});
 }
}
res.sort((a,b)=>a.sc-b.sc);
for(const r of res.slice(0,12)) console.log(r.g4,r.g5,r.g6,'k'+r.k,r.sc.toFixed(3),A.line(r.s));
