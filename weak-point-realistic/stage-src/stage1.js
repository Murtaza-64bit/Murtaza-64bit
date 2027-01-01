<script>/*stage1.js*/
// المرحلة الأولى برسومها الجديدة: كل شخصية مرسومة من الصفر على شبكة 640×360 (بكسل الرسمة = وحدتان من وحدات اللعبة)
const S1=/*SHEETS*/;
(()=>{
const SH={};for(const k in S1)if(S1[k].w){const i=new Image();i.src=S1[k].src;SH[k]=i}
const P2=2,OLD=/*OLD*/0,NEWF=OLD?{bcrab:1,bbat:1}:{bcrab:1,bbat:1,owl:1,ringer:1};
// نضع الرسمة بكسلاً على بكسل: لا تمديد ولا أنصاف مربعات. المدوّرة أو المكبّرة وحدها تمر بالتحويل
function blit(im,m,f,{k=1,rot=0,wh=0}={}){if(!im||!im.width)return;const u=f%m.c*m.w,v=Math.floor(f/m.c)*m.h,M=X.getTransform(),z=Math.hypot(M.a,M.b)*P2*k;X.save();X.imageSmoothingEnabled=false;
 if(!rot&&Math.abs(M.b)<.02&&Math.abs(z-1)<.13&&Math.abs(Math.abs(M.d)*P2*k-1)<.13)X.setTransform(Math.sign(M.a),0,0,Math.sign(M.d),Math.round(M.e),Math.round(M.f));else{X.scale(P2*k,P2*k);if(rot)X.rotate(rot)}
 X.drawImage(im,u,v,m.w,m.h,-m.ax,-m.ay,m.w,m.h);if(wh>0)lit(im,u,v,m.w,m.h,-m.ax,-m.ay,m.w,m.h,wh);X.restore()}
const draw=(n,f,o)=>blit(SH[n],S1[n],f,o);

/* ---------- قطع المكان ---------- */
const PA=/*PROPS*/,PI=new Image();PI.src=/*PROPSRC*/;
window.PR=(n,x,y,o={})=>{const q=PA[n];if(!q||!PI.width)return;X.save();X.translate(x,y);if(o.flip)X.scale(-1,1);X.globalAlpha*=o.a??1;X.imageSmoothingEnabled=false;const M=X.getTransform();
 if(!o.rot&&Math.abs(M.a)>.4&&Math.abs(Math.abs(M.a)*P2-1)<.13)X.setTransform(Math.sign(M.a),0,0,1,Math.round(M.e),Math.round(M.f));else{X.scale(P2,P2);X.rotate(o.rot||0)}X.drawImage(PI,q[0],q[1],q[2],q[3],-q[4],-q[5],q[2],q[3]);X.restore()};
window.chain=(x,y0,y1,sw=0)=>{const n=Math.round((y1-y0)/13);for(let i=0;i<n;i++){const u=i/n;X.save();X.translate(x+sw*u*u,y0+i*13);blit(SH.rparts,S1.rparts,3+i%2,{rot:i%2?1.57:0});X.restore()}};

/* ---------- البطل: أسود دائماً، والوشاح والسيف والعينان تحمل ألوان قدراته ---------- */
const rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),SHADE=q=>q>200?1:q>150?.74:q>95?.48:.27;
let HS=null,hv=-1;
function heroSheet(){const im=SH.hero;if(!im.width)return null;AB.ver??(AB.refresh(),0);if(HS&&hv===AB.ver)return HS;hv=AB.ver;const m=S1.hero,c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height),a=d.data;
 const L=AB.list.map(k=>rgb(GAIN[k][2])),n=L.length,plain=[92,92,118],last=n?L[n-1]:[214,226,255],ey=n?last.map(v=>v+(255-v)*.45):[255,255,255];
 for(let i=0;i<a.length;i+=4){if(!a[i+3])continue;const r=a[i],g=a[i+1],b=a[i+2],px=i/4%c.width,py=Math.floor(i/4/c.width);
  if(g<12&&r===b&&r>40){const f=Math.floor(py/m.h)*m.c+Math.floor(px/m.w),[nx,ny]=m.neck[f],D=Math.hypot(px%m.w-m.ax-nx,py%m.h-m.ay-ny),q=n?L[Math.min(n-1,Math.max(0,Math.floor((D-5)/27*n)))]:plain,s=SHADE(r);a[i]=q[0]*s;a[i+1]=q[1]*s;a[i+2]=q[2]*s}
  else if(r<12&&g>240&&b>240){a[i]=last[0];a[i+1]=last[1];a[i+2]=last[2]}
  else if(r>240&&g>240&&b>240){a[i]=ey[0];a[i+1]=ey[1];a[i+2]=ey[2]}}
 x.putImageData(d,0,0);const o=document.createElement('canvas');o.width=c.width;o.height=c.height;o.getContext('2d').drawImage(c,0,0);for(const k in MASK)delete MASK[k];return HS=o}
