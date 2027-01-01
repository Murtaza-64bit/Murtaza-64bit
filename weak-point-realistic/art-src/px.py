import boss,small,paint,cv2,numpy as np
PAL=[v for k,v in vars(paint).items() if isinstance(v,dict) and 'ramp' in v]
def pal(ns,extra):
    P=[c for n in ns for c in getattr(paint,n)['ramp']]+[paint.H(e) for e in extra];return np.array(P,np.float32)
def px(a,h,P,rim):
    w=round(a.shape[1]*h/a.shape[0]);al=a[...,3:]/255.;m=cv2.resize(np.float32(a[...,:3]/255.*al),(w,h),interpolation=cv2.INTER_AREA);A=cv2.resize(np.float32(al[...,0]),(w,h),interpolation=cv2.INTER_AREA)
    c=m/np.maximum(A,.05)[...,None];lab=lambda x:cv2.cvtColor(np.float32(x),cv2.COLOR_RGB2LAB);L=lab(c[None].reshape(1,-1,3))[0];Q=lab(P[None])[0];k=((L[:,None]-Q[None])**2).sum(-1).argmin(1);o=P[k].reshape(h,w,3);s=A>.5
    # حد أسود داخلي، وحافة مضيئة بمربع واحد من الأعلى واليسار
    up=s&~np.roll(s,1,0)|s&~np.roll(s,1,1);o[up]=paint.H(rim)
    e=s&(~np.roll(s,-1,0)|~np.roll(s,-1,1));o[e]=paint.H('#05030a')
    return np.dstack([o*255,s*255]).round().astype(np.uint8)
if __name__=='__main__':
    B=px(boss.ringing(),270,pal(['BRONZE','IRON','WOOD','STONE','BONE'],['#0c2026','#17444a','#2f7d78','#66bfa8','#1c0407','#8f1f0c','#ff7a1c','#ffe08a','#ffb020']),'#8a5a5c')
    hp=pal(['BLACK'],['#ffffff','#9fb4ff'])
    h1=px(small.heroine(),96,hp,'#8fa0e0');h2=px(small.heroine('hit'),96,hp,'#8fa0e0')
    bg=cv2.cvtColor(cv2.imread('scene.png'),cv2.COLOR_BGR2RGB);bg=cv2.resize(bg,(640,360),interpolation=cv2.INTER_AREA)
    def put(s,x,foot):
        ys=np.where(s[...,3].any(1))[0].max();y=foot-ys;H,W=s.shape[:2];y0=max(0,y);S=s[y0-y:];r=bg[y0:y0+S.shape[0],x:x+W];S=S[:r.shape[0],:r.shape[1]];k=S[...,3:]>0;r[:]=np.where(k,S[...,:3],r)
    put(B,345,312);put(h2,175,314);put(h1,30,314)
    cv2.imwrite('show.png',cv2.cvtColor(cv2.resize(bg,(1920,1080),interpolation=cv2.INTER_NEAREST),cv2.COLOR_RGB2BGR))
