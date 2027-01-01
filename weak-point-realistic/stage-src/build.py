# يبني game.html من النسخة السابقة + رسوم وقواعد المرحلة الأولى. التشغيل: python3 build.py <قاعدة> <مجلد الصفحات> <مجلد الخط> <الناتج>
import sys,re,json,base64,os
base,sh,fonts,out=sys.argv[1:5];here=os.path.dirname(os.path.abspath(__file__));rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read();b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
s=open(base,encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n:print(f'توقعت {n} ووجدت {c}: {a[:90]!r}')
    if c==n:s=s.replace(a,b)
    return
def cut(a,z,b='',keep=False):
    global s
    if s.count(a)!=1:return print(f'{s.count(a)}: {a[:80]!r}')
    i=s.index(a);j=s.index(z,i+len(a));s=s[:i]+b+s[j+(0 if keep else len(z)):]
OLD=True  # رسوم الشخصيات السابقة إلى أن تُصمَّم الجديدة
# الخط
faces=''.join('@font-face{font-family:Changa;src:url(data:font/woff2;base64,%s) format("woff2");font-weight:400 700%s}\n'%(b64(f'{fonts}/changa-{n}-600-normal.woff2'),r) for n,r in(('arabic',';unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF'),('latin','')))
i=s.index('@font-face{');s=s[:i]+faces+s[s.index('*{box-sizing',i):];s=s.replace('Handjet','Changa')
im=lambda n:f'data:image/webp;base64,{b64(f"{sh}/{n}.webp")}'
sub('</style><script>const __D',rd('style.css')+f':root{{--tbg:url({im("titlebg")});--tch:url({im("titlech_old" if OLD else "titlech")})}}\n</style><script>const __D')
# صور القوائم الجديدة بدل القديمة
if not OLD:
  for k,n in(('bell1','bell1'),('bell2','bell2'),('bell3','bell3'),('hero','heroui')):
      s,c=re.subn(r'("%s": ")data:[^"]+'%k,lambda m:m[1]+im(n),s,count=1);assert c==1,k
# الدقة والرسم
sub('PIXEL=.3;','PIXEL=1;');sub('cv.height=Math.round(H*s);X.imageSmoothingEnabled=false','cv.height=Math.round(H*s);X.imageSmoothingEnabled=true')
if not OLD:
    s=s.replace('R.ok=rigDraw(null,Math.min(26,heroFrame(p)),0)','R.ok=0').replace('R.ok=rigDraw(null,Math.min(26,heroFrame(G.p)),0)','R.ok=0');sub('rigDraw(b,Math.min(26,heroFrame(G.p)),wh)','rigDraw(b,null,wh)')
# البطل
if not OLD:
    sub("if(f>26)heroArt(f-27);else if(R.ok)X.drawImage(R.cv,800*R.S,0,280*R.S,R.H*R.S,-140,-534,280,R.H);else heroCell(f);X.restore();","heroCell(f);X.restore();")
if not OLD:
    sub("else if(run)X.rotate(Math.sin(p.step*.03)*.03);else if(p.air&&!p.plunge&&p.dash<=0)X.rotate(clamp(p.vy/900,-1,1)*.1);\n const land=p.landT>0?p.landT/.13:0;X.scale(1+land*.08,1-land*.1);","\n")
if not OLD:
    sub("heroCell(f<=26?f:27);X.restore()}","heroCell(f);X.restore()}");sub("t.s===26?'#3f97ff':'#ff4058'","AB.list.length?GAIN[AB.list.at(-1)][2]:'#8f9cf0'")
if not OLD:
    sub("drawHero=rim(drawHero,'#9fe8ff');\n","")
else:sub("drawHero=rim(drawHero,'#9fe8ff');","{const d=drawHero;drawHero=function(p){rim(()=>d(p),window.KEYC?KEYC():'#9fe8ff')()}}")
sub("function text(t,x,y,s,c='#fff',al='center'){X.font=`500 ${s}px ${FNT}`;","function text(t,x,y,s,c='#fff',al='center'){s=Math.round(s*(s>30?.74:.9));X.font=`600 ${s}px ${FNT}`;")
# البطل القديم حاداً بدقة كاملة: رسمة جاهزة بحجمها النهائي، بلا تصغير ولا تنعيم
if OLD:
    for k,n in(('a_hero','hero_run'),('f_hero','hero_idle')):
        s,c=re.subn(r'("%s": ?")data:[^"]+'%k,lambda m:m[1]+im(n),s,count=1);assert c==1,k
    sub("a_hero:{w:432,h:379,ax:179,ay:327,","a_hero:{w:230,h:202,ax:95,ay:174,");sub("const HK=.4/.75,","const HK=1,");sub("z=HK*.665;X.drawImage(IM.f_hero","z=1;X.drawImage(IM.f_hero")
    s,c=re.subn(r'("f_hero":)\[\[.*?\]\]',lambda m:m[1]+open(sh+'/hero_idle.json').read(),s,count=1);assert c==1
    sub("im=IM.a_hero,sc=HK,A=R.mh.a","im=IM.a_hero,sc=8/15,A=R.mh.a");sub("rx=x-m.ax,up=m.ay-y;","rx=(x-m.ax)/sc,up=(m.ay-y)/sc;")
    sub("return R.tx[k]=t}","if(k==='a_hero')for(const q of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,q,gl.NEAREST);return R.tx[k]=t}")
    sub(" X.save();X.translate(p.x,p.y+3);X.scale(p.f,1);\n"," X.save();X.imageSmoothingEnabled=false;X.translate(Math.round(p.x),Math.round(p.y+3));X.scale(p.f,1);\n")
# القدرات
sub("if(p.buf>0&&p.dash<=0&&(p.coy>0||p.jumps<2))","if(p.buf>0&&p.dash<=0&&(p.coy>0||Math.max(1,p.jumps)<AB.j))");sub("function charge(){const p=G.p;if(","function charge(){const p=G.p;if(AB.giant&&");sub("say('السيف العملاق جاهز',1);","")
sub("function power(){if(G.lv)","function power(){if(!AB.giant)return;if(G.lv)")
sub("const full=p.pow>=POW;for(let i=0;i<POW;i++)","const full=AB.giant&&p.pow>=POW;for(let i=0;i<POW*AB.giant;i++)");sub("pwOn=full;document","pwOn=full;document")
sub("const pf=Math.min(1,G.p.pow/POW);","{const u=document.getElementById('pw');if(u.hidden===!!AB.giant)u.hidden=!AB.giant}const pf=Math.min(1,G.p.pow/POW);")
# ردّ القذائف
sub("if(over(x,y,w,h,s.x-s.r,s.y-s.r,s.r*2,s.r*2)){s.l=0;any=1;","if(!s.mine&&over(x,y,w,h,s.x-s.r,s.y-s.r,s.r*2,s.r*2)){any=1;if(parry(s))continue;s.l=0;")
sub("for(const s of G.shots)if(s.cut&&Math.abs(s.x-hx)<(up?115:lo?165:150)&&Math.abs(s.y-hy)<(up?150:lo?70:120)){","for(const s of G.shots)if(!s.mine&&(s.cut||AB.gold&&s.kind!=='wave')&&Math.abs(s.x-hx)<(up?115:lo?165:150)&&Math.abs(s.y-hy)<(up?150:lo?70:120)){if(parry(s))continue;")
sub("else if(circ(s.x,s.y,s.r*.82))strike(s.x);","else if(!s.mine&&circ(s.x,s.y,s.r*.82))strike(s.x);");sub("if(circ(s.x,s.y,s.r*.82)){strike(s.x);if(p.dash<=0)s.l=0}","if(!s.mine&&circ(s.x,s.y,s.r*.82)){strike(s.x);if(p.dash<=0)s.l=0}")
# الأعداء والزعيم
sub("e.t==='bat'&&ad>210","(e.t==='bat'||e.t==='bbat')&&ad>230");sub("const br=Math.sin(e.n*4)*.015;X.scale((e.f<0","X.imageSmoothingEnabled=!im.own;const br=Math.sin(e.n*4)*.015;X.scale((e.f<0")
if not OLD:sub("if(h.chain){prop(b.ph?1:0,h.x,h.y,h.r*2.3,h.t*5,on?1:.8);return}","if(h.chain){bellFist(h,on);return}")
sub("say(e.elite?'سقط التابع المميز':'فُتح الباب',1.6);","");sub("say('اهزم التابع المميز أولاً',1.4)","say('الطريق مغلق',1)");sub("say('اهزم الحارس أولاً',1.2)","say('الباب مغلق',1)")
sub("say('تم الحفظ. عادت حياتك',1.8)","say('حُفظ تقدمك',1.3)");sub("text(mi<L.at?'تم الحفظ':'مكان الحفظ',m.x,m.y-160,30,'#fff')","0")
sub("if(e.t==='owl'){p.max++;say('سقطت البومة. فُتح الطريق وزاد قلبك',2.6)}else{say('هزمتَ '+SB[e.t].n+'. فُتح الطريق',2.4);}p.hp=p.max","p.hp=p.max")
sub("say('نزل مصعد السلاسل إلى البرج',2.2)","say('نزل المصعد',1.5)");sub("if(b.hint&&!L.rung)text('اضرب الجرس بسيفك',b.x-80,b.y-180+Math.sin(G.t*3)*4,34,'#ffd45e');","");sub("text('جرس المصعد',b.x+10,b.y-232,28,'#ffd45e')","text('المصعد',b.x+10,b.y-232,28,'#ffd45e')")
sub("say('انتبه! '+SB[e.t].n,1.8)","G.msg=null",2)
sub("&&performance.now()-hit<gap+250)show(","&&performance.now()-hit<gap+250)console.warn(")
sub("<p>ثمانية عمالقة، وسيف واحد مشقوق.</p>","")
# الجثة والمشهد الأول
if not OLD:sub("body??=bake();const w=body.width*HK,h=body.height*HK;","body=heroBody();if(!body)continue;const w=body.width*2,h=body.height*2;X.imageSmoothingEnabled=false;")
if not OLD:cut("const hero=(f,x,y,s)=>g.drawImage(im,",";","const hero=(f,x,y,s)=>heroOn(g,f,x,y,s*2);")
cut("// درس الأزرار: مكان أسود غريب","</script>","",True)
# مشاهد برج الأجراس: قطع مرسومة، وسماء وجدران بكامل الدقة
i=s.index("function sky(L){");j=s.index("// وجه الجدار",i);s=s[:i]+rd('scenery.js')+s[j:]
i=s.index("// وجه الجدار");j=s.index("const dk=drawKeeper;drawKeeper=function(L){dk(L);if(!L.map",i);s=s[:i]+s[j:]
a="for(const s of[-52,46])for(let y=-420;y<f.y;y+=18)box(f.x+s";i=s.index(a);j=s.index("}",s.index("box(f.x-60,f.y,120,5",i));s=s[:i]+"for(const s of[-46,46])chain(f.x+s,Math.max(-440,L.cy-20),f.y);PR('lift',f.x,f.y)"+s[j:]
sub("const mist=prog(",rd('sky.glsl.js')+"const mist=prog(")
sub("box(u,0,0,1280,720);\n gl.enable(gl.BLEND);","box(u,0,0,1280,720);\n gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);if(lv)for(const q of window.SCENE||[]){u=use(q.sky?skyP:wallP);if(q.sky){gl.uniform1f(u.al,q.a);gl.uniform1f(u.cy,-k.y);box(u,0,0,1280,720)}else{gl.uniform2f(u.gr,q.x0,q.x1);gl.uniform2f(u.yr,sy(q.y0),sy(q.y1));gl.uniform1f(u.heat,q.heat||0);gl.uniform1f(u.al,q.a??1);const a=Math.max(0,640+(q.x0-camx)*zs),b=Math.min(1280,640+(q.x1-camx)*zs),t=Math.max(0,sy(q.y0)),e=Math.min(720,sy(q.y1));if(b>a&&e>t)box(u,a,t,b-a,e-t)}}window.SCENE=[];")
sub("(HANG[id]||[]).forEach(","(open?[]:HANG[id]||[]).forEach(");sub("gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);if(lv)for","gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);const open=lv&&(window.SCENE||[]).some(q=>q.sky&&q.a>.4);if(lv)for")
# الأجراس الساقطة والزعيم النائم
if not OLD:
    a="if(w<1.1){glow(S.x,S.y-120,300,'#7a6ad0',.3);";i=s.index(a);j=s.index("if(!w){for(let i=0;i<3;i++)",i);s=s[:i]+"sleeper(S.x,S.y,w);if(w<1.1){"+s[j:]
if not OLD:
    a="else{const im=IM[G.b.d.id+1],h=G.b.d.h[0]";i=s.index(a);j=s.index("X.restore()}",i)+len("X.restore()}");s=s[:i]+s[j:]
# الحقيبة والمتجر والمهمات
i=s.index("/* ---------- اليرقات والحقيبة ---------- */");j=s.index("})();",s.index("else if(e.code==='KeyI')openBag()},true);",i));s=s[:i]+"window.SIDES=SB;\n"+s[j:]
i=s.index("function build(){const v={id:'bell'");j=s.index("const LIFT=[560,-240]",i);s=s[:i]+rd('map1.js')+s[j:]
i=s.index("<script>/*vault-shop.js*/");j=s.index("</script>",i)+len("</script>");s=s[:i]+rd('slots.js').strip()+s[j:]
g0=open(os.path.join(sh,'gamify.old'),encoding='utf-8').read();i=s.index(g0.strip()[:120]);j=s.index(g0.strip()[-160:],i)+160;s=s[:i]+rd('reward.js')+s[j:]
# الخلفية بكامل دقة الشاشة، والنص كذلك
sub("render=function(){crispBg();tx.setTransform(1,0,0,1,0,0);","render=function(){const w=Math.min(2560,Math.round(cv.clientWidth*(devicePixelRatio||1)))||1280;if(tc.width!==w){tc.width=w;tc.height=Math.round(w*9/16)}tx.setTransform(1,0,0,1,0,0);")
sub("tx.setTransform(m.a*2,m.b*2,m.c*2,m.d*2,m.e*2,m.f*2);","const q=tc.width/cv.width;tx.setTransform(m.a*q,m.b*q,m.c*q,m.d*q,m.e*q,m.f*q);");sub("pointer-events:none;image-rendering:pixelated';cv.after(tc);const tx=tc.getContext('2d');","pointer-events:none';cv.after(tc);const tx=window.HUDX=tc.getContext('2d');")
cut("(()=>{const done=new WeakSet();const crispBg=","IM[k]=o}};","(()=>{")
if not OLD:sub("ours=new Set(),block","ours=new Set(['bell1','bell2','bell3','hero'].map(k=>__I(k))),block")
sub("scr.querySelectorAll('svg').forEach(svg);back()})","scr.querySelectorAll('svg').forEach(svg)})");sub("scr.querySelectorAll('img').forEach(img);back()})();","scr.querySelectorAll('img').forEach(img)})();")
sub("maxW=1600","maxW=1920");sub("for(int i=0;i<15;i++){u=X0","for(int i=0;i<10;i++){u=X0");sub("lv-=1./14.;","lv-=1./9.;")
import cine;cine.apply(sub,cut,s)
# الكلام والمرحلة
J=json.load(open(f'{sh}/sheets.json'))
for k in J:J[k]['src']=im(k)
st=rd('stage1.js').replace('/*OLD*/0',str(int(OLD))).replace('/*SHEETS*/',json.dumps(J,separators=(',',':'))).replace('/*PROPS*/',open(f'{sh}/props.json').read()).replace('/*PROPSRC*/',json.dumps(im('props')))
i=s.index("<script>/*story.js*/");i=s.index("<script>/*bell-map.js*/",i);j=s.index("</script>",i)+len("</script>\n");s=s[:j]+"<script>/*words.js*/\n"+rd('words.js')+"</script>\n"+st+s[j:]
# الصعوبة الجديدة، وبلا ارتداد عند الإصابة
sub("p.vy=-420;p.vx=(p.x<from?-1:1)*420;p.kb=.22;","")
sub("const POW=7;","")
sub("*(G.easy?.7:1));b.hp=b.max","*DIF.boss[G.dif]);b.hp=b.max")
sub("const hp=SB[t].hp[G.easy?1:0]","const hp=Math.round(SB[t].hp[G.easy?1:0]*Math.max(1,DIF.boss[G.dif]))")
sub("btn('easy',G.easy?'الصعوبة: سهل':'الصعوبة: عادي','sm')","btn('easy','الصعوبة: '+DIF.names[G.dif],'sm')")
sub("easy(){G.easy=!G.easy;store.set('easy',G.easy);e.target.closest('button').textContent=G.easy?'الصعوبة: سهل':'الصعوبة: عادي'}","easy(){DIF.set((G.dif+1)%4);e.target.closest('button').textContent='الصعوبة: '+DIF.names[G.dif]}")
sub("const opts=()=>",rd('diff.js')+"const opts=()=>")  # قبل أول قائمة
# المطر، وحافة ضوء أخف
sub("X.shadowColor=col;X.shadowBlur=0","X.shadowColor=col.length===7?col+'70':col;X.shadowBlur=0")
k=s.rindex('</body>');s=s[:k]+'<script>/*menu.js*/\n'+rd('menu.js')+'</script>\n'+s[k:]
k=s.rindex('</body>');s=s[:k]+'<script>/*rain.js*/\n'+rd('rain.js')+'</script>\n'+s[k:]
open(out,'w',encoding='utf-8').write(s);print('OK',len(s)//1024,'KB')