const MASK={};function mask(c){if(MASK[c])return MASK[c];const s=heroSheet();if(!s)return null;const o=document.createElement('canvas');o.width=s.width;o.height=s.height;const g=o.getContext('2d');g.drawImage(s,0,0);g.globalCompositeOperation='source-in';g.fillStyle=c;g.fillRect(0,0,o.width,o.height);return MASK[c]=o}
if(!OLD)heroCell=function(f,a,c){const s=a?mask(c||'#c9d2ff'):heroSheet();if(!s)return;const o=X.globalAlpha;if(a)X.globalAlpha=Math.min(1,a);blit(s,S1.hero,f);X.globalAlpha=o};
window.heroOn=(g,f,x,y,k)=>{const s=heroSheet(),m=S1.hero;if(!s)return;g.save();g.imageSmoothingEnabled=false;g.drawImage(s,f%m.c*m.w,Math.floor(f/m.c)*m.h,m.w,m.h,x-m.ax*k,y-m.ay*k,m.w*k,m.h*k);g.restore()};
// الجثة: إطار الموت مستلقياً
window.heroBody=()=>{const s=heroSheet(),m=S1.hero,f=24;if(!s)return null;const c=document.createElement('canvas');c.width=m.h;c.height=m.w;const x=c.getContext('2d',{willReadFrequently:true});x.translate(0,m.w);x.rotate(-Math.PI/2);x.drawImage(s,f%m.c*m.w,Math.floor(f/m.c)*m.h,m.w,m.h,0,0,m.w,m.h);const q=x.getImageData(0,0,m.h,m.w).data;let x0=m.h,y0=m.w,x1=0,y1=0;for(let i=3;i<q.length;i+=4)if(q[i]){const u=(i>>2)%m.h,v=Math.floor((i>>2)/m.h);x0=Math.min(x0,u);x1=Math.max(x1,u);y0=Math.min(y0,v);y1=Math.max(y1,v)}
 const o=document.createElement('canvas');o.width=x1-x0+1;o.height=y1-y0+1;o.getContext('2d').drawImage(c,-x0,-y0);return o};
let GS1=null;function giantSword(){const im=SH.giant;if(GS1||!im.width)return GS1;const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height),a=d.data;for(let i=0;i<a.length;i+=4)if(a[i+3]&&a[i]<12&&a[i+1]>240){a[i]=255;a[i+1]=205;a[i+2]=90}x.putImageData(d,0,0);return GS1=c}
drawBig=function(){const s=G.big,im=giantSword();if(!s||!im)return;const q=clamp(s.t/.2,0,1),m=S1.giant,y=lerp(-300,F-G.b.y*.3+34,q*q),a=s.hit?clamp((.75-s.t)/.3,0,1):1;glow(s.x,y-300,330,'#ffc933',.45*a);X.save();if(!s.hit)for(let i=3;i>0;i--){X.globalAlpha=.16*(4-i);X.save();X.translate(s.x,y-i*80);blit(im,m,0);X.restore()}X.globalAlpha=a;X.translate(s.x+(s.hit?Math.sin(s.t*90)*5*clamp(1-(s.t-.2)*4,0,1):0),y);blit(im,m,0);X.restore()};

