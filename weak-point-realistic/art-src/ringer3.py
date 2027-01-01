# الرنّان قطعاً: ثلاثة أجسام (شكل لكل مرحلة) بثلاثة وجوه، وقبضتان وساق وحلقة سلسلة
from paint import *
import paint
from boss import fist,brickleg
HOT=mat('#1c0a0c #4a1712 #8a3312 #cc5f18 #f59a30 #ffd06a #fff0b0',grain=.1,bump=.3)
DARKB=mat('#0e0a16 #241a30 #43304a #6e4a58 #a8765a #dfae70 #fff0c0',grain=.1,bump=.3)
C0=(400,420);NP=7
def eye(c,x,y,w,h,s,face):
    P=[(-w,h*.5,0),(-w,-h*.1),(-w*.55,-h*.42),(0,-h*.66,0),(w*.55,-h*.42),(w,-h*.1),(w,h*.5,0)]
    with c.push(x,y,s*9):
        c.part([(p[0]*1.34,p[1]*1.24+1,*p[2:]) for p in P],BRONZE,R=8,sh=.5);c.fill(P,'#1a0508')
        if face<2:
            c.fill([(p[0]*.84,p[1]*.86,*p[2:]) for p in P],'#ff8a1c' if face==0 else '#ffc24a');c.fill([(p[0]*.48,p[1]*.5+h*.06,*p[2:]) for p in P],'#fff0a0' if face==0 else '#ffffff')
            c.fill([(-4,-h*.34,0),(4,-h*.34,0),(4,h*.42,0),(-4,h*.42,0)],'#1a0508')
        else:c.fill([(-w*.8,h*.1),(0,h*.28),(w*.8,h*.1)],'#a04a18',closed=False,w=6)
        d=1 if face<2 else -.3
        c.part([(-w*1.5,-h*.72-s*h*.26*d,0),(w*1.5,-h*.72+s*h*.26*d,0),(w*1.42,-h*.2+s*h*.3*d),(0,-h*.24+(0 if face<2 else h*.3)),(-w*1.42,-h*.2-s*h*.3*d)],BRONZE,R=7,sh=.85)
