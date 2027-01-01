// الصعوبة: 0 سهل، 1 عادي، 2 الصعب، 3 المستحيل
window.DIF={names:['سهل','عادي','الصعب','المستحيل'],boss:[.7,1,1.4,2],hearts:{2:4,3:3},
 set(d){G.dif=d;G.easy=d===0;store.set('dif',d);store.set('easy',G.easy);const p=G.p;if(p){p.hp=Math.min(p.hp,p.max);p.pow=Math.min(p.pow,POW)}}};
G.dif=store.get('dif',G.easy?0:1);G.easy=G.dif===0;
Object.defineProperty(window,'POW',{get:()=>G.dif===3?13:7});
{const nh=newHero;newHero=function(x){const p=nh(x);let base=p.max;Object.defineProperty(p,'max',{get:()=>DIF.hearts[G.dif]??base,set:v=>base=v,enumerable:true,configurable:true});p.hp=p.max;return p}}
