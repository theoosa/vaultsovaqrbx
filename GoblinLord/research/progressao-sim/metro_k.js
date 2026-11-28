const A=require('./aura_sim');
const AUR=[1.5,2,3,4,5.5,7,9,11,13,16,19,22];
const PR=[0,3,8,20,50,120,300,450,3000,12000,40000,250000];
const recK=(k)=>(st)=>{const c=st.map(s=>Object.assign({},s));c.forEach((s,i)=>{if(i>=15)s.rec*=k});return c;};
for(const k of [1,1.2,1.4,1.6,1.8,2,2.5]) console.log('rec×'+k, A.line(A.summary('',{auras:AUR,heroPrices:PR,stages:recK(k)})));
const ms=['Station01','Station03','Station04','Station05','Station06','Station07'];
for(const f of [0.5,0.33,0.25,0.15]){const st={};const base=[10,25,55,120,280,650];ms.forEach((id,i)=>st['2:'+id]={mult:+(base[i]*f).toPrecision(2)});console.log('metro est×'+f, JSON.stringify(Object.values(st).map(x=>x.mult)), A.line(A.summary('',{auras:AUR,heroPrices:PR,stations:st})));}
