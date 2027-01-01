const SC=q=>(window.SCENE??=[]).push(q);
function sky(L){let a=0;for(const [x0,x1]of L.skies){const c=L.cx+W/2;a=Math.max(a,clamp((c-x0+500)/600,0,1)*clamp((x1-c+500)/600,0,1))}a*=clamp((-L.cy-60)/380,0,1);if(a>0)SC({sky:1,a})}
function well(x){const y=564;glow(x,y-90,240,'#8a4dff',.4+.1*Math.sin(G.t*2));PR('well',x,y);for(let i=0;i<9;i++){const u=(G.t*.25+hash(i))%1;X.globalAlpha=1-u;box(x-70+hash(i+3)*140+Math.sin(G.t+i)*10,y-140-u*190,6,6,'#b88cff');X.globalAlpha=1}}
function fallen(x,y,s,rot){oldBell(x,y-34,rot<-.25?0:rot>.25?2:1,1)}
function tower(L){for(const [x0,x1]of L.towers){if(L.cx+W<x0||L.cx>x1+50)continue;SC({x0:x0+6,x1,y0:-360,y1:562});
 for(const [x,y]of[[120,360],[660,120],[160,-90],[580,-330]]){glow(x0+x,y+10,230,'#ff8a2c',.34+.04*Math.sin(G.t*3+x));PR('window',x0+x,y)}
 for(const x of[300,760])chain(x0+x,Math.max(-380,L.cy-20),290,Math.sin(G.t*.8+x)*14)}}
function hall(L){const z=L.zones.at(-1);if(L.cx+W<z.x)return;for(let i=0;i<6;i++){const x=z.x+245+i*290;if(x>L.cx-90&&x<L.cx+W+90)PR('banner',x,-250+(i%2)*56)}
 for(const [x,h]of[[530,160],[1290,160],[1740,160]]){glow(z.x+x,h-90,150,'#ff9a2c',.34+.04*Math.sin(G.t*8+x));PR('candle',z.x+x,h+3)}}
function chasm(x0,x1){for(let i=0;x0+60+i*160<x1;i++)chain(x0+60+i*160,-20,130+hash(i)*220,Math.sin(G.t*.8+i)*12);
 const g=X.createLinearGradient(0,470,0,900);g.addColorStop(0,'rgba(4,2,10,0)');g.addColorStop(.4,'rgba(4,2,10,.92)');g.addColorStop(1,'#020106');box(x0,470,x1-x0,800,g);
 for(let i=0;i<14;i++){const u=(G.t*.12+hash(i))%1;X.globalAlpha=(1-u)*.6;box(x0+30+hash(i+1)*(x1-x0-60),800-u*330,6,6,'#7a5cc8');X.globalAlpha=1}}
function tint(L){const c=L.cx+W/2;for(const z of L.zones){if(!z.tint)continue;const a=clamp((c-z.x+300)/600,0,1)*clamp((z.x+z.w-c+300)/600,0,1);if(a<=0)continue;X.globalAlpha=a;box(L.cx-20,L.cy-20,W+40,H+40,z.tint);X.globalAlpha=1}}
function scenery(L){const Z=L.zones,see=(x,w)=>x+w>L.cx-60&&x<L.cx+W+60;
 for(const x of[170,1330]){const X1=Z[1].x+x;if(see(X1-110,220))PR('perch',X1,564)}
 for(const x of[120,560,1000,1440]){const X1=Z[6].x+x;if(!see(X1-60,120))continue;glow(X1,350,200,'#ff7a1c',.4+.05*Math.sin(G.t*9+x));PR('torch'+Math.floor(G.t*9+x)%3,X1,564)}
 for(let i=0;i<9;i++){const X1=Z[7].x+150+i*360;if(!see(X1-220,440)||L.pits.some(([a,b])=>X1>a-130&&X1<b+130))continue;if(i%2)fallen(X1,590,0,(hash(i+2)-.5)*1.4);else PR('grave'+(i/2)%3,X1,564)}
 {const x0=Z[9].x,x1=x0+2500;if(see(x0,2500)){SC({x0,x1,y0:200,y1:766,heat:1});for(let x=x0+255;x<x1-100;x+=520){if(!see(x-200,400))continue;glow(x,690,300,'#ff5a14',.4+.05*Math.sin(G.t*7+x));PR('oven',x,764);}}}
}
const dd=drawDoor;drawDoor=function(L){if(!L.map||L.tut)return dd(L);const seen=(a,b)=>L.cx+W>a&&L.cx<b;
 sky(L);tint(L);tower(L);scenery(L);for(const [a,b]of L.pits)if(seen(a-40,b+40))chasm(a-40,b+40);hall(L);
 if(seen(0,500))well(270);if(seen(1500,2100))fallen(1860,585,0,-.5)};
function wall(){}
function gate(x,y,c){for(let i=-1;i<=1;i++)chain(x+i*26,y-430,y-10,0);glow(x,y-200,130,c,.32+.1*Math.sin(G.t*5));box(x-44,y-446,88,18,'#08050e');box(x-40,y-442,80,10,c)}
function drawBell(b){const sw=Math.sin(G.t*14)*b.sw*.45+Math.sin(G.t*1.4+b.x)*.04;glow(b.x,b.y,110,'#ffd45e',.35+b.sw*.5);PR('gong',b.x,b.y-58,{rot:Math.round(sw*24)/24})}
function drawGhost(q){const pain=q.g==='pain',on=q.life>0;if(!on&&pain||on&&q.life<1.8&&Math.floor(q.life*9)%2)return;if(on)glow(q.x,q.y+8,q.w*.7,pain?'#ff4d6a':'#ffd45e',.45);const n=Math.max(1,Math.round(q.w/96));for(let i=0;i<n;i++)PR(pain?'pain':'ghost',q.x-q.w/2+(i+.5)*q.w/n,q.y-4,{a:on?1:.2})}
