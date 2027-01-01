# قطع المكان في برج الأجراس: كل بكسل = 4 وحدات رسم. التشغيل: python3 props.py <مجلد>
import sys,json,cv2
from concurrent.futures import ProcessPoolExecutor as Pool
from paint import *
from sheets import shrink
MOSS=mat('#0b1016 #1a2630 #2c404a #466068 #6c8c8c #a4c4b4 #e0f0d8',grain=.1,bump=.3)
CLOTH=mat('#14060e #2e0c1c #541428 #821e34 #b03444 #d86a5c #ffc090',grain=.05,bump=.2)
DIM=mat('#0a0812 #181428 #2a2444 #403862 #5e5488 #8c82b4 #c8c0e8',grain=.1,bump=.3)
def flame(c,x,y,s,k=0):
    for w,h,col in((26,74,'#d8480e'),(18,54,'#ff8f1e'),(9,32,'#ffe27a')):
        d=(-10,4,12)[k]*h/74
        c.fill([(x-w*s,y,1),(x-w*.9*s,y-h*.4*s),(x-w*.35*s+d*.5,y-h*.7*s),(x+d,y-h*s*(1,1.14,.9)[k],0),(x+w*.45*s+d*.3,y-h*.6*s),(x+w*s,y-h*.3*s),(x+w*.9*s,y,1)],col)
def torch(k):
    c=Cv(200,500);c.part([(90,130,0),(110,130,0),(112,480,0),(88,480,0)],IRON,R=10);c.part(rrect(64,462,72,26,5),STONE)
    for y in(200,330):c.part(rrect(82,y,36,16,4),GOLD,R=5)
    flame(c,100,112,1,k);c.part([(56,92,0),(144,92,0),(126,140),(74,140)],IRON,R=14);c.part(rrect(50,86,100,14,4),GOLD,R=5);return c.out(0),100,488
def grave(k):
    c=Cv(320,360)
    if k==0:
        c.part([(70,340,0),(70,150),(90,80),(160,50),(230,80),(250,150),(250,340,0)],MOSS,R=26,cut=[([(190,90),(168,140),(196,190),(176,230)],4,-7)]);c.fill([(146,120,0),(174,120,0),(174,152,0),(204,152,0),(204,178,0),(174,178,0),(174,250,0),(146,250,0),(146,178,0),(116,178,0),(116,152,0),(146,152,0)],'#141c26')
    elif k==1:
        with c.push(160,340,-8):c.part([(-24,0,0),(-24,-170,0),(-86,-170,0),(-86,-216,0),(-24,-216,0),(-24,-286,0),(24,-286,0),(24,-216,0),(86,-216,0),(86,-170,0),(24,-170,0),(24,0,0)],MOSS,R=14)
    else:c.part([(80,340,0),(80,190),(130,160,0),(150,196,0),(196,150,0),(240,170),(246,340,0)],MOSS,R=22);c.part([(20,340,0),(34,306,0),(72,300,0),(88,340,0)],MOSS,R=8)
    c.part([(40,346,0),(50,324,0),(270,324,0),(286,346,0)],MOSS,R=8);return c.out(0),160,346
def banner():
    c=Cv(240,760);c.part(rrect(10,10,220,18,6),WOOD,R=8);c.part([(30,24,0),(210,24,0),(206,300),(210,640,0),(166,720,0),(120,650,0),(74,720,0),(30,640,0),(34,300)],CLOTH,R=20,cut=[([(80,40),(74,400),(84,660)],5,-5),([(156,40),(164,380),(154,650)],5,-5)])
    c.push(120,250);bell(c,44,74,m=GOLD,mouth=.2);return c.out(0),120,10
def gong():
    c=Cv(280,420);c.part(rrect(60,8,160,24,6),IRON,R=9)
    for y in range(30,120,26):c.part(ell(140,y+8,11,15),IRON);c.fill(ell(140,y+8,4,7),'#08060c')
    c.part(ell(140,340,22,26),IRON);c.push(140,140);bell(c,92,176,m=GOLD,mouth=.18);return c.out(0),140,110
