from paint import *
SLATE=mat('#0c0916 #1b162e #30284c #4d4270 #75669a #a99bc4')
CREAM=mat('#2c1c26 #5a3d45 #947062 #c9a683 #ecd5a8 #fff4d2')
SACK=mat('#1c1016 #3d2528 #6b4638 #9c7150 #c9a06e #ecd09a')
# ---------- البومة: وجهها فم جرسين، ومنها القفزة الثانية
def owl(wa=0,bob=0,eye=1,fold=1):
    c=Cv(640,460);cx,cy=320,230+bob
    for s in(-1,1):
        with c.push(cx+s*52,cy-34,wa*s,s*fold,1):
            for i in range(6):
                a=math.radians(-8+i*17);L=212-i*17;x,y=math.cos(a)*L,math.sin(a)*L;nx,ny=-math.sin(a),math.cos(a)
                c.part([(0,-10),(x*.55-nx*25,y*.55-ny*25),(x*.84-nx*19,y*.84-ny*19),(x+nx*9,y+ny*9,0),(x*.8+nx*19,y*.8+ny*19),(x*.5+nx*23,y*.5+ny*23),(0,22)],SLATE,bulge=.5,lum=-.12 if i%2 else 0)
            c.part([(-16,-26),(50,-46),(126,-40),(150,-14),(104,26),(50,44),(-10,48)],SLATE,bulge=.6,lum=.06)
    c.part([(cx-30,cy+92),(cx+30,cy+92),(cx+42,cy+164,0),(cx+14,cy+148),(cx,cy+172,0),(cx-14,cy+148),(cx-42,cy+164,0)],SLATE,bulge=.5,lum=-.1)
    for s in(-1,1):
        for i in(-1,0,1):c.part([(cx+s*34+i*11-6,cy+110),(cx+s*34+i*11+6,cy+110),(cx+s*34+i*15,cy+140,0)],GOLD,sh=.3)
    c.part([(cx,cy-92),(cx+62,cy-64),(cx+74,cy+20),(cx+52,cy+98),(cx,cy+120),(cx-52,cy+98),(cx-74,cy+20),(cx-62,cy-64)],SLATE)
    c.part([(cx,cy-30),(cx+44,cy-8),(cx+46,cy+52),(cx,cy+104),(cx-46,cy+52),(cx-44,cy-8)],CREAM,sh=.3)
    for r,n in((0,3),(1,4),(2,3),(3,2)):
        for i in range(n):x=cx+(i-(n-1)/2)*25;y=cy+8+r*22;c.part([(x-11,y-6),(x+11,y-6),(x+8,y+6),(x,y+14,0),(x-8,y+6)],SACK,sh=.15,lum=.05)
    c.part([(cx-88,cy-172,0),(cx-44,cy-134),(cx,cy-126),(cx+44,cy-134),(cx+88,cy-172,0),(cx+82,cy-102),(cx+68,cy-44),(cx,cy-22),(cx-68,cy-44),(cx-82,cy-102)],SLATE,lum=.04)
    for s in(-1,1):
        x=cx+s*36;y=cy-86;c.part(ell(x,y,37,37),BRONZE,sh=.5);c.fill(ell(x,y,27,27),'#16060c');
        if eye:c.fill(ell(x,y,23,23),'#ffb52e' if eye<2 else '#ffe27a');c.fill(ell(x-s*3,y+1,10 if eye<2 else 5,11),'#16060c');c.fill(ell(x-s*3-5,y-6,4,4),'#fff4d2')
        else:c.part(ell(x,y,27,27),SLATE,sh=.2,lum=.05);c.fill([(x-20,y+6),(x,y+14),(x+20,y+6)],'#16060c',closed=False,w=5)
        c.part([(cx+s*4,cy-104),(cx+s*74,cy-138,0),(cx+s*78,cy-118),(cx+s*8,cy-84)],SLATE,sh=.6,lum=-.05)
    c.part([(cx-13,cy-76),(cx,cy-88),(cx+13,cy-76),(cx,cy-38,0)],GOLD,sh=.5)
    return c.out(0)
# ---------- قارع الأجراس: أحدب مقنّع بكيس، مطرقته جرس، ومنه السيف العملاق
def ringer(H=(-132,-118,14),p=None,bob=0,eye=1,crouch=0):
    c=Cv(760,720);g=690;up=H[1]<-250
    with c.push(440,g):
        for i,x in enumerate((38,-34)):
            q=(p or 0)+i*math.pi;x+=0 if p is None else math.cos(q)*26;c.push(0,0 if p is None else -max(0,math.sin(q))*20)
            c.part([(x-26,-92),(x+28,-92),(x+27,-18),(x-22,-18)],LEATH,lum=-.1);c.part([(x-46,-24),(x-14,-38),(x+28,-30),(x+30,0,0),(x-50,0,0)],LEATH);c.pop()
        c.push(0,bob+crouch)
        # الذراع البعيدة
        c.part(limb([(66,-232),(112,-150),(70,-96)],[58,48,40]),SACK,lum=-.12);c.part(ell(64,-88,26,24),SACK,lum=-.12)
        # الرداء والحدبة
        c.part([(-58,-246),(-28,-318),(50,-352),(122,-312),(146,-216),(126,-110),(140,-52,0),(96,-66),(66,-38,0),(30,-62),(-8,-36,0),(-40,-62),(-82,-42,0),(-74,-130)],ROBE)
        for X in(-34,18,70):c.part([(X-5,-128),(X+5,-128),(X+9,-74),(X-1,-58,0),(X-8,-76)],ROBE,sh=.25,lum=-.2)
        c.part([(-76,-146),(0,-126),(124,-148),(126,-130),(0,-106),(-77,-126)],ROPE,sh=.5,lum=-.12)
        c.part([(-20,-122),(-4,-122),(0,-76),(-8,-62,0),(-22,-74)],ROPE,sh=.4)
        # الرأس: كيس بعين واحدة
        c.part([(-120,-262),(-98,-306),(-50,-312),(-22,-276),(-30,-218),(-66,-196),(-108,-212)],SACK);c.part([(-96,-216),(-62,-206),(-26,-226),(-16,-208),(-58,-186),(-96,-200)],ROPE,sh=.5)
        c.fill(ell(-88,-258,19,20),'#16060c')
        if eye:c.fill(ell(-90,-258,11,13),'#ff9a24' if eye<2 else '#ffd45e');c.fill(ell(-92,-260,5,6),'#fff0a0')
        else:c.fill([(-104,-256),(-88,-250),(-72,-256)],'#9c7150',closed=False,w=5)
        c.fill([(-60,-284,0),(-46,-262,0)],'#3d2528',closed=False,w=5);c.fill([(-62,-264,0),(-44,-282,0)],'#3d2528',closed=False,w=5)
        # المطرقة والذراع
        with c.push(H[0],H[1],H[2]):
            c.part(rrect(-130,-9,260,18,6),WOOD)
            with c.push(-118,0,90):
                c.push(0,-54);bell(c,66,112,mouth=.24);c.pop()
        hx,hy=(H[0]+math.cos(math.radians(H[2]))*50,H[1]+math.sin(math.radians(H[2]))*50)
        c.part(limb([(2,-238),((hx+2)/2-(0 if up else 26),(hy-238)/2+16),(hx,hy)],[72,60,46]),SACK);c.part(ell(hx,hy,31,29),SACK,lum=.03)
        for i in range(3):c.part(ell(hx-18+i*16,hy-4,10,15),SACK,sh=.35,lum=.08)
        c.pop()
    return c.out(0)
