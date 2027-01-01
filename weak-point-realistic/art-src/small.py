from paint import *
# ---------- البطل: جسد أسود، وفي صدره شق القلب
def scarf(c,x,y,L,a0,wob,w=17,ph=0):
    for s in(0,1):
        P=[(x,y)];a=math.radians(a0+s*17)
        for i in range(1,8):
            t=i/7;P.append((P[-1][0]+math.cos(a+math.sin(t*5+ph+s*1.7)*wob)*L/7,P[-1][1]+math.sin(a+math.sin(t*5+ph+s*1.7)*wob)*L/7))
        W=[w*(.55+.75*i/7) for i in range(8)];Lp=limb(P,W);e=P[-1];c.part(Lp[1:9]+[(e[0]-16,e[1]-13,0),(e[0]+3,e[1],0),(e[0]-13,e[1]+15,0)]+Lp[10:],BLACK,bulge=.5,sh=.5,cut=[([(p[0],p[1]-2) for p in P],3,-4)],lum=.08)
def sword(c,x,y,a,L=150):
    with c.push(x,y,a):
        c.part([(6,-7),(L*.3,-10),(L*.72,-9),(L,0,0),(L*.72,7),(L*.3,9),(6,7)],BLACK,R=7,lum=.1,cut=[([(8,0),(L*.9,0)],2,-4)])
        Z=[(14,1),(L*.16,-4),(L*.24,4),(L*.36,-3),(L*.45,3),(L*.57,-4),(L*.68,2),(L*.8,-1),(L*.95,0)]
        c.fill([(p[0],p[1],0) for p in Z],'#9fb4ff',.9,closed=False,w=4.5,blur=1.4,add=True);c.fill([(p[0],p[1],0) for p in Z],'#ffffff',1,closed=False,w=1.8)
        c.part([(-2,-17),(7,-14),(9,0),(7,14),(-2,17),(1,0)],STEEL,sh=.4,edge=1);c.part(rrect(-27,-4,28,8,3),BLACK,lum=.1,edge=1,cut=[([(-24+i*6,-5),(-21+i*6,5)],1.6,-3) for i in range(4)]);c.part(ell(-30,0,5,5),STEEL,edge=1)
def heroine(pose='idle'):
    c=Cv(460,400);X,Y=(210,0) if pose!='hit' else (180,0);atk=pose=='hit';g=372
    lean=16 if atk else 3
    with c.push(X,g):
        scarf(c,-4,-172+(8 if atk else 0),150,186 if atk else 168,.35,18,.6 if atk else 0)
        if not atk:sword(c,30,-74,38,142)
        F=[((-10,-92),(-44,-58),(-76,-8)),((14,-92),(52,-62),(54,-8))] if atk else [((-12,-92),(-20,-50),(-27,-8)),((12,-92),(20,-50),(21,-8))]
        for i,(a,b,d) in enumerate(F):
            c.part(limb([a,b,d],[29,21,16]),BLACK,lum=-.03 if i==0 else 0);c.part([(d[0]-11,d[1]-16),(d[0]+10,d[1]-16),(d[0]+13,d[1]-3),(d[0]+27,d[1]+5),(d[0]+26,d[1]+10,0),(d[0]-13,d[1]+10,0)],BLACK,cut=[([(d[0]-12,d[1]-9),(d[0]+12,d[1]-9)],2.4,3)])
        with c.push(0,-88,lean):
            # معطف ممزق
            c.part([(-27,-78),(0,-86),(27,-78),(33,-34),(43,10),(50,40,0),(34,28),(25,52,0),(10,34),(-3,58,0),(-16,34),(-33,54,0),(-38,28),(-56,38,0),(-45,2),(-34,-36)],BLACK,cut=[([(-15,-60),(-21,-12),(-31,40)],3,-4),([(4,-50),(2,0),(-2,46)],3,-4),([(18,-56),(25,-8),(33,30)],3,-4)])
            c.part([(-32,-30),(0,-22),(32,-30),(33,-18),(0,-9),(-34,-18)],BLACK,lum=.12,sh=.4,edge=1);c.part(ell(4,-16,7,7),STEEL,sh=.3,edge=1,lum=-.25)
            # الشق: قطعة القلب
            K=[(4,-68,0),(13,-58,0),(5,-51,0),(14,-42,0),(3,-28,0),(5,-41,0),(-5,-49,0),(3,-57,0)]
            c.fill(K,'#8fa6ff',.9,blur=3,add=True);c.fill(K,'#ffffff')
            # الغطاء: قمة طويلة تنثني للخلف
            with c.push(3,-92,-lean*.6,1.22):
                c.part([(-33,14),(-36,-16),(-28,-46),(-34,-66),(-62,-82,0),(-22,-84),(10,-60),(29,-34),(35,-8),(30,16),(0,26)],BLACK,cut=[([(-52,-79),(-22,-70),(4,-46),(14,-30)],3.4,-4),([(-28,-38),(-26,-6),(-20,14)],3,-4)])
                c.fill([(-4,-36),(20,-34),(32,-12),(27,12),(10,18),(-8,8),(-14,-14)],'#010103')
                for ex,ew in((5,7.5),(23,5.5)):
                    E=[(ex-ew,-9),(ex-ew*.2,-16),(ex+ew,-13+3),(ex+ew*.7,-3),(ex-ew*.5,-1)];c.fill(E,'#9fb4ff',.8,blur=3.2,add=True);c.fill(E,'#ffffff')
            c.part([(-32,-88),(0,-80),(33,-88),(37,-74),(4,-62),(-36,-72)],BLACK,lum=.07,cut=[([(-34,-80),(2,-71),(35,-80)],2.6,-4)])
        if atk:
            c.part(limb([(14,-150),(44,-142),(84,-136)],[21,17,14]),BLACK);sword(c,98,-138,-4,172)
        else:
            c.part(limb([(20,-152),(33,-116),(27,-80)],[20,17,14]),BLACK);c.part(ell(28,-74,9,9),BLACK,lum=.05)
    return c.out(1)
