import cv2,numpy as np,json,sys,math
M=json.load(open('m.json'));rd=lambda f:cv2.imread(f,-1)
W,H=1280,720;GY=560
def C(h):return np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32)
def cell(n,i,scarf=('#8a2338','#c8354a','#ff6a5c'),blade='#dff0ff'):
    q=M[n];a=rd(n+'.png');x,y=i%q['c']*q['w'],i//q['c']*q['h'];a=a[y:y+q['h'],x:x+q['w']].copy();b,g,r=[a[...,k].astype(int) for k in range(3)];s=a[...,3]>0
    m=s&(g==0)&(r==b)&(r>40)
    for lo,hi,c in((0,90,scarf[0]),(90,190,scarf[1]),(190,256,scarf[2])):a[m&(r>=lo)&(r<hi),:3]=C(c)
    a[s&(r==0)&(g==255)&(b==255),:3]=C(blade);return a,q['ax'],q['ay']
def light(a,L):
    """إضاءة المشهد على الرسمة بدرجات محدودة: لون عام، وحافة من جهة المصدر بدرجتين"""
    if not L:return a
    amb,key,side,st=L;s=a[...,3]>0;o=a[...,:3].astype(np.float32);lum=o.max(-1);glow=lum>225;e=o*C(amb)/255;p=np.pad(s,3)
    sh=lambda dx,dy:p[3+dy:3+dy+s.shape[0],3+dx:3+dx+s.shape[1]]
    r1=s&~sh(side,0)|s&~sh(0,-1)&sh(-side,0);r2=s&~r1&(~sh(2*side,0)|~sh(side,-1)|~sh(side,-2))
    e[r1]=e[r1]*.3+C(key)*st;e[r2]=e[r2]*.75+C(key)*st*.38;e[glow]=o[glow];a=a.copy();a[...,:3]=np.clip(e,0,255);return a