def body(form=0,face=0,tilt=0):
    c=Cv(800,760);cx,top=0,-170;c.push(400,420,tilt);B=(BRONZE,HOT,DARKB)[form];w,h=176,338;keep=paint.BRONZE
    with c.push(cx,top,-4):
        c.part([(x,y) for x,y in ell(0,h*.985,w,w*.25)],B,sh=0)
        cr=[([(-60,64),(-46,110),(-70,150),(-52,196)],3,-7),([(104,206),(84,236),(112,262),(98,300)],3,-7)]
        bell(c,w,h,m=B,mouth=.20,extra=cr)
        if form:
            G=[[(-62,40),(-44,84),(-76,120),(-58,170)],[(84,36),(70,74),(96,104),(84,150)],[(120,214),(96,244),(126,276),(112,318)],[(-140,262),(-118,290),(-142,320)],[(10,20),(-4,48),(12,70)]][:3 if form==1 else 5]
            for L in G:c.fill([(x,y,0) for x,y in L],'#3a0a08',closed=False,w=11);c.fill([(x,y,0) for x,y in L],'#ff9a24' if form==1 else '#ffb84a',closed=False,w=6);c.fill([(x,y,0) for x,y in L],'#fff0a0',closed=False,w=2)
        o=(0,14,-26)[face]
        M=[(-112,232,0),(-78,222),(-46,240,0),(-14,226),(20,242,0),(56,224),(84,236,0),(114,226,0),(104,276+o*.5),(72,312+o),(20,326+o),(-38,322+o),(-84,300+o),(-106,264+o*.5)]
        c.part([(x*1.07,(y-270)*1.13+270,*q) for x,y,*q in M],B,R=9,sh=.6);c.fill(M,'#1c0407')
        if face<2:
            c.fill([(x*.84,(y-276)*.74+284,1) for x,y,*q in M],'#b8300f');c.fill([(x*.6,(y-276)*.5+296,1) for x,y,*q in M],'#ff8a1c');c.fill([(x*.32,(y-276)*.28+304,1) for x,y,*q in M],'#ffe48a')
        for x,y,hh,ww in[(-92,232,34,15),(-58,232,46,17),(-22,238,38,16),(16,238,44,16),(54,232,42,16),(90,234,34,13)]:c.part([(x-ww,y-5),(x+ww,y-5),(x+ww*.5,y+hh*.5),(x+2,y+hh,0),(x-ww*.55,y+hh*.5)],BONE,sh=.5)
        for x,y,hh,ww in[(-70,306,28,14),(-30,322,34,15),(12,328,32,14),(54,318,32,14)]:c.part([(x-ww,y+5+o),(x-ww*.5,y-hh*.5+o),(x,y-hh+o,0),(x+ww*.5,y-hh*.5+o),(x+ww,y+5+o)],BONE,sh=.4,lum=-.1)
        eye(c,-57,128,29,66,1,face);eye(c,59,128,29,66,-1,face)
        for i in range(9):t=-1.25+i*.3125;c.part(ell(math.sin(t)*164,h*.91+30*math.cos(t),7,7),GOLD,sh=.5,edge=1)
    with c.push(cx,top-16,-6):
        c.part([(-262,-36,0),(-120,-42),(0,-50),(120,-42),(258,-32,0),(266,26,0),(130,30),(0,34),(-130,30),(-268,24,0)],WOOD if form<2 else IRON,R=26,bulge=.9,cut=[([(-250,-8),(0,-14),(250,-4)],4,-4),([(-240,10),(0,8),(240,12)],3,-4)])
        for x in(-196,-84,84,196):c.part(rrect(x-16,-52,32,96,5),IRON if form<2 else GOLD,R=9);c.part(ell(x,-32,6,6),GOLD,sh=.4,edge=1);c.part(ell(x,24,6,6),GOLD,sh=.4,edge=1)
        for s in(-1,1):c.part(ell(s*238,14,20,20),IRON);c.fill(ell(s*238,14,8,8),'#0b0308')
        def tw(x,k,hh):
            with c.push(x,-44,0,k):
                c.part([(-52,0,0),(-44,-50,0),(44,-50,0),(52,0,0)],STONE,R=14,cut=[([(-60,-25),(60,-25)],4,-5)])
                for q in(-33,0,33):c.part([(q-12,-46,0),(q-12,-74,0),(q+12,-74,0),(q+12,-46,0)],STONE,R=6,sh=.4)
                c.part([(-30,-70,0),(0,-70-hh,0),(30,-70,0)],IRON,R=14,sh=.5);c.part(ell(0,-72-hh,9,9),GOLD)
        if form==0:tw(0,1,62)
        elif form==1:
            for x,a,hh in((-34,-10,70),(0,0,104),(34,10,74)):
                with c.push(x,-40,a):c.fill([(-22,4),(-20,-hh*.45),(0,-hh,0),(20,-hh*.45),(22,4)],'#e85a14');c.fill([(-11,4),(-10,-hh*.35),(0,-hh*.66,0),(10,-hh*.35),(11,4)],'#ffd45e')
        else:tw(-140,.7,70);tw(140,.7,70);tw(0,1.05,96)
    return c.out(0)
def part(i):
    c=Cv(240,240)
    if i==0:fist(c,120,124,1.25,0,1)
    elif i==1:fist(c,120,124,1.05,0,-1)
    elif i==2:brickleg(c,120,74,110,66,0)
    elif i==3:c.part(ell(120,120,24,15),IRON);c.fill(ell(120,120,12,5),'#08060c')
    elif i==4:c.part(rrect(98,114,44,12,5),IRON)
    elif i==6:c.push(120,82);bell(c,38,62,mouth=.22)
    else:c.part(ell(120,120,62,62),IRON,sh=0);[c.part([(120+math.cos(a)*58-8*math.sin(a),120+math.sin(a)*58+8*math.cos(a)),(120+math.cos(a)*92,120+math.sin(a)*92,0),(120+math.cos(a)*58+8*math.sin(a),120+math.sin(a)*58-8*math.cos(a))],BONE,sh=0) for a in np.arange(8)*math.pi/4]
    return c.out(0)
def old(tilt):
    c=Cv(560,560)
    with c.push(280,280,tilt):
        c.push(0,-150);c.part([(x,y) for x,y in ell(0,300*.985,160,40)],DARKB,sh=0);c.fill(ell(0,300,138,30),'#0d0408')
        bell(c,160,300,m=DARKB,mouth=.2,extra=[([(-60,30),(-34,80),(-70,130),(-30,190),(-52,250)],5,-8),([(-30,190),(20,206),(34,250)],4,-7),([(70,60),(50,110),(84,150)],4,-7)])
        c.fill([(60,150,0),(96,136,0),(112,190,0),(78,214,0),(52,186,0)],'#0d0408')
    return c.out(0)
def wing(i):return None
