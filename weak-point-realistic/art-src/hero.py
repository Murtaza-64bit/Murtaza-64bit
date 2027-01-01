# البطل بالمفاصل: كل إطار زوايا. لون الوشاح (بنفسجي خالص) وبرق السيف (سماوي خالص) علامتان تلوّنهما اللعبة
from paint import *
MARK=mat('#180018 #380038 #600060 #900090 #c000c0 #ff00ff',ink='#0a000a')
W,Hh,AX,AY=660,500,300,410
D=math.radians
v=lambda p,a,l:(p[0]+math.cos(D(a))*l,p[1]+math.sin(D(a))*l)
def scarf(c,x,y,a0,ph,L=140,wob=.32,w=21):
    for s in(0,1):
        P=[(x,y)];a=D(a0+s*19-4)
        for i in range(1,8):
            b=a+math.sin(i/7*5+ph+s*1.9)*wob;P.append((P[-1][0]+math.cos(b)*L*(1-.22*s)/7,P[-1][1]+math.sin(b)*L*(1-.22*s)/7))
        Lp=limb(P,[w*(.62+.7*i/7) for i in range(8)]);e=P[-1];c.part(Lp[1:9]+[(e[0]-14,e[1]-13,0),(e[0]+4,e[1],0),(e[0]-12,e[1]+14,0)]+Lp[10:],MARK,bulge=.5,sh=.5,lum=.06)
def sword(c,x,y,a,L=158):
    with c.push(x,y,a):
        c.part([(6,-9),(L*.3,-12),(L*.72,-11),(L,0,0),(L*.72,9),(L*.3,11),(6,9)],STEEL,R=9,lum=-.25)
        Z=[(14,1),(L*.16,-4),(L*.24,4),(L*.36,-3),(L*.45,3),(L*.57,-4),(L*.68,2),(L*.8,-1),(L*.93,0)]
        c.fill([(p[0],p[1],0) for p in Z],'#00ffff',1,closed=False,w=5.5)
        c.part([(-3,-19),(8,-16),(10,0),(8,16),(-3,19),(1,0)],STEEL,sh=.4,edge=1);c.part(rrect(-27,-5,28,10,3),BLACK,lum=.1,edge=1)
def hero(th=((96,90),(84,90)),lean=3,ua=70,fa=100,sa=38,ba=None,sc=168,ph=0,dy=0,air=False,head=0,eye=1,wob=.32,flare=0,nosword=False,L=158,drop=0):
    """th زاويتا الفخذ والساق لكل رجل (90 للأسفل، 0 للأمام)"""
    c=Cv(W,Hh);feet=[]
    for t,s in th:k=v((0,0),t,44);feet.append(v(k,s,46))
    low=max(f[1] for f in feet)+10;hy=AY-low+dy+drop
    with c.push(AX,hy):
        sh=v((0,-4),lean-90,66);sh=(sh[0],sh[1])
        scarf(c,sh[0]-6,sh[1]-14,sc,ph,wob=wob)
        if ba is not None:e=v((sh[0]-12,sh[1]),ba[0],36);h=v(e,ba[1],34);c.part(limb([(sh[0]-12,sh[1]),e,h],[21,18,16]),BLACK,lum=-.03)
        if not nosword and sa>60 and sa<200:e=v(sh,ua,38);h=v(e,fa,36);sword(c,h[0],h[1],sa,L)
        for i,(t,s) in enumerate(th):
            o=(-11 if i==0 else 11,-4);k=v(o,t,44);f=v(k,s,46);c.part(limb([o,k,f],[31,23,18]),BLACK,lum=-.04 if i==0 else .03)
            with c.push(f[0],f[1],max(-60,min(60,(s-90)*.55)) if air or abs(s-90)>30 else 0):c.part([(-12,-14),(11,-14),(15,-2),(28,5),(27,11,0),(-14,11,0)],BLACK,lum=.05)
        with c.push(0,0,lean):
            f=flare;c.part([(-28,-76),(0,-86),(28,-76),(33,-34),(42,6),(47,32,0),(33,20),(24,42,0),(10,26),(-4,48,0),(-16,26),(-34-f,44,0),(-39-f*.7,18),(-58-f*1.4,26-f*.5,0),(-46-f*.6,-2),(-34,-36)],BLACK,cut=[([(-15,-60),(-21,-12),(-30,30)],3,-4),([(18,-56),(25,-8),(32,24)],3,-4)])
            c.part([(-32,-30),(0,-22),(32,-30),(33,-16),(0,-8),(-34,-16)],BLACK,lum=.12,sh=.4,edge=1)
            K=[(3,-70,0),(15,-58,0),(6,-50,0),(16,-41,0),(3,-25,0),(6,-40,0),(-6,-49,0),(3,-58,0)];c.fill(K,'#00ffff')
            with c.push(3,-90,head-lean*.5,1.3):
                c.part([(-33,14),(-36,-16),(-28,-46),(-34,-64),(-60,-76,0),(-22,-82),(10,-60),(29,-34),(35,-8),(30,16),(0,26)],BLACK,cut=[([(-52,-74),(-22,-68),(4,-46),(14,-30)],3.4,-4)])
                c.fill([(-4,-36),(20,-34),(32,-12),(27,12),(10,18),(-8,8),(-14,-14)],'#010103')
                for ex,ew in((4,7.6),(23,6)):
                    E=[(ex-ew,-9),(ex-ew*.2,-17),(ex+ew,-14),(ex+ew*.8,-3),(ex-ew*.5,-1)] if eye==1 else [(ex-ew,-9),(ex+ew,-12),(ex+ew,-7),(ex-ew,-5)];
                    if eye:c.fill(E,'#ffffff')
        with c.push(0,0,lean):c.part([(-34,-90),(0,-80),(36,-90),(40,-74),(4,-60),(-38,-72)],MARK,lum=.04)
        e=v(sh,ua,38);h=v(e,fa,36)
        if not nosword and not(sa>60 and sa<200):sword(c,h[0],h[1],sa,L)
        c.part(limb([sh,e,h],[23,19,17]),BLACK,lum=.03);c.part(ell(h[0],h[1],10,10),BLACK,lum=.08)
    return c.out(1)