/* ---------- السكان: سرطان الجرس ووطواط الجرس ---------- */
Object.assign(FOE,{bcrab:{h:100,hp:3,sp:70,ag:150,r:190,w:.5,d:.24,z:.75},bbat:{h:92,hp:2,sp:75,ag:170,r:330,w:.48,d:.95,z:.8,fly:1}});FOES.bcrab=FOES.bbat={own:1,h:50,f:[]};
SIDES.owl.hp=[40,28];SIDES.ringer.hp=[46,32];
const ringFrame=e=>{if(e.st!==e.prev){e.prev=e.st;e.since=G.t}const q=G.t-e.since;return e.st==='sleep'?0:e.st==='wind'?(q<.28?5:6):e.st==='leap'?(q<.55?6:7):e.st==='rest'?(q<.35?7:8):1+Math.floor(e.step/34)%4};
const df=drawFoe;drawFoe=function(e){if(!NEWF[e.t]||e.t==='owl'&&!SH.owl.width)return df(e);const t=e.t,big=e.big,side=!!SIDES[t],s=t==='bcrab'?(big?'crabk':'crab'):t==='bbat'?'bat':t,m=S1[s],st=e.st,y=e.y-e.oy+2;
 const f=t==='ringer'?ringFrame(e):t==='owl'?(st==='sleep'?9:st==='wind'?(e.tm>.3?6:7):st==='dive'||st==='rest'?8:Math.floor(e.n*9)%6):t==='bbat'?(st==='wind'?4:st==='atk'?5:Math.floor(e.n*13)%4):st==='wind'?4:st==='atk'?5:st==='rest'||st==='die'?6:Math.floor(e.step/15)%4;
 if(e.hp>0)shadowAt(e.x,e.y,e.oy,m.w*(side?.55:.6));X.save();X.globalAlpha=e.hp>0?1:clamp(e.die/.3,0,1);X.translate(e.x+(st==='wind'?Math.sin(e.n*58)*3:0),y);
 if(e.rot&&e.die){X.translate(0,-m.h);X.rotate(e.rot);X.translate(0,m.h)}X.scale(e.f<0?1:-1,1);blit(SH[s],m,f,{wh:e.fl>0?.7:0});X.restore();
 const top=e.y-e.oy-m.ay*2;if(st==='sleep')text('z z',e.x+90,top+20+Math.sin(G.t*2)*6,26,'#c4e2ff');
 else if(big&&e.hp>0){const c=side?SIDES[t].c:'#ffb14a',bw=260,x0=e.x-bw/2,Y=Math.max(top-14,G.lv.cy+128);X.fillStyle='rgba(8,6,16,.85)';X.fillRect(x0-4,Y-4,bw+8,18);X.fillStyle=c;X.fillRect(x0,Y,bw*clamp(e.hp/e.max,0,1),10);text(side?SIDES[t].n:'ملك السرطانات',e.x,Y-12,22)}};
// جرس السرطان المقتول يتدحرج ويصدم من أمامه، وجرس الوطواط يسقط على من تحته
const fh=foeHurt;foeHurt=function(e,n,d){const a=e.hp>0;fh.apply(this,arguments);if(a&&e.hp<=0&&G.lv&&(e.t==='bcrab'||e.t==='bbat')&&!e.big)(G.lv.roll??=[]).push({x:e.x,y:e.y-e.oy-30,vx:e.t==='bbat'?d*60:d*560,vy:e.t==='bbat'?0:-180,t:0,r:0,hit:new Set([e])})};
function rollStep(L,dt){if(!L.roll)return;for(const q of L.roll){q.t+=dt;const oy=q.y;q.vy+=2000*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.r+=q.vx*dt/26;let g=null;for(const k of L.gr)if(q.x>k.x&&q.x<k.x+k.w&&oy+24<=k.y+14&&q.y+24>=k.y)g=k.y;for(const k of G.plats)if(Math.abs(q.x-k.x)<k.w/2&&oy+24<=k.y+10&&q.y+24>=k.y)g=k.y;
  if(g!=null){q.y=g-24;if(q.vy>260){sfx.coin(q.x);spark(q.x,g,5,'#ffd45e',200)}q.vy=q.vy>260?-q.vy*.38:0;q.vx*=1-dt*.5}
  for(const e of L.foe)if(e.hp>0&&!q.hit.has(e)&&over(q.x-30,q.y-30,60,60,...foeBox(e))){q.hit.add(e);foeHurt(e,2,Math.sign(q.vx)||1)}}L.roll=L.roll.filter(q=>q.t<1.9&&q.y<L.low+300)}

