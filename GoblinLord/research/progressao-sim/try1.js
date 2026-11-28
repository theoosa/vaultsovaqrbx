const A=require('./aura_sim');
const AUR=[1.5,2,3,4,5.5,7,9,11,13,16,19,22];
const S={
 'v63 sem auras':{},
 'v63+auras A':{auras:AUR},
 'B preços cedo':{auras:AUR, heroPrices:[0,3,8,20,50,120,300,450,3000,12000,40000,250000]},
};
console.log('cenário | Gotham | Metro | R | 10min | 15min | vazio | treino G | treino ≤15→15-fim');
for(const [k,o] of Object.entries(S)) console.log(A.line(A.summary(k,o)));
module.exports=S;