# ---------- ناسك الجرس: سرطان يسكن جرساً مهجوراً
def claw(c,x,y,a,k=1,op=18):
    with c.push(x,y,a,k):
        with c.push(-30,0,op):c.part([(4,8),(-16,18),(-44,16),(-66,-3,0),(-40,0),(-14,-4)],CHITIN,cut=[([(-52,4),(-26,8)],2,2)])
        c.part([(8,-14),(-12,-27),(-42,-26),(-74,-4,0),(-50,-8),(-34,0),(-16,8),(6,16),(18,4)],CHITIN,cut=[([(-6,-20),(-34,-20)],3,3)])
        for i in range(4):c.part([(-52+i*10,-9+i*1.6),(-48+i*10,1+i*1.6,0),(-44+i*10,-7+i*1.6)],BONE,sh=.2,edge=.8)
def crab(p=0,bob=0,arm=(-100,-46,-116,-82),cl=(-124,-106,38,24),lid=0):
    c=Cv(460,380);g=356
    st=lambda i,o:(math.sin(p+i*2.1+o)*15,max(0,math.cos(p+i*2.1+o))*13)
    with c.push(264,g):
        for i,(x,kx,fx) in enumerate([(30,80,92),(8,62,64),(-16,40,30)]):c.part(limb([(x,-62+bob),(x+kx*.62,-92+i*5+bob),(x+fx+st(i,3.1)[0],-4-st(i,3.1)[1])],[26,24,15]),CHITIN,lum=-.1,cut=[([(x+kx*.5,-96),(x+kx*.72,-80)],2.4,-4)])
        c.push(0,bob);claw(c,-88,-58,10,.92,16)
        # الجرس: بيت مائل مكسور الحافة
        with c.push(52,-236+bob,17):
            w,h=116,142;c.part(ell(0,h*.985,w,w*.3),BRONZE,sh=0);c.fill(ell(0,h*1.0,w*.86,w*.22),'#0d0408')
            bell(c,w,h,mouth=.22,extra=[([(-26,24),(-12,54),(-32,76),(-14,104),(-24,128)],2.6,-6),([(-14,104),(14,112),(20,136)],2,-5)])
            c.fill([(44,h*.56),(56,h*.52),(66,h*.66),(54,h*.74),(42,h*.68)],'#0d0408')
            pass
        # الجسم والرأس
        c.part([(-4,-112),(-52,-106),(-84,-82),(-82,-52),(-46,-34),(10,-32),(52,-44),(54,-82),(30,-104)],CHITIN,cut=[([(-70,-84),(-34,-96),(16,-94)],3,3),([(-60,-54),(-20,-48),(30,-54)],3,-4),([(-8,-94),(-4,-50)],3,-4)])
        for i in range(5):c.part(limb([(-74+i*8,-60),(-80+i*8,-46),(-74+i*8,-36+i%2*4)],[7,6,3]),CHITIN,sh=.3,edge=1,lum=.05)
        for ex,ey,bx in((-98,-150,-64),(-48,-160,-36)):
            c.part(limb([(bx,-92),((bx+ex)/2-4,-118),(ex,ey+6)],[11,9,10]),CHITIN);c.part(ell(ex,ey,21,22),BONE,sh=.4,lum=.1);c.fill(ell(ex-3,ey+1,17,18),'#ffb020');c.fill(ell(ex-6,ey+2,6,15),'#16050a');c.part([(ex-24,ey-10,0),(ex-10,ey-25),(ex+12,ey-24),(ex+23,ey-4,0),(ex,ey-11)],CHITIN,sh=.6,edge=1)
        c.pop()
        for i,(x,kx,fx) in enumerate([(26,58,68),(0,36,30),(-26,14,-6)]):c.part(limb([(x,-48+bob),(x+kx*.7,-74+i*6+bob),(x+fx+st(i,0)[0],-st(i,0)[1])],[30,28,17]),CHITIN,cut=[([(x+kx*.55,-80+i*6),(x+kx*.85,-64+i*6)],2.6,-4)])
        c.push(0,bob);c.part(limb([(-60,-62),arm[:2],arm[2:]],[24,20,18]),CHITIN);claw(c,cl[0],cl[1],cl[2],1.3,cl[3]);c.pop()
    return c.out(1)