/* ---------- القطع المعدنية: كرة شوكية وسلسلة وجرس صغير ---------- */
const pr=prop;prop=function(i,x,y,z,rot=0,a=1){if(OLD)return pr.apply(this,arguments);const f={0:5,1:5,2:3,3:4,6:6}[i],b={0:110,1:110,2:30,3:30,6:46}[i];if(f==null||!SH.rparts.width)return pr.apply(this,arguments);if(i===1)glow(x,y,z*.9,'#ff8a2c',.6);X.save();X.translate(x,y);X.globalAlpha*=a;const k=z/b;blit(SH.rparts,S1.rparts,f,{rot:f===4||f===3?rot:f===5?Math.round(rot*4)/4:rot,k:Math.abs(k-1)<.13?1:k});X.restore()};

/* ---------- الرنّان: جسم وقبضتان وساقان، يقودها صندوق جسمه نفسه فلا تختلف الضربة عما تراه ---------- */
// القبضة الأمامية ثم الخلفية (من وسط الجسم، والوجه لليسار)، ثم الوجه، ثم الميل
const HANG=[-150,34,146,26],BP={idle:[...HANG,0,1],walk:[...HANG,0,1],turn:[...HANG,0,1],wind:[40,-196,150,10,1,2],hit:[-210,30,160,-40,1,0],back:[-60,-150,150,40,1,1],ready:[-120,-30,120,-30,1,1],crouch:[-150,92,146,92,1,1],leap:[-120,-190,120,-190,1,1],top:[-130,-205,130,-205,1,1],dive:[-120,-210,120,-210,1,1],slam:[-176,74,172,74,1,1],up:[...HANG,0,1],inhale:[-180,-70,176,-70,1,1],tollA:[-196,-20,120,40,1,0],tollB:[-120,40,196,-20,1,2],biteW:[-40,-170,170,-60,1,2],bite:[-176,90,190,-60,1,0],snap:[-160,80,170,-20,1,0],rise:[...HANG,1,1],hurt:[-176,-10,170,-10,2,2],ache:[-176,-10,170,-10,2,2],stun:[-140,86,136,86,2,1],fall:[-170,70,166,70,2,0],spin:[-230,-10,230,-10,1,1],roar:[-190,-130,186,-130,1,1]};
const rig={};
function bellRig(b,wh,ghost){const ph=b.ph,P=POSE[b.img],s=b.h/P.px,hb=HB[b.img][frameOf(b)],n='ring'+(ph+1),m=S1[n],K=[1,1.05,1.26][ph];
 let k=b.stun>0?'stun':b.dead||G.mode==='morph'&&!G.m.sw?(G.m?.last||b.dead?'fall':'ache'):b.an?b.an.k:b.hurtT>0?'hurt':b.wv>30&&!P.fly?'walk':'idle';if(b.pin)k=b.pin;const T=BP[k]||BP.idle;
 const q=rig.b===b?rig:Object.assign(rig,{b,t:G.t,x:hb[0]*s,y:hb[1]*s,f:T.slice(0,4)});
 if(!ghost&&G.t!==q.t){const dt=clamp(G.t-q.t,0,.05);q.t=G.t;const e=1-Math.exp(-dt*26),h=1-Math.exp(-dt*(k==='hit'||k==='slam'||k==='bite'?34:15));q.x+=(hb[0]*s-q.x)*e;q.y+=((b.pin==='sleep'?-96:hb[1]*s)-q.y)*e;const sw=Math.sin(b.t*(k==='walk'?8.7:2.4))*(k==='walk'?16:5);for(let i=0;i<4;i++)q.f[i]+=(T[i]*K+(i%2?sw*(i>1?-1:1):0)-q.f[i])*h}
 const fall=k==='fall'?clamp(b.dead?1:((G.m?.t||0)-.5)/2,0,1):0,cx=q.x,cy=Math.round((q.y+fall*26)/2)*2,leg=ph<2&&b.pin!=='sleep';
 const part=(f,x,y,o)=>{X.save();X.translate(x,y);blit(SH.rparts,S1.rparts,f,o);X.restore()};
 if(leg){const w=k==='walk'?(b.wt||0)/LOOP.walk*TAU:null,up=b.y>6;for(const i of[0,1]){const a=w==null?0:Math.cos(w+i*Math.PI)*20,l=w==null?0:Math.max(0,Math.sin(w+i*Math.PI))*18;part(2,cx+(i?48:-44)+a,up?Math.max(cy+108,-38):-36-l)}}
 const held=!ghost&&G.haz.some(h=>h.chain)?G.haz.filter(h=>h.chain).length:0,yx=136*K,yy=-88*K;
 const arm=i=>{if(held>(i?1:0))return;const fx=cx+q.f[i*2],fy=cy+q.f[i*2+1],ax=cx+(i?yx:-yx),ay=cy+yy,L=Math.hypot(fx-ax,fy-ay),N=Math.max(1,Math.round(L/13)),a=Math.atan2(fy-ay,fx-ax);for(let j=1;j<N;j++){const u=j/N;part(3+j%2,lerp(ax,fx,u),lerp(ay,fy,u)+Math.sin(u*Math.PI)*8,{rot:j%2?a:0})}part(i,fx,Math.min(fy,-44-(b.y>0?0:0)))};
 arm(1);X.save();X.translate(cx,cy);if(fall)X.rotate(-.28*fall);if(ph>0&&!ghost)glow(0,-40,150*K,'#ff7a1c',.22+.08*Math.sin(G.t*6));blit(SH[n],m,T[4]*3+(fall?1:T[5]),{wh});X.restore();arm(0)}
