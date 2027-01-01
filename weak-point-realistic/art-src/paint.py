# رسّام: كل جزء خط مغلق يُنفخ إلى حجم، ثم يُضاء ويُلوَّن حسب مادته. لا يقرأ أي صورة
import numpy as np,cv2,math
S=3
FLAT=True  # النمط البسيط: أربع درجات لكل مادة بلا خشونة ولا لمعان
rg=np.random.default_rng(7)
_n=rg.random((256,256)).astype(np.float32)
def noise(shape,sc,ox=0,oy=0,sx=1,sy=1):
    h,w=shape;X,Y=np.meshgrid((np.arange(w)/S+ox)*sx/sc,(np.arange(h)/S+oy)*sy/sc);return cv2.remap(_n,np.float32(X%255),np.float32(Y%255),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def fbm(shape,sc,ox=0,oy=0,**k):return sum(noise(shape,sc/2**i,ox+i*37,oy+i*19,**k)*a for i,a in enumerate((.5,.28,.15,.07)))
H=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.float32)/255
def mat(ramp,spec=.0,sp=20,rim='#6f7cff',ra=.35,grain=.12,gs=9,bump=.5,pat=None,pa=0,ink='#07050c',bands=9):
    return dict(ramp=np.array([H(c) for c in ramp.split()]),spec=spec,sp=sp,rim=H(rim),ra=ra,grain=grain*.15,gs=gs,bump=bump*.12,pat=None if pat is None else np.array([H(c) for c in pat.split()]),pa=pa,ink=H(ink),bands=bands)
BRONZE=mat('#150a12 #3a1a1c #6e3420 #a85c26 #d98f35 #f6c667 #fff0b8',.55,26,rim='#8a7bff',ra=.4,grain=.2,gs=14,bump=1.1,pat='#0c2026 #17444a #2f7d78 #66bfa8 #bdf0d2',pa=.4)
GOLD=mat('#2a1010 #6b3018 #b0651f #e6a437 #ffd970 #fff6c8',.8,30,grain=.08,bump=.3)
IRON=mat('#07070d #171822 #2c2f3f #4b5066 #7b83a0 #b9c3dc',.5,22,rim='#ff9a4a',ra=.3,grain=.25,gs=7,bump=1)
WOOD=mat('#120809 #2b1514 #4d2a1e #77462a #a46c3c #cf9a5c',.1,10,grain=.25,gs=5,bump=.9)
STONE=mat('#0d0c18 #201f33 #3a3a55 #5b5e7c #868cab #bcc4da',.05,10,grain=.3,gs=8,bump=1.5)
BLACK=mat('#020206 #07070e #0e0f1a #191b2b #2b2f48 #4b5378',.0,10,rim='#b8ccff',ra=.55,grain=.1,gs=6,bump=.4,ink='#000002',bands=7)
ROBE=mat('#0a0409 #1f0a16 #3e1120 #66202a #93382f #c2603d',.0,10,rim='#7d76ff',ra=.4,grain=.2,gs=5,bump=.6)
BONE=mat('#2a1a1c #5c4238 #94755a #c7ab82 #ecdab0 #fff8e0',.2,20,grain=.15,gs=6,bump=.7)
ROPE=mat('#1c0f0c #3f2617 #6e4826 #a3743f #d1a565 #f0d79c',.0,10,grain=.2,gs=3,bump=.8)
CHITIN=mat('#0d0614 #2a0d2b #571a3c #8f2c42 #cf5344 #ff9a62 #ffe0a8',.45,24,rim='#67d6ff',ra=.45,grain=.2,gs=7,bump=.8)
SKIN=mat('#0c0814 #201530 #3b2450 #5d3a72 #8a5a96 #bf8fbd',.1,16,rim='#ffb45a',ra=.5,grain=.15,gs=6,bump=.5)
LEATH=mat('#0d0610 #2a0f20 #55202c #8a3a30 #c0643a #eb9c55',.05,12,rim='#8f8aff',ra=.4,grain=.2,gs=9,bump=.7)
STEEL=mat('#0a0c16 #20263a #46506c #808cac #c3cfe6 #ffffff',.8,30,grain=.1,bump=.3)
def spl(P,closed=True,n=12):
    """نقطة ثالثة =0 تعني زاوية حادة"""
    Q=[(p[0],p[1],p[2] if len(p)>2 else 1) for p in P];N=len(Q);out=[];R=range(N if closed else N-1)
    at=lambda i:Q[i%N] if closed else Q[max(0,min(N-1,i))]
    for i in R:
        a,b,c,d=at(i-1),at(i),at(i+1),at(i+2)
        for j in range(n):
            t=j/n;t2,t3=t*t,t*t*t;m=[]
            for k in(0,1):
                u=(c[k]-a[k])*.5*b[2];v=(d[k]-b[k])*.5*c[2];m.append((2*t3-3*t2+1)*b[k]+(t3-2*t2+t)*u+(-2*t3+3*t2)*c[k]+(t3-t2)*v)
            out.append(m)
    if not closed:out.append(Q[-1][:2])
    return np.array(out,np.float32)