def run(i):
    q=i/8*2*math.pi;L=[]
    for o in(math.pi,0):
        a=q+o;t=90-40*math.sin(a);L.append((t,t+10+66*max(0,math.cos(a))))
    return dict(th=tuple(L),lean=13,ua=112+22*math.sin(q),fa=70+22*math.sin(q),sa=196-8*math.sin(q),ba=(75-26*math.sin(q),40-26*math.sin(q)),sc=184+4*math.sin(q*2),ph=q,dy=-7*abs(math.sin(q)),flare=12)
LUNGE=((122,98),(52,92));AIR=((118,150),(56,128))
F=[run(i) for i in range(8)]+[
 dict(th=((110,92),(70,92)),lean=-6,ua=-130,fa=-110,sa=-165,sc=170,ph=1),dict(th=LUNGE,lean=12,ua=-60,fa=-30,sa=-40,sc=186,ph=2,flare=10),dict(th=LUNGE,lean=18,ua=4,fa=0,sa=2,sc=190,ph=2.6,flare=14),dict(th=LUNGE,lean=22,ua=40,fa=30,sa=34,sc=194,ph=3.2,flare=10),
 dict(th=((112,92),(66,92)),lean=8,ua=150,fa=120,sa=150,sc=176,ph=0),dict(th=LUNGE,lean=14,ua=50,fa=20,sa=20,sc=186,ph=.8,flare=10),dict(th=LUNGE,lean=6,ua=-40,fa=-50,sa=-52,sc=190,ph=1.6,flare=12),dict(th=((138,86),(34,100)),lean=24,ua=130,fa=80,sa=160,sc=188,ph=2.4),
 dict(th=((140,80),(36,104)),lean=22,ua=60,fa=40,sa=28,sc=200,ph=1,wob=.4),
 dict(th=((112,140),(64,100)),lean=6,ua=100,fa=80,sa=150,ba=(110,70),sc=128,ph=.5,air=1,dy=-16),dict(th=AIR,lean=4,ua=40,fa=20,sa=200,ba=(150,130),sc=180,ph=1.2,air=1,dy=-16),dict(th=((108,120),(62,84)),lean=-4,ua=-10,fa=-40,sa=210,ba=(190,220),sc=226,ph=1.9,air=1,dy=-16,wob=.42,flare=8),
 dict(th=((150,70),(28,112)),lean=14,ua=80,fa=60,sa=24,sc=206,ph=.4),
 dict(th=((36,150),(18,140)),lean=52,ua=60,fa=30,sa=150,sc=230,ph=2,air=1,dy=-30,L=110,head=20),
 dict(th=((100,120),(56,76)),lean=-24,ua=-20,fa=30,sa=60,ba=(210,170),sc=140,ph=1,eye=2,head=-10,dy=-6,air=1),
 dict(th=((90,172),(20,96)),lean=16,ua=60,fa=86,sa=88,sc=160,ph=.6,eye=2,head=10),
 dict(th=((98,96),(86,92)),lean=-4,ua=86,fa=92,nosword=True,sc=92,ph=.4,eye=0,wob=.1),
 dict(th=((60,170),(30,150)),lean=6,ua=50,fa=110,sa=90,ba=(60,110),sc=262,ph=.8,air=1,dy=-26,wob=.3),
 dict(th=((158,172),(128,164)),lean=62,ua=30,fa=10,sa=6,sc=182,ph=1.4,air=1,dy=-40,head=-30,flare=34,wob=.16),
]+[dict(lean=3+i%2,ua=72,fa=98,sa=40,sc=166+3*(i%2),ph=i*math.pi/2,drop=0) for i in range(4)]+[
 dict(th=((96,92),(70,90)),lean=-4,ua=20,fa=-60,sa=-80,sc=170,ph=.4),dict(th=((100,92),(66,90)),lean=-8,ua=-70,fa=-84,sa=-88,sc=150,ph=1,eye=1),dict(th=((104,92),(62,90)),lean=-10,ua=-88,fa=-90,sa=-90,sc=140,ph=1.6),dict(th=((120,90),(50,92)),lean=12,ua=-10,fa=20,sa=30,sc=200,ph=2.2)]
def frame(i):return hero(**F[i])
def neck(i):
    """موضع الرقبة على لوحة الإطار: منه تُقاس طبقات ألوان الوشاح"""
    f=F[i];feet=[v(v((0,0),t,44),s,46) for t,s in f.get('th',((96,90),(84,90)))];hy=AY-max(q[1] for q in feet)-10+f.get('dy',0);a=v((0,-4),f.get('lean',3)-90,66);return AX+a[0]-6,hy+a[1]-14
def giant():
    c=Cv(260,860)
    with c.push(130,120,90,4.2):sword(c,0,0,0,162)
    return c.out(0)