const dfr=drawFrame;drawFrame=function(b,wh){if(OLD||b.d.id!=='bell'||!SH.ring1.width)return dfr(b,wh);bellRig(b,wh>0?wh*1.6:0,X.globalAlpha<.5&&G.mode==='play')};
// الكرة المربوطة هي قبضته نفسها، والسلسلة تخرج من طرف عارضته
if(!OLD)drawChain=function(h,b){const d=Math.sign(h.x-b.x)||1,K=[1,1.05,1.26][b.ph],ax=b.x+d*120*K,ay=F-b.y-b.h*.72,L=Math.hypot(h.x-ax,h.y-ay),n=Math.max(2,Math.round(L/15)),a=Math.atan2(h.y-ay,h.x-ax);for(let i=0;i<=n;i++){const k=i/n;X.save();X.translate(lerp(ax,h.x,k),lerp(ay,h.y,k)+Math.sin(k*Math.PI)*14);blit(SH.rparts,S1.rparts,3+i%2,{rot:i%2?a:0});X.restore()}};
window.bellFist=(h,on)=>{X.save();X.translate(h.x,h.y);X.scale(h.x<G.b.x?1:-1,1);X.globalAlpha=on?1:.8;if(on)glow(0,0,110,'#ff9a2c',.35);blit(SH.rparts,S1.rparts,0);X.restore()};
// الزعيم النائم في آخر الطريق: الجسم نفسه مستقر على الأرض وعيناه مغلقتان
window.sleeper=(x,y,w)=>{const b=sleeper.b??={d:BOSSES.find(q=>q.id==='bell'),img:'bell1',ph:0,h:330,y:0,t:0,f:-1,stun:0,hurtT:0,wv:0};b.t=G.t;b.pin=w>1.1?'roar':'sleep';BP.sleep??=[-128,54,124,54,2,1];X.save();X.translate(x+(w>0&&w<1.1?rnd(-5,5):0),y+4);bellRig(b,0,0);X.restore()};
window.oldBell=(x,y,f,a=.55)=>{X.save();X.globalAlpha*=a;X.translate(x,y);draw('oldbell',f);X.restore()};

