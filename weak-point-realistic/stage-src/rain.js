// مطر المرحلة الأولى: ثلاث طبقات عمق، ورذاذ على الأرض والمنصات
{const h=n=>{const v=Math.sin(n*127.1)*43758.5453;return v-Math.floor(v)},m=(a,b)=>((a%b)+b)%b;
const d=drawHero;drawHero=function(p){d.apply(this,arguments);const L=G.lv;if(!L||L.id!=='bell'||L.tut||L.bridge)return;const t=G.t,cx=L.cx,cy=L.cy;
 X.save();X.lineCap='round';
 for(const [n,sp,len,w,a] of[[150,620,14,1,.16],[90,880,24,1.4,.22],[34,1250,40,2.2,.28]]){X.strokeStyle=`rgba(190,205,255,${a})`;X.lineWidth=w;X.beginPath();
  for(let i=0;i<n;i++){const k=i+len*13,x=m(h(k)*1500-t*sp*.18-cx*w*.4,1500)-110,y=m(h(k+.5)*840+t*sp-cy*w*.4,840)-60;X.moveTo(cx+x,cy+y);X.lineTo(cx+x-len*.18,cy+y+len)}X.stroke()}
 X.fillStyle='#cfdcff';
 for(let i=0;i<70;i++){const c=t*2.6+h(i),q=c%1,x=cx+h(i*7+Math.floor(c))*1280;
  const g=L.plats.find(s=>Math.abs(x-s.x)<s.w/2)||L.gr.find(s=>x>s.x&&x<s.x+s.w);if(!g)continue;
  X.globalAlpha=.55*(1-q);for(const s of[-1,1])X.fillRect(x+s*q*11,g.y-2-Math.sin(q*3.14)*9,2,2);X.fillRect(x-q*7,g.y-1,q*14,1)}
 X.restore()}}