class Cv:
    def __init__(s,w,h):s.w,s.h=w,h;s.c=np.zeros((h*S,w*S,3),np.float32);s.al=np.zeros((h*S,w*S),np.float32);s.M=[np.eye(3)]
    def push(s,x=0,y=0,a=0,k=1,ky=None):
        r=math.radians(a);ky=k if ky is None else ky;m=np.array([[math.cos(r)*k,-math.sin(r)*ky,x],[math.sin(r)*k,math.cos(r)*ky,y],[0,0,1]]);s.M.append(s.M[-1]@m);return s
    def pop(s):s.M.pop()
    def __enter__(s):return s
    def __exit__(s,*a):s.pop()
    def tr(s,P):P=np.asarray(P,np.float64)[:,:2];return (np.c_[P,np.ones(len(P))]@s.M[-1].T)[:,:2]*S
    def part(s,P,m,R=None,bulge=1,cut=(),sh=.55,edge=1.5,lum=0,raw=False,flat=0,clip=None):
        pts=s.tr(P if raw else spl(P));x0,y0=np.floor(pts.min(0)).astype(int)-4*S;x1,y1=np.ceil(pts.max(0)).astype(int)+4*S
        x0,y0=max(0,x0),max(0,y0);x1,y1=min(s.w*S,x1),min(s.h*S,y1)
        if x1-x0<3 or y1-y0<3:return
        shp=(y1-y0,x1-x0);k=np.zeros(shp,np.uint8);cv2.fillPoly(k,[np.round((pts-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);a=k.astype(np.float32)/255
        d=cv2.distanceTransform((k>127).astype(np.uint8),cv2.DIST_L2,5);R=(R*S*abs(s.M[-1][0,0]**2+s.M[-1][1,0]**2)**.5) if R else max(2.,d.max()*.95);r=np.clip(d/R,0,1)
        Z=R*np.sqrt(np.clip(1-(1-r)**2,0,1))*bulge;Z=cv2.GaussianBlur(Z,(0,0),max(S*.5,R*.08));ox,oy=x0/S,y0/S
        g=np.full(shp,.5,np.float32) if FLAT else fbm(shp,m['gs'],ox,oy);Z=Z+(g-.5)*m['bump']*S*2
        for c in cut:
            q,w,dep=c[:3];cl=len(c)>3 and c[3];L=s.tr(spl(q,cl));t=np.zeros(shp,np.float32);sc=abs(s.M[-1][0,0]**2+s.M[-1][1,0]**2)**.5
            cv2.polylines(t,[np.round((L-[x0,y0])*16).astype(np.int32)],bool(cl),1.,max(1,round(w*S*sc)),cv2.LINE_AA,4);t=cv2.GaussianBlur(t,(0,0),max(.6,w*S*sc*.3));Z=Z+t*dep*S*sc
        Z=np.float32(Z);gx=cv2.Sobel(Z,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(Z,cv2.CV_32F,0,1,ksize=3)/8;n=np.stack([-gx,-gy,np.ones_like(Z)],-1);n=np.float32(n/np.linalg.norm(n,axis=-1,keepdims=True))
        dot=lambda v:n@(np.array(v,np.float32)/np.linalg.norm(v));dif=np.clip(dot((-.5,-.72,.62)),0,1);rim=np.clip(dot((.92,.1,.12)),0,1)**2.2;sp=np.clip(dot((-.3,-.5,.95)),0,1)**m['sp']
        yy=(np.arange(shp[0])/shp[0])[:,None];lu=.08+.8*dif**1.15-.14*yy+lum+(g-.5)*m['grain']*2+.07*np.clip(dot((0,1,.2)),0,1)
        b=m['bands'];lu=np.round((lu-.1)*5)/5;lu=np.clip(lu,0,1)
        if FLAT:lu=np.select([dif+lum>.86,dif+lum>.6,dif+lum>.3],[.76,.56,.38],.2)+.5*lum;lu=np.clip(lu,0,1);rim=rim*0;sp=sp*0
        def ramp(T,v):i=v*(len(T)-1);j=np.minimum(i.astype(int),len(T)-2);f=(i-j)[...,None];return T[j]*(1-f)+T[j+1]*f
        c=ramp(m['ramp'],lu)
        if m['pat'] is not None and not FLAT:
            pn=fbm(shp,26,ox+9,oy+40)+.22*yy-.25*dif+.1*g;q=np.clip((pn-(1.02-m['pa']))*9,0,1)[...,None]*.85;c=c*(1-q)+ramp(m['pat'],lu)*q
        c=c+m['rim']*((rim>.45)*m['ra']*.55)[...,None]+((sp>.75)*m['spec']*.25)[...,None]*np.array([1,.93,.8])
        e=np.clip(1-(d/S-.2)/edge,0,1)[...,None] if edge else 0;c=c*(1-e*.92)+m['ink']*e*.92
        if clip is not None:a=a*s.al[y0:y1,x0:x1]
        if sh:
            t=np.zeros_like(s.al);t[y0:y1,x0:x1]=a;p=8*S;X0,Y0,X1,Y1=max(0,x0-p),max(0,y0-p),min(s.w*S,x1+p*2),min(s.h*S,y1+p*2);z=t[Y0:Y1,X0:X1];z=cv2.warpAffine(z,np.float32([[1,0,2.5*S],[0,1,4*S]]),(z.shape[1],z.shape[0]));z=cv2.GaussianBlur(z,(0,0),2.6*S);s.c[Y0:Y1,X0:X1]*=(1-z*sh)[...,None]
        A=a[...,None];s.c[y0:y1,x0:x1]=s.c[y0:y1,x0:x1]*(1-A)+np.clip(c,0,1)*A;s.al[y0:y1,x0:x1]=s.al[y0:y1,x0:x1]*(1-a)+a
    def fill(s,P,col,a=1,raw=False,blur=0,add=False,closed=True,w=0):
        pts=np.round(s.tr(P if raw else spl(P,closed))*16).astype(np.int32);t=np.zeros(s.al.shape,np.float32)
        if w:cv2.polylines(t,[pts],closed,1.,max(1,round(w*S*abs(s.M[-1][0,0]**2+s.M[-1][1,0]**2)**.5)),cv2.LINE_AA,4)
        else:
            k=np.zeros(s.al.shape,np.uint8);cv2.fillPoly(k,[pts],255,cv2.LINE_AA,4);t=np.float32(k/255.)
        if blur:t=cv2.GaussianBlur(np.float32(t),(0,0),blur*S)
        t=np.float32(t)*a;c=H(col)
        if add:s.c+=t[...,None]*c;s.al=np.maximum(s.al,np.clip(t*.9,0,1))
        else:s.c=s.c*(1-t[...,None])+c*t[...,None];s.al=s.al*(1-t)+t
    def glow(s,x,y,r,col,a=.6):
        (X,Y),=s.tr([(x,y)])
        yy,xx=np.mgrid[0:s.h*S,0:s.w*S].astype(np.float32);r*=S;g=np.exp(-((xx-X)**2+(yy-Y)**2)/(r*r*.35))*a;s.c+=g[...,None]*H(col);s.al=np.maximum(s.al,np.clip(g*.8,0,1))
    def out(s,ol=2):
        # حد خارجي داكن ثم تصغير
        if ol:
            k=cv2.dilate((s.al>.6).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*ol*S+1,)*2)).astype(np.float32);k=cv2.GaussianBlur(k,(0,0),S*.5);s.c=s.c+H('#05030a')*(np.clip(k-s.al,0,1))[...,None]*0+0;A=np.maximum(s.al,k)
        else:A=s.al
        c=cv2.resize(np.float32(np.clip(s.c,0,1)),(s.w,s.h),interpolation=cv2.INTER_AREA);A=cv2.resize(np.float32(np.clip(A,0,1)),(s.w,s.h),interpolation=cv2.INTER_AREA)
        o=np.clip(c/np.maximum(A,.02)[...,None],0,1);return np.dstack([o*255,A*255]).round().astype(np.uint8)
# ---- أشكال مشتركة
def limb(J,W):
    """مفاصل وعرض عند كل مفصل"""
    J=np.array(J,float);L=[];Rr=[]
    for i in range(len(J)):
        a=J[max(0,i-1)];b=J[min(len(J)-1,i+1)];t=(b-a)/max(1e-6,np.linalg.norm(b-a));n=np.array([-t[1],t[0]]);L.append(tuple(J[i]+n*W[i]/2));Rr.append(tuple(J[i]-n*W[i]/2))
    t=(J[-1]-J[-2]);t/=np.linalg.norm(t);e=tuple(J[-1]+t*W[-1]*.45);t=(J[0]-J[1]);t/=np.linalg.norm(t);s=tuple(J[0]+t*W[0]*.45);return [s]+L+[e]+Rr[::-1]
def ell(x,y,rx,ry,n=16):return[(x+math.cos(i/n*2*math.pi)*rx,y+math.sin(i/n*2*math.pi)*ry) for i in range(n)]
def rrect(x,y,w,h,r=4):return[(x+r,y,1),(x+w-r,y,1),(x+w,y+r,1),(x+w,y+h-r,1),(x+w-r,y+h,1),(x+r,y+h,1),(x,y+h-r,1),(x,y+r,1)]
def chain(c,a,b,sag=0,w=11,m=IRON):
    L=math.hypot(b[0]-a[0],b[1]-a[1])+abs(sag)*.6;n=max(2,round(L/(w*1.15)));P=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n+math.sin(i/n*math.pi)*sag) for i in range(n+1)]
    for i in range(n):
        (x,y),(X,Y)=P[i],P[i+1];an=math.degrees(math.atan2(Y-y,X-x))
        with c.push((x+X)/2,(y+Y)/2,an):
            l=w*.95
            if i%2:c.part(rrect(-l*.85,-w*.18,l*1.7,w*.36,w*.16),m,sh=.3,edge=1)
            else:
                c.part(ell(0,0,l,w*.52),m,sh=.4,edge=1);c.fill(ell(0,0,l*.48,w*.17),'#08060c',.95)