/* ---------- ردّ القذائف بعد اللون الذهبي ---------- */
window.parry=s=>{if(!AB.gold||s.mine||s.kind==='wave')return false;const p=G.p,y0=s.y;let tx=s.x+p.f*700,ty=y0,m=900;if(G.lv){for(const e of G.lv.foe){const d=Math.hypot(e.x-s.x,e.y-e.oy-e.h*.5-s.y);if(e.hp>0&&d<m){m=d;tx=e.x;ty=e.y-e.oy-e.h*.5}}}else if(G.b){tx=G.b.x;ty=F-G.b.y-G.b.h*.5}
 const a=Math.atan2(ty-s.y,tx-s.x);Object.assign(s,{mine:1,vx:Math.cos(a)*980,vy:Math.sin(a)*980,g:0,home:0,hold:0,wait:0,l:1.3,pass:1,c:COL[0]});spark(s.x,s.y,12,COL[0],380);G.fx.push({k:'halo',x:s.x,y:s.y,t:0,l:.22,c:COL[0]});sfx.ice(s.x);return true};
function mineStep(){for(const s of G.shots){if(!s.mine||s.l<=0)continue;if(G.lv){for(const e of G.lv.foe)if(e.hp>0&&over(s.x-s.r,s.y-s.r,s.r*2,s.r*2,...foeBox(e))){foeHurt(e,2,Math.sign(s.vx));s.l=0;break}}else if(overBoss(s.x-s.r,s.y-s.r,s.r*2,s.r*2)){hitBoss(1.5,s.x,s.y);s.l=0}}}
const wo=world;world=function(dt){wo(dt);if(AB.gold)mineStep()};

/* ---------- جدار الجرس: لا يكسره إلا السيف العملاق ---------- */
function wallStep(L){const p=G.p;if(!L.walls)return;for(const w of L.walls){if(w.t)continue;if(Math.abs(p.y-w.y)<600){if(p.x<w.x&&p.x>w.x-122){p.x=w.x-122;if(p.vx>0)p.vx=0;if(p.dash>0)p.dash=.001}if(p.x>w.x&&p.x<w.x+122)p.x=w.x+122}
  if(Math.abs(p.x-w.x)<420&&!G.big&&AB.giant)p.pow=POW}}
const lp=lvPower;lvPower=function(){const b=G.big;lp();if(G.big&&G.big!==b){const p=G.p,w=(G.lv.walls||[]).find(w=>!w.t&&Math.abs(w.x-p.x)<480);if(w){G.big.x=w.x;G.big.y=w.y}}};
const lb=lvBig;lvBig=function(r){const h=G.big&&G.big.hit;lb(r);const s=G.big;if(s&&s.hit&&!h)for(const w of G.lv.walls||[])if(!w.t&&Math.abs(w.x-s.x)<240){w.t=G.t||.01;shake(26);sfx.boom();sfx.burst();spark(w.x,w.y-150,70,'#dfae70',900,{l:1.6,s:1.7});spark(w.x,w.y-120,40,'#6e4a58',700,{l:1.5,s:2})}};

