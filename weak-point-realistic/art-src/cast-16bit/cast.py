import cv2,numpy as np,comp,px
a=cv2.imread('c1.png').astype(np.float32)
bg=np.median(a[:60,:50].reshape(-1,3),0);d=np.abs(a-bg).max(-1)
def cut(x0,x1,y0,y1,key=(255,192,168),thr=26,fill=0):
    c=a[y0:y1,x0:x1];m=(d[y0:y1,x0:x1]>thr).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=8);M=s[1:,4].max();m=np.isin(l,[i for i in range(1,n) if s[i,4]>M*.9 or (s[i,4]>6 and not fill and thr==26 and s[i,4]<60 and 15<s[i,0]<50 and s[i,1]<60)]).astype(np.uint8)
    if fill:
        m=cv2.morphologyEx(np.pad(m,4),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5)))[4:-4,4:-4];f=np.pad(m,1);n,l,s,_=cv2.connectedComponentsWithStats(1-f);m=(l!=l[0,0])[1:-1,1:-1].astype(np.uint8)
    m=m>0
    p=np.clip((c[m]-38)*1.35+40,0,255).astype(np.float32);_,lb,ce=cv2.kmeans(p,14,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS)
    o=np.zeros((*m.shape,4),np.uint8);o[m,:3]=ce[lb.ravel()];o[m,3]=255
    q=np.pad(m,1);t=m&~q[:-2,1:-1];r=m&~q[1:-1,2:];k=np.array(key,np.float32);e=t|r;o[e,:3]=o[e,:3]*.35+k*.45;e=t&r;o[e,:3]=k*.9
    return o
CR,BT,MK=cut(0,67,55,100),cut(53,132,20,75),cut(126,198,0,100,thr=15,fill=1)
E=lambda s,p,c:[s.__setitem__((y,x),(*c[::-1],255)) for x,y in p]
E(MK,[(21,30),(24,30)],(255,176,60));E(BT,[(37,14),(41,14)],(255,70,60))
for n,s in(('cr',CR),('bt',BT),('mk',MK)):cv2.imwrite(f'new_{n}.png',s)
big=lambda s,f:cv2.resize(s,None,fx=f,fy=f,interpolation=0)
def scene(sc,bg='bell',cfg=comp.CI):
    b,_=comp.back(bg,0,0,cfg['blur'],cfg['grade'])
    for q in cfg.get('sh',()):b=comp.shaft(b,*q,0)
    for x,y,r,c,k in cfg['gl']:b=comp.glow(b,x,y,r,c,k)
    b=comp.fog(b,0,*cfg['fog']);F=np.zeros((360,640,4),np.uint8);gy=280;comp.grass(F,gy,10,*cfg['gr'])
    def P(s,x,y,fl=0):
        s=s[:,::-1] if fl else s;ys=np.where(s[...,3].any(1))[0];comp.put(F,(s,s.shape[1]//2,int(ys[-1])+1),x,y)
    P(MK,505,gy);P(CR,335,gy);P(BT,395,175);h=px.hero(24,2,(160,245,130) if sc else 0);P(h,120,gy);h=px.hero(3,2,(174,154,60) if sc else 0);P(h,235,215)
    comp.tiles(F,gy,0,cfg['P']);u=big(F,2);al=u[...,3:]>0;o=np.where(al,u[...,:3],b).astype(np.float32);br=cv2.GaussianBlur(np.clip(o-165,0,255),(0,0),16);o+=br*.7
    y,x=np.mgrid[0:720,0:1280];o*=(1-.45*np.clip((x/1280-.5)**2*1.5+(y/720-.5)**2*1.6,0,1))[...,None];return np.clip(o,0,255).astype(np.uint8)
T=lambda im,s:cv2.putText(im,s,(24,70),cv2.FONT_HERSHEY_SIMPLEX,2,(255,255,255),5,cv2.LINE_AA)
if __name__=='__main__':
    A,B=T(scene(0),'A'),T(scene(1,'oven',comp.OV),'B');cv2.imwrite('cast.png',np.vstack([A,B]))
    N=np.full((720,1400,3),(78,52,48),np.uint8)
    for s,x in((CR,40),(BT,430),(MK,930)):
        g=big(s,6);y=690-g.shape[0];t=N[y:690,x:x+g.shape[1]];g=g[:,:t.shape[1]];t[:]=np.where(g[...,3:]>0,g[...,:3],t)
    cv2.imwrite('foes.png',N)
