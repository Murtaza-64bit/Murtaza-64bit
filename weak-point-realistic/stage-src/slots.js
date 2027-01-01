<script>/*slots.js*/
// ثلاث خانات حفظ، والقدرات التي يكسبها البطل. لا متجر ولا نقود: القوة تأتي من الزعماء
const COL=['#ffd45e','#63e6ff','#ff9340','#5f9bff','#7dff9a','#ff8fd0','#ff5a5a','#ffffff'];
// [الاسم، كيف تستعملها، اللون]
const GAIN={owl:['القفزة الثانية','اقفز مرة أخرى وأنت في الهواء','#b48cff'],ringer:['السيف العملاق','سبع ضربات تملؤه، ثم أسقطه','#e0955a'],w0:['الذهبي','سيفك يردّ القذائف إلى صاحبها',COL[0]],
 w1:['السماوي','حماية أطول بعد كل إصابة',COL[1]],w2:['البرتقالي','قلب إضافي',COL[2]],w3:['الأزرق','سلسلة ضرباتك تدوم أطول',COL[3]],w4:['الأخضر','كل عشر ضربات متتالية تعيد قلباً',COL[4]],w5:['الوردي','تنجو مرة من ضربة قاتلة في كل طريق',COL[5]],w6:['الأحمر','ضرباتك أقوى بالربع',COL[6]]};
const AB={j:1,giant:0,gold:0,list:[],refresh(){const won=store.get('won',[]),o=store.get('own',{}),far=store.get('stage',0)>0||won.length>0||G.bi>0||!!(G.b&&!G.lv),L=[];
 if(far||o.owl)L.push('owl');if(far||o.ringer)L.push('ringer');for(let i=0;i<7;i++)if(won.includes(i))L.push('w'+i);AB.j=L.includes('owl')?2:1;AB.giant=L.includes('ringer')?1:0;AB.gold=won.includes(0)?1:0;
 const k=L.join();if(k!==AB.k){AB.k=k;AB.list=L;AB.ver=(AB.ver||0)+1}return AB}};
(()=>{
const KEYS=['stage','road2','cp','won','seen','own','lan','dead','tips','kills'],get0=store.get,set0=store.set,pk=k=>KEYS.includes(k)?`s${get0('slot',1)}_${k}`:k;
// الفوانيس كانت مشتركة بين الخانات: تنتقل إلى الخانة الحالية
if(!get0('migr',0)){for(const k of KEYS){const v=get0(k,null);if(v!=null)set0('s1_'+k,v)}set0('migr',1)}
if(!get0('migr2',0)){const n=get0('slot',1),v=get0('lan',null);if(v&&!get0(`s${n}_lan`,null))set0(`s${n}_lan`,v);set0('migr2',1)}
store.get=(k,d)=>get0(pk(k),d);store.set=(k,v)=>set0(pk(k),v);
const used=n=>get0(`s${n}_stage`,0)>0||get0(`s${n}_road2`,[]).length>0||!!get0(`s${n}_cp`,null)||get0(`s${n}_won`,[]).length>0||Object.keys(get0(`s${n}_own`,{})).length>0||Object.keys(get0(`s${n}_tips`,{})).length>0;
const wipeSlot=n=>[...KEYS,'gold','up','wep'].forEach(k=>{try{localStorage.removeItem(`np_s${n}_${k}`)}catch{}});
const NM=['الأولى','الثانية','الثالثة'];
const dots=n=>{const w=get0(`s${n}_won`,[]),o=get0(`s${n}_own`,{}),L=[];if(o.owl||w.length)L.push(GAIN.owl[2]);if(o.ringer||w.length)L.push(GAIN.ringer[2]);for(let i=0;i<8;i++)L.push(w.includes(i)?COL[i]:'');return`<div class="dots">${L.map(c=>`<i style="${c?`background:${c}`:''}"></i>`).join('')}</div>`};
function slots(){G.mode='map';const cur=get0('slot',1);UI.show(`<h2>اختر رحلتك</h2><div class="slots">${[1,2,3].map(n=>{const u=used(n);return`<div class="slot ${u?'':'new'}"><b>${NM[n-1]}</b>${u?`<span>المرحلة ${get0(`s${n}_stage`,0)+1} من 8</span>${dots(n)}`:'<span>فارغة</span>'}<button data-a="x:go:${n}" class="${n===cur?'main':''}">${u?'أكمل':'ابدأ'}</button>${u?`<button data-a="x:ask:${n}" class="sm">من جديد</button>`:''}</div>`}).join('')}</div><div class="row">${btn('title','رجوع','sm')}</div>`,'mid')}
UI.slots=slots;
scr.addEventListener('click',e=>{const a=e.target.closest('button')?.dataset.a;if(!a||!a.startsWith('x:'))return;const [,c,v]=a.split(':');
 if(c==='slots')slots();else if(c==='go'){set0('slot',+v);UI.play()}
 else if(c==='ask')UI.show(`<h2>تمسح الرحلة ${NM[v-1]}؟</h2><p>يضيع تقدمها ولا يرجع.</p><div class="row"><button data-a="x:slots" class="main">لا، ارجع</button><button data-a="x:wipe:${v}">امسح وابدأ</button></div>`,'mid');
 else if(c==='wipe'){wipeSlot(+v);set0('slot',+v);UI.play()}});
// القلوب من الزعماء الجانبيين بعد المرحلة الأولى: قلب لكل اثنين. والضرر يكبر قليلاً مع كل لون
const SIDE=k=>!['owl','ringer','lift'].includes(k)&&!k.startsWith('g');
const nh=newHero;newHero=function(x){const p=nh(x);AB.refresh();p.max+=Math.floor(Object.keys(store.get('own',{})).filter(SIDE).length/2);p.hp=p.max;return p};
const pw=()=>1+.07*store.get('won',[]).length,lh=foeHurt,hb=hitBoss;foeHurt=function(e,n,d){return lh(e,n*pw(),d)};hitBoss=function(n,x,y){return hb(n*pw(),x,y)};
})();
</script>