# ---------- وطواط الجرس
def fur(c,x,y,rx,ry,m,n=90,L=13,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):
        v=i/n;yy=-1+2*v;hw=math.sqrt(max(0,1-yy*yy));u=r.uniform(-1,1)*hw;a=math.radians(90-u*42+r.uniform(-12,12));X,Y=x+u*rx,y+yy*ry;l=L*r.uniform(.7,1.2)
        c.part([(X-3,Y-2),(X+3,Y-2),(X+math.cos(a)*l*.6+2,Y+math.sin(a)*l*.6),(X+math.cos(a)*l,Y+math.sin(a)*l,0),(X+math.cos(a)*l*.6-2,Y+math.sin(a)*l*.6)],m,sh=.18,edge=.7,lum=.12*(1-v)-.2*abs(u)+r.uniform(-.06,.08))
def bat(wa=0,wy=1,bob=0,swing=0,jaw=0):
    c=Cv(460,440);cx,cy=230,210+bob
    for s in(-1,1):
        with c.push(cx,cy,0,1):
            c.push(0,0,wa*s,s*.66,wy)
            sh,el,wr=(26,-12),(92,-62),(132,-104);T=[(238,-64),(222,16),(170,64),(104,76)]
            P=[(22,-16),(60,-44),(132,-104,0),(190,-96),(238,-64,0),(218,-26),(222,16,0),(192,26),(170,64,0),(136,52),(104,76,0),(68,50),(30,44)]
            c.part(P,LEATH,R=40,bulge=.32,cut=[([wr,((wr[0]+t[0])/2+8,(wr[1]+t[1])/2-6),t],4.5,4) for t in T]+[([(wr[0]+(t[0]-wr[0])*k+6,wr[1]+(t[1]-wr[1])*k+18),(wr[0]+(t[0]-wr[0])*k-22,wr[1]+(t[1]-wr[1])*k+34)],1.6,-2) for t in T[1:] for k in(.45,.7)])
            c.part(limb([sh,el,wr],[20,15,10]),SKIN);c.part([(wr[0]-5,wr[1]),(wr[0]-2,wr[1]-26,0),(wr[0]+7,wr[1]-2)],BONE,edge=1)
            for t in T:c.part(limb([wr,((wr[0]+t[0])/2+8,(wr[1]+t[1])/2-6),t],[9,7,4]),SKIN,sh=.35,edge=1)
            c.pop();c.push(0,0,0,s,1)
            # الأذن
            c.part([(8,-36),(14,-84),(44,-118,0),(56,-78),(40,-30)],SKIN);c.part([(18,-40),(22,-78),(41,-102,0),(46,-74),(34,-38)],LEATH,sh=.3,edge=0,lum=-.05,cut=[([(24,-52),(40,-60)],2,-3),([(26,-66),(42,-74)],2,-3)])
            c.part(limb([(14,62),(20,82)],[10,7]),SKIN)
            for i in(-1,0,1):c.part([(18+i*6,80),(18+i*9,98,0),(23+i*6,80)],BONE,sh=.2,edge=1)
            c.pop()
    FU=mat('#07040f #1a1030 #35204f #5b3a74 #9168a0 #d0a9c8',grain=.1,bump=.3,rim='#ffb45a',ra=.3)
    c.part(ell(cx,cy+28,37,48),FU);fur(c,cx,cy+26,35,44,FU,26,19,3)
    c.part(ell(cx,cy-18,41,35),FU);fur(c,cx,cy-26,37,26,FU,16,15,5)
    for s in(-1,1):
        E=[(cx+s*6,cy-20),(cx+s*16,cy-32),(cx+s*33,cy-35,0),(cx+s*30,cy-17),(cx+s*15,cy-12)];c.fill(E,'#ffb020',.9,blur=4,add=True);c.fill(E,'#14050a');c.fill([(cx+(x-cx)*.93+s*.8,cy-22+(y-cy+22)*.8,*q) for x,y,*q in E],'#ffc23a');c.fill(ell(cx+s*18,cy-22,2.6,8),'#14050a')
    c.part([(cx-9,cy-4),(cx,cy-20,0),(cx+9,cy-4),(cx,cy+1)],SKIN,sh=.4,edge=1);
    c.fill([(cx-21,cy+2),(cx,cy+6),(cx+21,cy+2),(cx+13,cy+17+jaw),(cx-13,cy+17+jaw)],'#16040a')
    for x,l in((-13,13),(-5,7),(5,7),(13,13)):c.part([(cx+x-3.4,cy+3),(cx+x+3.4,cy+3),(cx+x,cy+4+l,0)],BONE,sh=0,edge=.6)
    c.part([(cx-30,cy+17),(cx,cy+29),(cx+30,cy+17),(cx+31,cy+26),(cx,cy+40),(cx-31,cy+26)],LEATH,sh=.5,edge=1)
    with c.push(cx,cy+40,swing,1.35):
        c.fill(ell(0,44,24,8),'#0b0308');c.part(ell(0,50,8,9),IRON);bell(c,26,42,mouth=.2)
    return c.out(1)