/* ---------- دروس بالصور: زر فوق رأس البطل يختفي حالما يستعمله ---------- */
const TIP={move:[['l','r'],p=>Math.abs(p.vx)>200,.5],jump:[['j'],p=>p.air&&p.vy<-200],hit:[['a'],p=>p.atk>0],dash:[['k'],p=>p.dash>0],jump2:[['j','j'],p=>p.jumps>=2],up:[['u','+','a'],p=>p.atk>0&&p.aim<0],bell:[['a'],()=>G.lv.rung],giant:[['q'],()=>G.big]};
const CAP={l:'→',r:'←',j:'مسافة',a:'J',k:'K',u:'↑',q:'L'},ICO={};for(const k of'jakq'){ICO[k]=new Image();ICO[k].src=__I('i_'+k)}
let done=null,slot=null;
function tipStep(L,dt){const p=G.p;if(slot!==L){slot=L;done=store.get('tips',{})}if(L.tipOut>0)L.tipOut-=dt;const T=(L.tips||[]).find(t=>!done[t.k]&&p.x>=t.x&&p.x<=t.x+t.w);if(T!==L.tip){L.tip=T;L.tipT=0;L.held=0}if(!T)return;L.tipT+=dt;if(TIP[T.k][1](p)&&(L.held+=dt)>=(TIP[T.k][2]||0)){done[T.k]=1;store.set('tips',done);L.tipOut=.35;L.tipK=T.k;L.tip=null;sfx.coin(p.x);spark(p.x,p.y-190,14,'#ffffff',260)}}
function tipDraw(L){const k=L.tip?L.tip.k:L.tipOut>0?L.tipK:null;if(!k||!window.HUDX||RW.gain)return;const p=G.p,g=HUDX,out=!L.tip,T=touchOn(),ks=TIP[k][0].filter(c=>!(T&&c==='+')),x0=clamp(p.x-L.cx,170,W-170),y=clamp(p.y-L.cy-212,150,560)+Math.sin(G.t*4)*3,S=tc1();
 g.save();g.setTransform(S,0,0,S,0,0);g.globalAlpha=out?L.tipOut/.35:clamp(L.tipT*5,0,1);const w=c=>c==='+'?26:T?74:CAP[c].length>2?112:60,tw=ks.reduce((s,c)=>s+w(c)+10,-10);let x=x0-tw/2;const on=Math.floor(G.t*2.4)%2;g.textAlign='center';g.textBaseline='middle';g.direction='ltr';
 g.fillStyle='rgba(10,8,20,.72)';g.beginPath();g.roundRect(x-18,y-50,tw+36,100,18);g.fill();
 ks.forEach((c,i)=>{const cw=w(c),dn=on&&(ks.length<2||c!=='+');if(c==='+'){g.fillStyle='#b9b2d6';g.font='600 26px Changa';g.fillText('+',x+cw/2,y)}
  else if(T&&ICO[c]?.width){const z=dn?66:74;g.drawImage(ICO[c],x+37-z/2,y-z/2,z,z)}
  else{const d=dn?5:0;g.fillStyle='#59507f';g.beginPath();g.roundRect(x,y-24,cw,56,11);g.fill();g.fillStyle=out?'#9dffb8':'#f4f1ff';g.beginPath();g.roundRect(x,y-30+d,cw,54,11);g.fill();g.fillStyle='#1b1430';
   if('lru'.includes(c)&&c!=='+'){g.save();g.translate(x+cw/2,y-3+d);g.rotate(c==='l'?Math.PI:c==='u'?-Math.PI/2:0);g.beginPath();g.moveTo(14,0);g.lineTo(-2,-14);g.lineTo(-2,-5);g.lineTo(-14,-5);g.lineTo(-14,5);g.lineTo(-2,5);g.lineTo(-2,14);g.fill();g.restore()}else{g.font=`700 ${CAP[c].length>2?24:30}px Changa`;g.fillText(CAP[c],x+cw/2,y-1+d)}}x+=cw+10});g.restore()}
const tc1=()=>HUDX.canvas.width/W;

