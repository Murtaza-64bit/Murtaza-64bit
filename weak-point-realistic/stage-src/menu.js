// خروج للقائمة الرئيسية، وإعادة لعب أي مرحلة وصلتَ إليها دون أن يضيع تقدمك
{const add=(html)=>{const r=[...scr.querySelectorAll('.row')].at(-1);if(r&&!scr.querySelector('[data-a^="m:"]'))r.insertAdjacentHTML('beforeend',html)};
const wrap=(n,html)=>{const f=UI[n];UI[n]=function(){const r=f.apply(this,arguments);add(html());return r}};
const reached=()=>Math.min(7,Math.max(store.get('stage',0),...store.get('won',[]).map(i=>i+1)));
wrap('title',()=>btn('m:stages','المراحل','sm'));
wrap('pause',()=>btn('m:home','القائمة الرئيسية','sm'));
wrap('dead',()=>btn('m:home','القائمة الرئيسية','sm'));
// أثناء الإعادة لا يُكتب شيء فوق مكان الحفظ
const set0=store.set;store.set=(k,v)=>{if(G.replay&&['cp','stage','road2'].includes(k))return;set0(k,v)};
const list=()=>{G.mode='map';UI.show(`<h2>اختر مرحلة</h2><div class="row" style="flex-wrap:wrap;max-width:720px">${BOSSES.slice(0,reached()+1).map((b,i)=>btn('m:go:'+i,`${i+1}. ${b.name}`,'sm')).join('')}</div><div class="row">${btn('title','رجوع','sm')}</div>`,'mid')};
const home=()=>{G.replay=0;clearKeys();UI.title()};
const won=UI.won;UI.won=function(){if(!G.replay)return won.apply(this,arguments);G.after=0;G.replay=0;list()};
const play=UI.play;UI.play=function(){G.replay=0;return play.apply(this,arguments)};
scr.addEventListener('click',e=>{const a=e.target.closest('button')?.dataset.a;if(!a?.startsWith('m:'))return;const [,c,v]=a.split(':');
 if(c==='stages')list();else if(c==='home')home();else{G.replay=1;UI.hide();lvStart(+v)}});
// عدد ضربات السيف العملاق يتبع الصعوبة
const pz=UI.pause;UI.pause=function(){GAIN.ringer[1]=(POW>10?POW+' ضربة':POW+' ضربات')+' تملؤه، ثم أسقطه';return pz.apply(this,arguments)};
if(G.mode==='title')UI.title()}