def put(F,A,x,y,flip=0):
    a,ax,ay=A
    if flip:a=a[:,::-1];ax=a.shape[1]-ax
    x-=ax;y-=ay;h,w=a.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(F.shape[1],x+w),min(F.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    t=a[y0-y:y1-y,x0-x:x1-x];F[y0:y1,x0:x1]=np.where(t[...,3:]>0,t,F[y0:y1,x0:x1])
def tiles(F,gy,cam,P,T=16):
    """بلاطات 16×16: حافة علوية، وصفّا حجر، ثم ظلمة تتدرج بنقاط"""
    h,w=F.shape[:2];Y,Xx=np.mgrid[gy:h,0:w];y=Y-gy;x=Xx+cam;p=[C(c) for c in P];o=np.zeros((h-gy,w,3),np.float32)+p[1]
    row=(y-5)//T;xx=x+(row%2)*T;bx=xx%(T*2);by=(y-5)%T;idn=(xx//(T*2)*7+row*13)%5
    o[:]=p[2];o[idn==0]=p[3];o[idn==3]=p[1];hi=(by==1)|(bx==1);lo=(by==T-1)|(bx==T*2-1);o[hi]=p[3];o[hi&(idn==0)]=p[4];o[lo]=p[1];o[(by==0)|(bx==0)]=p[0]
    k=((x//3*5+y//2*11+x//7)%23==0);o[k&~hi]*=.82
    ar=(row==1)&0==1
    o[y<5]=p[4];o[y==0]=p[5];o[y==4]=p[0];o[(y==3)]=p[3];o[(y<4)&(x%24==0)]=p[1];o[(y==1)&((x*7//5)%9<3)]=p[5]
    d=(y-26)/40.;B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;dark=d>B[y%4,x%4];o[dark]*=.5;o[(y-50)/46.>B[y%4,x%4]]=p[0]
    F[gy:,:,:3]=o;F[gy:,:,3]=255
def grass(F,gy,cam,c1,c2):
    for i in range(-2,60):
        x=int(i*37+((i*53)%19)-cam)
        for j,(dx,hh) in enumerate(((0,7),(2,10),(4,8),(6,12),(8,6))):
            for k in range(hh):
                X=x+dx+int((dx-4)*k*.06)
                if 0<=X<F.shape[1]:F[gy-k-1,X]=(*C(c2 if k>=hh-2 and j%2 else c1),255)
def back(n,cam,t,blur,grade,zoom=1.18):
    im=rd(f'bg_{n}.webp')[...,:3];im=cv2.resize(im,(1920,1080));d=rd(f'd_{n}.webp');d=d if d.ndim==2 else d[...,0];d=cv2.GaussianBlur(cv2.resize(d,(1920,1080)).astype(np.float32)/255,(0,0),5)
    y,x=np.mgrid[0:H,0:W].astype(np.float32);k=1920/W/zoom;u=(x-W/2)*k+960;v=(y-H/2)*k+505;q=d[np.clip(v,0,1079).astype(int),np.clip(u,0,1919).astype(int)];u+=cam*(.25+.9*q);a=np.sin(t*1.2+u*.004)*6*q*np.clip(1-v/600,0,1);u+=a
    b=cv2.remap(im,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32);dd=cv2.remap(d,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if blur:
        s=cv2.GaussianBlur(b,(0,0),blur);m=np.clip(abs(dd-.62)*2.4,0,1)[...,None];b=b*(1-m)+s*m
    return b*C(grade)/190,dd
R=np.random.default_rng(4);NO=cv2.GaussianBlur(R.random((360,1400)).astype(np.float32),(0,0),28);NO=(NO-NO.min())/(NO.max()-NO.min())
def fog(b,t,col,am,lo=420):
    s=np.roll(NO,int(-t*30),1);f=cv2.resize(s,(2400,720))[:,300:300+W]*cv2.resize(np.roll(NO[::-1],int(t*18),1),(2000,720))[:,:W]*2.2;y=np.mgrid[0:H,0:W][0];f=f*(.25+np.clip((y-250)/300.,0,1))*am;f=np.clip(f,0,.85)[...,None];return b*(1-f)+C(col)*f
def shaft(b,x0,w,sl,col,am,t):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);c=x0+y*sl;ww=w*(.5+y/H*1.1);g=np.exp(-((x-c)/ww)**2)*np.clip(1-y/900,0,1)*(.75+.25*np.sin((x-c)*.05+t))*am;return b+C(col)*g[...,None]
def glow(b,x,y,r,col,am):
    Y,Xx=np.mgrid[0:H,0:W];return b+C(col)*(np.exp(-((Xx-x)**2+(Y-y)**2)/r**2)*am)[...,None]
def scene(px,bg,cfg,t=0,cam=0,boss=True,hf=8,hx=300):
    sx='234'[px-2];b,d=back(bg,cam*.2,t,cfg.get('blur',0),cfg['grade'])
    for q in cfg.get('sh',()):b=shaft(b,*q,t)
    for x,y,r,c,a in cfg.get('gl',()):b=glow(b,x-cam*.35,y,r,c,a*(1+.12*math.sin(t*9+x)))
    if cfg.get('fog'):b=fog(b,t,*cfg['fog'])
    w,h=-(-W//px),-(-H//px);gy=GY//px;F=np.zeros((h,w,4),np.uint8);sc=3/px;c0=round(cam/px);L=cfg.get('L');lit=lambda A,f=0:(light(A[0][:,::-1],L)[:,::-1] if f else light(A[0],L),A[1],A[2])
    grass(F,gy,c0+10,*cfg['gr'])
    if boss:
        X,Y=round(960/px)-c0,gy-round(55*sc*1.19)+round(math.sin(t*2.4)*1.5);n='part'+sx;pp=[lit(cell(n,i)) for i in range(3)];u=sc*1.19
        put(F,pp[2],X-round(12*u),gy-round(16*u));put(F,pp[2],X+round(12*u),gy-round(16*u));put(F,pp[1],X+round(40*u),Y+round(10*u));put(F,lit(cell('ring'+sx,0)),X,Y);put(F,pp[0],X-round(40*u),Y+round(6*u))
        for s in(-1,1):
            for j in range(round(20*u)):
                yy=Y-round(20*u)+j;xx=X+s*round(39*u)
                if 0<=xx<w-1 and j%4<3:F[yy,xx:xx+2]=(*(C('#4a4866') if j%4 else C('#8f8cb4')),255)
    put(F,lit(cell('crab'+sx,int(t*7)%4)),round(620/px)-c0,gy+1)
    put(F,lit(cell('hero'+sx,hf)),round(hx/px),gy+1)
    tiles(F,gy,c0,cfg['P'])
    up=cv2.resize(F,(w*px,h*px),interpolation=cv2.INTER_NEAREST)[:H,:W];al=up[...,3:]>0
    if cfg.get('wet'):
        # الأرض الرطبة تعكس الضوء والشخصيات
        o=np.where(al,up[...,:3],b).astype(np.float32);rf=cv2.GaussianBlur(o[GY-160:GY][::-1],(0,0),5,sigmaY=9);fa=(np.linspace(.62,0,160)**1.2)[:,None,None]*cfg['wet'];o[GY:GY+160]=o[GY:GY+160]*(1-.25*fa)+rf*fa
    else:o=np.where(al,up[...,:3],b).astype(np.float32)
    if cfg.get('cine'):
        o=(o/255)**1.18*262
        for x,y,r,c,a in cfg.get('gl',()):o=glow(o,x-cam*.35,y,r*1.3,c,a*.22)
        o=fog(o,t+5,cfg['fog'][0],.13);br=cv2.GaussianBlur(np.clip(o-165,0,255),(0,0),16);o=o+br*.8
        y,x=np.mgrid[0:H,0:W];o*=(1-.5*np.clip(((x/W-.5)**2*1.5+(y/H-.5)**2*1.6),0,1))[...,None]
    rr=np.random.default_rng(9)
    for i in range(40 if cfg.get('cine') else 12):
        x=(rr.random()*1400+t*18*(1+rr.random())-cam*.8)%1300;y=(rr.random()*700-t*12*(1+rr.random()))%560;z=1+int(rr.random()*3);o[int(y):int(y)+z,int(x):int(x)+z]+=C(cfg['mote'])*.6
    return np.clip(o,0,255).astype(np.uint8)
VIO=['#0c0a18','#1e1a34','#332d54','#4b447a','#7a73ae','#c8c4ee'];RED=['#140708','#2c1214','#4c2220','#70362c','#a85c40','#f0b078']
CL=dict(grade='#c4c0d8',P=VIO,gr=('#0c0a18','#ffb04a'),mote='#cfc0ff')
CI=dict(grade='#7a84b0',blur=5,sh=[(760,70,-.55,'#8fa8ff',.42),(1010,50,-.55,'#8fa8ff',.3)],gl=[(1130,300,210,'#ff8a30',.55),(90,380,160,'#ff8a30',.38)],fog=('#3c3e7c',.72),L=('#8c88c8','#a8c0ff',1,.9),P=VIO,gr=('#07060f','#8fb0ff'),wet=1,cine=1,mote='#ffcf90')
OV=dict(grade='#a07868',blur=5,gl=[(640,400,300,'#ff6a1c',.6),(1200,330,200,'#ff9a30',.45)],fog=('#6a2a12',.75),L=('#c08878','#ffb060',1,.95),P=RED,gr=('#0c0405','#ff8a2c'),wet=.8,cine=1,mote='#ffb050')
if __name__=='__main__':
    a=sys.argv[1]
    if a=='v':
        i0,i1=map(int,sys.argv[2:4])
        for i in range(i0,i1):t=i/20;cv2.imwrite(f'f{i:03d}.png',scene(3,'bell',CI,t,t*150,hf=int(t*13)%8))
    else:[cv2.imwrite('e1.png',scene(4,'bell',CL)) if a=='1' else cv2.imwrite('e2.png',scene(3,'bell',CI)) if a=='2' else cv2.imwrite('e3.png',scene(2,'bell',CI)) if a=='3' else cv2.imwrite('e4.png',scene(3,'oven',OV))]