def perch():
    c=Cv(440,820);c.part([(196,60,0),(244,60,0),(250,800,0),(190,800,0)],DIM,R=18,cut=[([(190,y),(250,y+6)],4,-6) for y in range(150,780,92)])
    c.part(rrect(40,40,360,34,8),WOOD,R=12);c.part(rrect(172,24,96,60,8),IRON,R=12);c.part(rrect(166,776,108,36,6),DIM,R=10)
    for x in(74,350):c.part(ell(x,96,12,18),IRON);c.part([(x-20,112,0),(x+20,112,0),(x+28,160,0),(x-28,160,0)],GOLD,R=10)
    return c.out(0),220,812
def well():
    c=Cv(1100,1000)
    for x in(190,870):c.part([(x-26,120,0),(x+26,120,0),(x+30,760,0),(x-30,760,0)],WOOD,R=16)
    c.part([(90,180,0),(200,60,0),(900,60,0),(1000,180,0)],IRON,R=26,cut=[([(x,66),(x-(8 if x>540 else 26),176)],5,-7) for x in range(260,960,96)]);c.part(rrect(150,190,790,34,8),WOOD,R=12);c.part([(530,220,0),(546,220,0),(546,520,0),(530,520,0)],WOOD,R=5)
    c.part([(480,510,0),(596,510,0),(582,604,0),(494,604,0)],WOOD,R=16);c.part(rrect(474,508,128,18,4),IRON,R=6)
    c.part([(140,700,0),(950,700,0),(930,980,0),(160,980,0)],DIM,R=30)
    for r in range(4):
        for i in range(8):
            x=150+i*112-(r%2)*50;a,b=max(x,150),min(x+104,942)
            if b-a>30:c.part(rrect(a,714+r*66,b-a,60,10),DIM,R=12,lum=((i*7+r*5)%5-2)*.05)
    c.fill([(180,660),(546,640),(910,660),(900,704),(546,716),(190,704)],'#05030a')
    c.part([(110,690,0),(980,690,0),(970,740,0),(120,740,0)],DIM,R=16,lum=.12);return c.out(0),545,980
def window():
    c=Cv(420,640);o=[(40,620,0),(40,210),(90,90),(210,20),(330,90),(380,210),(380,620,0)];c.part(o,DIM,R=24);i=[(84,590,0),(84,220),(122,128),(210,74),(298,128),(336,220),(336,590,0)];c.fill(i,'#a8480f');c.fill([(210+(x-210)*.8,350+(y-350)*.86,*q) for x,y,*q in i],'#f08a22');c.fill([(210+(x-210)*.46,390+(y-390)*.62,*q) for x,y,*q in i],'#ffcf66')
    c.part([(200,70,0),(220,70,0),(220,600,0),(200,600,0)],IRON,R=6)
    for y in(240,420):c.part([(80,y,0),(340,y,0),(340,y+16,0),(80,y+16,0)],IRON,R=5)
    c.part(rrect(20,596,380,34,6),DIM,R=10,lum=.1);return c.out(0),210,330
def candle():
    c=Cv(300,320)
    for x,h in((70,110),(150,190),(224,80)):
        c.part([(x-26,300,0),(x-24,300-h),(x+24,304-h),(x+26,300,0)],BONE,R=14);flame(c,x,300-h,.55,1)
    c.part([(20,312,0),(34,290),(266,290),(284,312,0)],BONE,R=8,lum=-.2);return c.out(0),150,312