def rope(c,P,w,m=ROPE):
    L=spl(P,False,20);c.part(limb(L[::6] if len(L)>18 else L,[w]*len(L[::6] if len(L)>18 else L)),m,cut=[([(L[i][0]-w*.5,L[i][1]-w*.35),(L[i][0]+w*.5,L[i][1]+w*.35)],w*.22,-2.2) for i in range(0,len(L),max(1,int(w*.22)))],edge=1.2)
def bell(c,w,h,m=BRONZE,crown=True,mouth=.24,inner='#120509',clap=True,bands=True,extra=()):
    """جرس: القمة عند (0,0)، الحافة عند y=h، w نصف عرض الحافة"""
    if crown:
        for s in(-1,1):c.part(limb([(s*w*.1,h*.02),(s*w*.24,-h*.07),(s*w*.16,-h*.17),(0,-h*.2)],[w*.13,w*.12,w*.12,w*.13]),m,sh=.3)
        c.part(ell(0,-h*.19,w*.13,h*.055),m)
    ry=w*mouth;prof=[(0,-h*.03),(w*.34,0),(w*.53,h*.1),(w*.6,h*.3),(w*.65,h*.52),(w*.77,h*.73),(w*.94,h*.88),(w,h*.97)];low=[(w*math.cos(t),h*.985+ry*math.sin(t)) for t in np.linspace(.12,math.pi-.12,9)]
    P=prof+low+[(-x,y) for x,y in prof[:0:-1]]
    arc=lambda y,x,k=1:[(x*math.sin(t),y+ry*k*math.cos(t)) for t in np.linspace(-1.5,1.5,13)]
    cut=[]
    if bands:cut=[(arc(h*.1,w*.5,.6),w*.035,3),(arc(h*.15,w*.53,.65),w*.02,-3),(arc(h*.55,w*.67,.8),w*.03,3.2),(arc(h*.6,w*.69,.82),w*.018,-3),(arc(h*.8,w*.86,.9),w*.035,3.5),(arc(h*.85,w*.91,.95),w*.018,-3)]
    c.part(P,m,cut=cut+list(extra),bulge=.95)
def mouthof(c,w,h,mouth=.24,glowc=None,clap=True):
    ry=w*mouth;c.fill(ell(0,h*.985,w*.9,ry*.8),'#0b0308');
    if glowc:c.fill(ell(0,h*1.02,w*.62,ry*.5),glowc,.75,blur=w*.05)
