/* ---------- المكافآت: سلسلة ضربات، فوانيس، تقييم المرحلة، وهدايا العمالقة ---------- */
const RW={combo:0,left:0,card:null,lan:()=>Object.values(store.get('lan',{})).reduce((s,a)=>s+a.length,0),NEED:30,gain:null};
(()=>{
const gift=i=>store.get('won',[]).includes(i);
const heal=()=>{const p=G.p;if(p.hp<p.max){p.hp++;spark(p.x,p.y-60,18,COL[4],320);G.fx.push({k:'halo',x:p.x,y:p.y-50,t:0,l:.4,c:COL[4]})}};
const nh=newHero;newHero=function(x){const p=nh(x);if(gift(2)){let base=p.max;Object.defineProperty(p,'max',{get:()=>base+1,set:v=>base=v,enumerable:true,configurable:true});p.hp=p.max}return p};
const hu=hurt;hurt=function(from){const p=G.p;if(gift(5)&&!p.stitch&&p.hp<=1&&p.inv<=0&&G.mode==='play'){p.stitch=1;p.inv=2.2;sfx.perfect();spark(p.x,p.y-50,30,COL[5],480);return false}
 const r=hu.apply(this,arguments);if(r&&gift(1))p.inv+=.6;return r};
const power=()=>gift(6)?1.25:1;
// الطريق الثالث: فوانيس كافية تحفظ رحيم والملك معاً
ENDS[2]=[['h','لن أختفي، ولن أتركك فارغاً.'],['b','لا يوجد طريق ثالث.'],['h','من يذكره كثيرون لا يختفي.'],['n','وضع رحيم يده على صدر الملك. دقّ القلب، وبقي واقفاً بجانبه.']];
ENDT[2]=['النهاية الحقيقية: قلبان','شعر الملك بكل ما فعله، ولم يختفِ رحيم. ومعاً بدآ يصلحان ما انكسر.'];
const ch=UI.choice;UI.choice=function(){ch.apply(this,arguments);const row=scr.querySelector('.row');if(!row)return;const n=RW.lan();
 if(n>=RW.NEED){const b=document.createElement('button');b.textContent='الطريق الثالث: ابقَ معه';b.onclick=e=>{e.stopPropagation();sfx.ui();UI.last(2)};row.appendChild(b)}
 else{const d=document.createElement('p');d.style.color='#ffd45e';d.textContent=`هناك طريق ثالث. ينقصك ${RW.NEED-n} فانوساً.`;row.after(d)}};

let run={i:-1};const fresh=i=>({i,hurt:0,lan:0});
const live=()=>G.lv&&!G.lv.tut&&!G.lv.bridge;RW.live=live;
const hit=(x,y)=>{RW.combo++;RW.left=gift(3)?6.5:4;if(RW.combo%10===0){spark(x,y,14,'#ffd45e',420);sfx.perfect();if(gift(4))heal()}};
const fh=foeHurt;foeHurt=function(e,n,d){const alive=e.hp>0;fh.call(this,e,n*power(),d);if(!alive||(G.lv&&G.lv.tut))return;hit(e.x,e.y-e.h*.75);
 if(e.hp<=0){if(SIDES[e.t]){spark(e.x,e.y-e.h*.5,40,'#ffd45e',620);shake(10);if(GAIN[e.t]&&!(G.lv.gained??={})[e.t]){G.lv.gained[e.t]=1;RW.gain={k:e.t,t:-.7}}}G.fx.push({k:'halo',x:e.x,y:e.y-e.h*.5,t:0,l:.35,c:'#ffffff'})}};
const hb=hitBoss;hitBoss=function(n,x,y){const b=G.b,h=b.hp;hb.call(this,n*power(),x,y);if(b.hp<h)hit(x,y-20)};
let who=null,hp=0;const st=step;step=function(dt){st.apply(this,arguments);const p=G.p;if(!p)return;
 if(p!==who){who=p;hp=p.hp;RW.combo=0}else if(p.hp<hp){run.hurt++;RW.combo=0}hp=p.hp;const q=RW.gain;
 if(q){const o=q.t;q.t+=dt;if(o<0&&q.t>=0){AB.refresh();G.slow=1;p.inv=Math.max(p.inv,2.4);sfx.ready();const c=GAIN[q.k][2];spark(p.x,p.y-50,50,c,620);for(let i=0;i<3;i++)G.fx.push({k:'halo',x:p.x,y:p.y-50,t:-i*.16,l:.6,c})}if(q.t>4.2)RW.gain=null}
 if(G.mode!=='play')return;if(RW.left>0&&(RW.left-=dt)<=0)RW.combo=0;if(RW.card)RW.card.t+=dt;if(RW.open!=null&&(RW.open+=dt)>3.2)RW.open=null;
 const L=G.lv;if(!live()||!L.lan)return;for(const f of L.lan)if(!f.on&&Math.abs(p.x-f.x)<55&&Math.abs(p.y-50-f.y)<85){f.on=1;const a=store.get('lan',{});a[L.id]=[...new Set([...(a[L.id]||[]),f.k])];store.set('lan',a);
  run.lan++;L.lanT=2.4;spark(f.x,f.y,26,'#ffd45e',460);G.fx.push({k:'halo',x:f.x,y:f.y,t:0,l:.5,c:'#ffd45e'});sfx.perfect()}if(L.lanT>0)L.lanT-=dt};
const di=die;die=function(){RW.combo=0;return di.apply(this,arguments)};
const s0=start;start=function(i,ph){RW.combo=0;const r=s0.apply(this,arguments);AB.refresh();return r};
const l0=lvStart;lvStart=function(i,at){l0.apply(this,arguments);AB.refresh();const L=G.lv;RW.combo=0;if(run.i!==i)run=fresh(i);
 const have=store.get('lan',{})[L.id]||[];L.lan=[.06,.24,.43,.63,.82].map((u,k)=>{const x=L.w*u,g=L.gr.find(g=>g.x+g.w>x+80&&g.w>220);return g&&{k,x:Math.max(x,g.x+110),y:g.y-125,on:have.includes(k)}}).filter(Boolean);
 RW.open=at?null:0};
const uf=UI.fell;UI.fell=function(){const r=run,i=G.bi;const grade=r.hurt<=3&&r.lan>=4?'S':r.hurt<=8&&r.lan>=3?'A':r.hurt<=18?'B':'C';
 RW.card={i,grade,t:0,hurt:r.hurt,lan:(store.get('lan',{})[BOSSES[i].id]||[]).length};run={i:-1};uf.apply(this,arguments);AB.refresh()};
const wn=win;win=function(){wn.apply(this,arguments);AB.refresh()};

const dh=drawHero;drawHero=function(p){const L=G.lv;if(live()&&L.lan)for(const f of L.lan){if(f.x<L.cx-80||f.x>L.cx+W+80)continue;const y=f.y+Math.sin(G.t*2.4+f.k)*7;
  glow(f.x,y,f.on?60:80,'#ffd45e',f.on?.5:.14+.06*Math.sin(G.t*5+f.k));X.fillStyle='#1a1220';X.fillRect(f.x-4,y-44,8,20);X.fillRect(f.x-18,y-28,36,10);X.fillRect(f.x-18,y+16,36,10);X.fillRect(f.x-16,y-20,32,38);
  X.fillStyle=f.on?'#ffd45e':'#4a4458';X.fillRect(f.x-12,y-18,24,34);if(f.on){X.fillStyle='#fff';X.fillRect(f.x-4,y-8+Math.sin(G.t*9+f.k)*3,8,14)}}
 return dh.apply(this,arguments)};
// أجواء كل مرحلة حين تكون الخلفية المجسمة متوقفة
const AIR={bell:['#ffd98a',5,5,8,-26,26],light:['#bfefff',3,22,-60,520,34],oven:['#ff9a3c',6,6,14,-90,30],clock:['#cfe0ff',4,4,22,10,26],scales:['#ffe08a',6,10,6,70,24],tailor:['#f4f0ff',2,26,-22,48,22],rabbit:['#ff5a72',9,6,-48,64,24],king:['#b9b4c8',6,6,30,55,30]};
const rnd1=i=>{const k=Math.sin(i*127.1)*43758.5;return k-Math.floor(k)};
RW.air=()=>{if(window.world3d?.active())return;const a=AIR[BOSSES[G.bi].id];if(!a)return;const [c,w,h,vx,vy,n]=a,cx=G.lv?G.lv.cx:0,T=G.t;X.fillStyle=c;
 for(let i=0;i<n;i++){const d=.45+rnd1(i+3)*.9,x=((rnd1(i)*1400+T*vx*d-cx*d*.5+Math.sin(T+i)*14)%1360+1360)%1360-40,y=((rnd1(i+50)*800+T*vy*d)%780+780)%780-30;X.globalAlpha=.16+.34*rnd1(i+9);X.fillRect(x,y,w*d,h*d)}X.globalAlpha=1};
// عند التوقف: ألوانك وكيف تستعملها، وكم فانوساً أضأت
const decorate=()=>{if(scr.hidden||scr.querySelector('.gm')||!scr.querySelector('[data-a="resume"]'))return;AB.refresh();const d=document.createElement('div');d.className='gm';
 d.innerHTML=AB.list.map(k=>`<div><i style="background:${GAIN[k][2]}"></i><b>${GAIN[k][0]}</b><span>${GAIN[k][1]}</span></div>`).join('')+`<div><i style="background:#ffd45e;border-radius:3px"></i><b>الفوانيس</b><span>${RW.lan()} من 40</span></div>`;
 scr.appendChild(d)};
new MutationObserver(decorate).observe(scr,{childList:true,subtree:true,attributes:true,attributeFilter:['class','hidden']});
})();