def oven():
    c=Cv(760,900);c.part([(30,880,0),(30,360),(120,140),(380,40),(640,140),(730,360),(730,880,0)],mat('#12060a #2c1014 #4a1c1c #6c2e26 #944a34 #c47a50 #f0b888',grain=.1,bump=.3),R=40,cut=[([(60+i*92,360+((i*3)%4)*110),(150+i*80,366+((i*3)%4)*110)],5,-7) for i in range(7)])
    i=[(150,860,0),(150,440),(220,300),(380,240),(540,300),(610,440),(610,860,0)];c.fill(i,'#1c0406');flame(c,290,860,4.2,0);flame(c,450,860,4.6,2);flame(c,380,860,3.4,1)
    for x in(230,330,430,530):c.part([(x-11,270,0),(x+11,270,0),(x+11,864,0),(x-11,864,0)],IRON,R=7)
    c.part(rrect(140,520,480,26,6),IRON,R=8);return c.out(0),380,880
def lift():
    c=Cv(300,120);c.part([(16,30,0),(284,30,0),(268,92,0),(32,92,0)],WOOD,R=18,cut=[([(x,34),(x,88)],4,-7) for x in(84,150,216)]);c.part(rrect(8,16,284,24,8),GOLD,R=8)
    for x in(40,260):c.part(ell(x,62,13,13),IRON,R=6)
    return c.out(0),150,16
def ghost(k):
    c=Cv(200,130);c.part([(8,16,0),(192,16,0),(180,96,0),(20,96,0)],GOLD if k==0 else CLOTH,R=18);c.part(rrect(2,8,196,22,5),GOLD if k==0 else BONE,R=7);c.part(ell(100,64,15,15),IRON,R=6);return c.out(0),100,8
L=[('torch0',torch,0),('torch1',torch,1),('torch2',torch,2),('grave0',grave,0),('grave1',grave,1),('grave2',grave,2),('banner',banner),('gong',gong),('perch',perch),('well',well),('window',window),('candle',candle),('oven',oven),('lift',lift),('ghost',ghost,0),('pain',ghost,1)]
def job(q):
    a,ax,ay=q[1](*q[2:]);n=16;c,s=shrink(a,.25);
    for _ in range(9):
        p=np.pad(s,1);s=s&~(~p[:-2,1:-1]&~p[2:,1:-1]&~(p[1:-1,:-2]&p[1:-1,2:]))
    l=cv2.cvtColor(np.float32(c/255),cv2.COLOR_RGB2LAB)[s];cv2.setRNGSeed(3);_,_,ce=cv2.kmeans(l[np.random.default_rng(1).choice(len(l),min(len(l),20000),False)],n,None,(3,30,.3),2,cv2.KMEANS_PP_CENTERS)
    t=np.zeros_like(c);t[s]=ce[np.argmin(((l[:,None]-ce[None])**2).sum(-1),1)];o=cv2.cvtColor(t,cv2.COLOR_LAB2RGB)*255;p=np.pad(s,1);o[s&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])]=H('#08050e')*255
    ys,xs=np.where(s);a=np.dstack([np.clip(o,0,255),s*255]).round().astype(np.uint8)[ys.min():ys.max()+1,xs.min():xs.max()+1];return q[0],a,round(ax/4)-int(xs.min()),round(ay/4)-int(ys.min())
if __name__=='__main__':
    with Pool(4) as e:R=sorted(e.map(job,L,chunksize=1),key=lambda r:-r[1].shape[0])
    W=520;x=y=h=0;M={};P=[]
    for n,a,ax,ay in R:
        if x+a.shape[1]>W:x,y,h=0,y+h+1,0
        M[n]=[x,y,a.shape[1],a.shape[0],ax,ay];P.append((a,x,y));x+=a.shape[1]+1;h=max(h,a.shape[0])
    S=np.zeros((y+h,W,4),np.uint8)
    for a,x,y in P:S[y:y+a.shape[0],x:x+a.shape[1]]=a
    o=sys.argv[1];b=cv2.cvtColor(S,cv2.COLOR_RGBA2BGRA);cv2.imwrite(o+'/props.png',b);cv2.imwrite(o+'/props.webp',b,[cv2.IMWRITE_WEBP_QUALITY,101]);json.dump(M,open(o+'/props.json','w'));print(M)