/* ---------- خطوة المرحلة ---------- */
const ls=lvStep;lvStep=function(dt){ls.apply(this,arguments);const L=G.lv;if(!L||G.mode!=='play')return;if(AB.gold)mineStep();rollStep(L,dt);if(!L.bridge){wallStep(L);tipStep(L,dt)}};
const dk=drawKeeper;drawKeeper=function(L){dk.apply(this,arguments);for(const w of L.walls||[])if(!w.t&&w.x>L.cx-260&&w.x<L.cx+W+260){if(AB.giant&&Math.abs(G.p.x-w.x)<420)glow(w.x,w.y-170,240,'#ffd45e',.25+.12*Math.sin(G.t*5));X.save();X.translate(w.x,w.y-36);draw('oldbell',1);X.restore()}
 for(const q of L.roll||[]){X.save();X.globalAlpha=clamp((1.9-q.t)*4,0,1);X.translate(q.x,q.y);blit(SH.rparts,S1.rparts,6,{rot:q.r});X.restore()}};

/* ---------- الواجهة: قلوب وسيف وخط الطريق فقط، والباقي يظهر وقته ثم يختفي ---------- */
const hd=hud;hud=function(){hd.apply(this,arguments);if(G.mode!=='play'&&G.mode!=='pause')return;X.save();X.setTransform(R.S,0,0,R.S,0,0);const L=G.lv,p=G.p;
 if(RW.combo>=5)text('×'+RW.combo,46,150,26,RW.combo>=20?'#ffd45e':'#fff','center');
 if(L&&!L.bridge){const x=440,w=400,y=26,u=clamp(p.x/L.w,0,1);X.fillStyle='rgba(8,6,16,.7)';X.fillRect(x-4,y-4,w+8,12);X.fillStyle='#4a4066';X.fillRect(x,y,w,4);X.fillStyle=G.b.d.c;X.fillRect(x,y,w*u,4);for(const a of L.arenas||[])if(a.boss.hp>0){X.fillStyle=SIDES[a.boss.t].c;X.fillRect(x+w*a.x0/L.w-4,y-4,8,12)}for(const f of L.lan||[]){X.fillStyle=f.on?'#ffd45e':'#6f6690';X.fillRect(x+w*f.x/L.w-2,y+10,4,6)}X.fillStyle='#fff';X.fillRect(x+w*u-4,y-6,8,16);tipDraw(L)}
 if(RW.open!=null&&L&&!L.bridge&&p.x<900){X.globalAlpha=clamp((3.2-RW.open)*2,0,1)*clamp(RW.open*3,0,1);text('المرحلة '+(G.bi+1)+' من 8',640,104,22,G.b.d.c);X.globalAlpha=1}
 if(L&&L.lanT>0){X.globalAlpha=clamp(L.lanT*3,0,1);text('فانوس '+L.lan.filter(f=>f.on).length+' من '+L.lan.length,640,84,24,'#ffd45e');X.globalAlpha=1}
 const q=RW.gain;if(q&&q.t>0){const a=clamp(q.t*4,0,1)*clamp((4.2-q.t)*3,0,1),[n,h,c]=GAIN[q.k];X.globalAlpha=a*.78;X.fillStyle='#07050d';X.fillRect(0,196,W,178);X.fillStyle=c;X.fillRect(0,196,W,4);X.fillRect(0,370,W,4);X.globalAlpha=a;text('قدرة جديدة',640,234,22,'#d9d2f0');text(n,640,292,50,c);text(h,640,344,27);X.globalAlpha=1}
 const C=RW.card;if(!q&&C&&L&&L.bridge&&C.t<14){const a=clamp((14-C.t)*2,0,1);X.globalAlpha=a;text('هدأ '+BOSSES[C.i].name,640,196,34,BOSSES[C.i].c);text(C.grade,640,290,84,C.grade==='S'?'#ffd45e':'#fff');text('الفوانيس '+C.lan+' من 5',640,334,24,'#d9d2f0');X.globalAlpha=1}
 X.restore()};
const sc=scene;scene=function(b){sc(b);RW.air()};
const fl=UI.fell;UI.fell=function(){const i=G.bi;fl.apply(this,arguments);if(GAIN['w'+i])RW.gain={k:'w'+i,t:-1.2}};
window.S1DBG={SH,rig,blit};
})();
</script>
