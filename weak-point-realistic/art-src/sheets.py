# صفحات الرسوم النهائية للعبة: شبكة 640x360، ألوان معدودة، حد داكن، وحافة دافئة فقط قبل الضربة
import cv2,numpy as np,json,sys,math,paint,hero,small,side,ringer3 as r3
from concurrent.futures import ProcessPoolExecutor as Pool
MOON,WARM='#8f9cf0','#ffa63c'
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
def shrink(a,k):
    h,w=a.shape[:2];al=a[...,3:]/255.;sz=(round(w*k),round(h*k));m=cv2.resize(np.float32(a[...,:3]*al),sz,interpolation=cv2.INTER_AREA);A=cv2.resize(np.float32(al[...,0]),sz,interpolation=cv2.INTER_AREA)
    return np.clip(m/np.maximum(A,.05)[...,None],0,255),A>.46
def sheet(name,frames,k,n,anchor,rims=(),cols=8,amb=(.9,.82,.95),mark=False):
    R=[shrink(f,k) for f in frames];L=[cv2.cvtColor(np.float32(c/255),cv2.COLOR_RGB2LAB) for c,_ in R];D=np.concatenate([l[s] for l,(_,s) in zip(L,R)]);P=D[np.random.default_rng(1).choice(len(D),min(len(D),40000),False)]
    cv2.setRNGSeed(3);_,_,ce=cv2.kmeans(P,n,None,(3,30,.3),2,cv2.KMEANS_PP_CENTERS);out=[]
    for i,(c,s) in enumerate(R):
        l=L[i][s];q=np.argmin(((l[:,None]-ce[None])**2).sum(-1),1) if len(l)<60000 else None;o=np.zeros_like(c);t=np.zeros_like(c);t[s]=ce[q];o=cv2.cvtColor(t,cv2.COLOR_LAB2RGB)*255;lum=o.max(-1,keepdims=True)/255;u=np.clip((lum-.8)*5,0,1);o=o*(np.array(amb)*(1-u)+u)
        p=np.pad(s,1);up,dn,lf,rt=p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:];e=s&~(up&dn&lf&rt);o[e]=paint.H('#08050e')*255
        if mark:
            r,g,b=c[...,0],c[...,1],c[...,2];M=s&(g<.45*np.minimum(r,b))&(np.maximum(r,b)>20);lv=np.select([r>150,r>100,r>62],[235,175,115],65);o[M]=np.stack([lv,lv*0,lv],-1)[M];T=s&(r<.72*np.minimum(g,b))&(g>70);o[T]=(0,255,255)
        else:M=T=s&False
        rim=rims[i] if i<len(rims) else None
        if rim:
            z=s&(~up|~lf)&(up|lf|rt|dn)&dn&~M&~T;o[z]=paint.H(rim)*255
        out.append(np.dstack([np.clip(o,0,255),s*255]).round().astype(np.uint8))
    A=np.stack(out);ys=np.where(A[...,3].any((0,2)))[0];xs=np.where(A[...,3].any((0,1)))[0];A=A[:,ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];N,h,w=A.shape[:3];cols=min(cols,N);rows=-(-N//cols);S=np.zeros((rows*h,cols*w,4),np.uint8)
    for i in range(N):S[i//cols*h:(i//cols+1)*h,i%cols*w:(i%cols+1)*w]=A[i]
    cv2.imwrite(f'{OUT}/{name}.png',cv2.cvtColor(S,cv2.COLOR_RGBA2BGRA));cv2.imwrite(f'{OUT}/{name}.webp',cv2.cvtColor(S,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,101])
    return name,dict(w=w,h=h,ax=round(anchor[0]*k)-int(xs[0]),ay=round(anchor[1]*k)-int(ys[0]),c=cols,n=N)
pi=math.pi;WIND=((-118,-72,-128,-118),(-130,-136,74,44));HIT=((-96,-54,-120,-50),(-128,-48,-12,2))
CR=[(i*pi/2,3*(i%2)) for i in range(4)]+[(.3,8)+WIND,(.6,3)+HIT]+[(.3,26,(-84,-34,-96,-20),(-98,-22,8,6))]
BT=[(-24,1.1,-5),(-2,.85,0),(30,.85,5),(6,.7,1),(-38,1.15,-6,-26,3),(14,1,4,26,13)]
OW=[(-36,-8),(-20,-4),(2,2),(20,8),(4,4),(-18,-2),(-46,-10,2),(-58,0,2,.8),(40,10,1,.72),(52,16,0,.5)]
RG=[((-132,-96,10),None,10,0,16)]+[((-132,-118+3*(i%2),14),i*pi/2,-5*(i%2),1,0) for i in range(4)]+[((-60,-330,-20),None,8,2,10),((-20,-392,40),None,2,2,0),((-150,-70,-16),None,10,2,18),((-136,-90,4),None,14,1,18)]
def job(a):f,x=a;return dict(h=hero.frame,c=small.crab,b=small.bat,o=side.owl,r=side.ringer,B=r3.body,P=r3.part,O=r3.old,k=small.crab,G=hero.giant)[f](*x)
if __name__=='__main__':
    want=sys.argv[2] if len(sys.argv)>2 else 'hcborBPOkG'
    J=dict(h=[(i,) for i in range(35)],c=CR,b=BT,o=OW,r=RG,B=[(f,e,t) for f in range(3) for e in range(3) for t in(-9,0,9)],P=[(i,) for i in range(r3.NP)],O=[(t,) for t in(-24,0,20)],k=CR,G=[()])
    with Pool(4) as e:
        fl=[(k,x) for k in J if k in want for x in J[k]];im=list(e.map(job,fl,chunksize=1))
    g=lambda k:[i for i,(q,_) in zip(im,fl) if q==k];W=WARM;m=[]
    if 'h' in want:m.append(sheet('hero',g('h'),.235,14,(hero.AX,hero.AY),[MOON]*35,7,(1,1,1),True));q=m[-1][1];q['neck']=[[round((a-hero.AX)*.235),round((b-hero.AY)*.235)] for a,b in map(hero.neck,range(35))]
    if 'c' in want:m.append(sheet('crab',g('c'),.176,20,(226,356),[None]*4+[W,W],7))
    if 'b' in want:m.append(sheet('bat',g('b'),.155,20,(230,330),[None]*4+[W],6))
    if 'o' in want:m.append(sheet('owl',g('o'),.34,20,(320,402),[None]*6+[W,W],5))
    if 'r' in want:m.append(sheet('ringer',g('r'),.36,22,(440,690),[None]*5+[W,W],5))
    if 'B' in want:
        B=g('B')
        for f,k in enumerate((.285,.3,.36)):m.append(sheet(f'ring{f+1}',B[f*9:f*9+9],k,26,r3.C0,(),9))
    if 'P' in want:m.append(sheet('rparts',g('P'),.3,20,(120,120),(),7))
    if 'O' in want:m.append(sheet('oldbell',g('O'),.36,18,(280,430),(),3,(.72,.7,.86)))
    if 'k' in want:m.append(sheet('crabk',g('k'),.34,24,(226,356),[None]*4+[W,W],7))
    if 'G' in want:m.append(sheet('giant',g('G'),.46,12,(130,800),(),1,(1,1,1),True))
    try:o=json.load(open(f'{OUT}/sheets.json'))
    except Exception:o={}
    o.update(dict(m));json.dump(o,open(f'{OUT}/sheets.json','w'));print(o)

    # صور القوائم: الزعيم كاملاً والبطل
    R=lambda n:cv2.imread(f'{OUT}/{n}.png',-1)
    def cell(n,i):q=o[n];x,y=i%q['c']*q['w'],i//q['c']*q['h'];return R(n)[y:y+q['h'],x:x+q['w']],q['ax'],q['ay']
    for f in range(3):
        k=(1,1.05,1.26)[f];T=np.zeros((420,380,4),np.uint8);cx,cy=190,250
        def put(n,i,x,y):
            a,ax,ay=cell(n,i);x,y=int(round(x-ax)),int(round(y-ay));t=T[y:y+a.shape[0],x:x+a.shape[1]];t[:]=np.where(a[...,3:]>0,a,t)
        if f<2:put('rparts',2,cx-22,cy+54);put('rparts',2,cx+24,cy+54)
        for s,d in((1,round(58*k**1.9)),(-1,round(46*k**1.9))):
            for j in range(0,d-14,6):put('rparts',3+(j//6)%2,cx+s*(68+j*.06)*k,cy-44*k+j)
        put('rparts',1,cx+74*k,cy+20*k);put(f'ring{f+1}',1,cx,cy);put('rparts',0,cx-74*k,cy+12*k)
        ys,xs=np.where(T[...,3]>0);cv2.imwrite(f'{OUT}/bell{f+1}.webp',T[ys.min():ys.max()+1,xs.min():xs.max()+1],[cv2.IMWRITE_WEBP_QUALITY,101]);print(f,xs.max()-xs.min()+1,ys.max()-ys.min()+1)
    a=cell('hero',27)[0].copy();r,g_,b=(a[...,i].astype(int) for i in(2,1,0));M=(r>50)&(g_<20)&(b>50);C=(g_==255)&(r==0)&(b==255);a[M]=(a[M]*.24).astype(np.uint8)|np.array([0,8,0,255],np.uint8);a[...,3]=np.where(M,255,a[...,3]);a[C]=(255,222,205,255);ys,xs=np.where(a[...,3]>0);cv2.imwrite(f'{OUT}/heroui.webp',a[ys.min():ys.max()+1,xs.min():xs.max()+1],[cv2.IMWRITE_WEBP_QUALITY,101])
