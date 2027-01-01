# صورة عرض النمط النهائي داخل مشهد اللعبة. شبكة 853x480: وسط بين القديم والناعم
import cv2,numpy as np,paint,boss,small,side
from concurrent.futures import ProcessPoolExecutor as Pool
MOON='#8f9cf0'
def px(a,h,rim=None,colors=28,ink='#08050e',amb=(.86,.77,.92)):
    """تصغير، ألوان معدودة، حد داكن، وحافة ضوئية فقط إذا طُلبت"""
    ys,xs=np.where(a[...,3]>40);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];a=np.pad(a,((6,6),(6,6),(0,0)));w=round(a.shape[1]*h/a.shape[0]);al=a[...,3:]/255.
    m=cv2.resize(np.float32(a[...,:3]*al),(w,h),interpolation=cv2.INTER_AREA);A=cv2.resize(np.float32(al[...,0]),(w,h),interpolation=cv2.INTER_AREA);c=np.clip(m/np.maximum(A,.05)[...,None],0,255);s=A>.45
    L=cv2.cvtColor(np.float32(c/255),cv2.COLOR_RGB2LAB);D=L[s];cv2.setRNGSeed(3);_,lb,ce=cv2.kmeans(D,colors,None,(3,25,.4),2,cv2.KMEANS_PP_CENTERS);q=np.zeros_like(L);q[s]=ce[lb[:,0]];o=cv2.cvtColor(q,cv2.COLOR_LAB2RGB)*255;lum=o.max(-1,keepdims=True)/255;t=np.clip((lum-.8)*5,0,1);o=o*(np.array(amb)*(1-t)+t)  # ضوء المشهد البنفسجي، والمضيء يبقى مضيئًا
    p=np.pad(s,1);up,dn,lf,rt=p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:];e=s&~(up&dn&lf&rt);o[e]=paint.H(ink)*255
    if rim:
        r=s&(~up|~lf)&(up|lf|rt|dn)&dn;k=paint.H(rim)*255;o[r]=k
    return np.dstack([np.clip(o,0,255),s*255]).round().astype(np.uint8)
def put(bg,s,x,foot):
    H,W=s.shape[:2];y=foot-H;X0,Y0=max(0,x),max(0,y);S=s[Y0-y:,X0-x:];r=bg[Y0:Y0+S.shape[0],X0:X0+S.shape[1]];S=S[:r.shape[0],:r.shape[1]];r[:]=np.where(S[...,3:]>0,S[...,:3],r)
J=dict(h=(small.heroine,()),h2=(small.heroine,('hit',)),c=(small.crab,(0.,0)),c2=(small.crab,(.6,3,(-96,-54,-120,-50),(-128,-48,-12,2))),b=(small.bat,(-2,.85)),o=(side.owl,(-6,)),r=(side.ringer,()),r2=(side.ringer,('wind',)),g=(boss.ringing,()))
def go(k):return J[k][0](*J[k][1])
if __name__=='__main__':
    with Pool(4) as e:R=dict(zip(J,e.map(go,J)))
    sc=cv2.resize(cv2.cvtColor(cv2.imread('scene.png'),cv2.COLOR_BGR2RGB),(853,480),interpolation=cv2.INTER_AREA);a,b=sc.copy(),sc.copy();F=418
    h=px(R['h'],104,MOON,14);h2=px(R['h2'],98,MOON,14)
    put(a,h,26,F);put(a,px(R['c'],92),160,F);put(a,px(R['c2'],90,'#ff9a3c'),290,F);put(a,px(R['b'],104),330,230);put(a,px(R['o'],225),500,380)
    put(b,h2,14,F);put(b,px(R['r'],196),150,F);put(b,px(R['g'],330),455,F)
    cv2.imwrite('preview.png',cv2.cvtColor(cv2.resize(np.vstack([a,b]),(1706,1920),interpolation=cv2.INTER_NEAREST),cv2.COLOR_RGB2BGR))
