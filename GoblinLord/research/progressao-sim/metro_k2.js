const A=require('./aura_sim');
const AUR=[1.5,2,3,4,5.5,7,9,11,13,16,19,22];
const PR=[0,3,8,20,50,120,300,450,3000,12000,40000,250000];
const recK=(k)=>(st)=>{const c=st.map(s=>Object.assign({},s));c.forEach((s,i)=>{if(i>=15)s.rec*=k});return c;};
const profs={base:{},semPets:{pets:'none'},sorte:{pets:'lucky'},semClique:{clicks:0},grupo:{group:true},boost:{boost:true}};
for(const k of [1.5,1.6,1.8,2,2.2]){
 const row=[];for(const [n,p] of Object.entries(profs)){const s=A.summary('',{auras:AUR,heroPrices:PR,stages:recK(k)},p);row.push(n+' '+A.line(s).split(' | ').slice(1,3).join('/'));}
 console.log('k'+k+': '+row.join(' ; '));
}
