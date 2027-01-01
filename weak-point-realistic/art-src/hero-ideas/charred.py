import sys,cv2,numpy as np;sys.path.insert(0,'/home/user/Murtaza-64bit/weak-point-realistic/art-src')
import comp
f=cv2.imread('old_f_hero.webp',-1);C=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32)
def char(box,lv,K=.62,crown=None,seed=5,cut=None):
    u,v,cw,ch=box;c=f[v:v+ch,u:u+cw].astype(np.float32);P=40;c=cv2.copyMakeBorder(c,P,6,6,6,cv2.BORDER_CONSTANT);al=c[...,3];g=c[...,:3].mean(-1)
    so=(al>215).astype(np.uint8);core=cv2.erode(so,np.ones((3,3)));ins=cv2.dilate(cv2.erode(so,np.ones((9,9))),np.ones((3,3)));H,W=core.shape;R=np.random.default_rng(seed);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    br=((g>140)&(ins>0)&(core>0));g=np.where((g>95)&((ins==0)|br),45,g)
    if crown:
        # تاج محترق ملتحم بالرأس: خمسة أسنان غير متساوية، واحد مكسور
        x0,y0,w,rot=crown;m=np.zeros((H,W),np.uint8);hs=[20,31,12,35,23]
        for i,h in enumerate(hs):
            cx=x0+(i-2)*w/5;p=np.array([[cx-w/9.5,8],[cx-w/16,-h*.55],[cx+(3 if i!=2 else -4),-h],[cx+w/14,-h*.5],[cx+w/9.5,8]],np.float32);p[:,0]-=x0;t=np.deg2rad(rot);q=np.stack([p[:,0]*np.cos(t)-p[:,1]*np.sin(t)+x0,p[:,0]*np.sin(t)+p[:,1]*np.cos(t)+y0+abs(i-2)**2*1.5],1);cv2.fillPoly(m,[q.astype(np.int32)],1)
        band=np.array([[x0-w/2,y0+12],[x0-w/2+2,y0+1],[x0,y0-4],[x0+w/2-2,y0+1],[x0+w/2,y0+12],[x0,y0+7]],np.int32);cv2.fillPoly(m,[band],1);new=(m>0);g=np.where(new,30+12*np.sin(xx*.9)+np.clip((y0-yy)*.5,0,14),g);core=core|m;ins=ins|m;br&=~new
    # تآكل الأطراف بالحرق
    n=cv2.GaussianBlur(R.random((H,W)).astype(np.float32),(0,0),2.2);n=(n-n.mean())/n.std();ed=cv2.distanceTransform(core,cv2.DIST_L2,5);face=(br|(cv2.GaussianBlur(br.astype(np.float32),(0,0),9)>.02));core=np.where((ed<7)&(n>1.05)&~face&(yy>P+14),0,core).astype(np.uint8)
    # تشققات: حدود خلايا عشوائية مشوّهة
    N=150;pt=np.stack([R.random(N)*W,R.random(N)*H],1).astype(np.float32);wx=cv2.GaussianBlur(R.random((H,W)).astype(np.float32)-.5,(0,0),5)*70;wy=cv2.GaussianBlur(R.random((H,W)).astype(np.float32)-.5,(0,0),5)*70
    d=np.sqrt((xx[...,None]+wx[...,None]-pt[:,0])**2+(yy[...,None]+wy[...,None]-pt[:,1])**2);ix=d.argmin(-1);s=np.partition(d,1,-1);e=s[...,1]-s[...,0];gy_,gx_=np.gradient(e);e=e/np.maximum(np.hypot(gx_,gy_),.55)*1.3;tone=R.random(N)[ix]
    lines=(e<2.1);big=(e<1.7+.9*lv);g=g*(.72+.5*tone);k=K;w2,h2=int(W*k),int(H*k);A=lambda m:cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),.5),(w2,h2),interpolation=cv2.INTER_LINEAR)
    a=A(core);m=a>.45;L=A(g*core)/np.maximum(a,.05);b=cv2.GaussianBlur(L,(0,0),2);L=((L-b)*1.8+b-20)*1.25+20
    RAMP=np.array([C(x) for x in('#050404','#0b0909','#131011','#1c1819','#272223','#342e2e','#453d3c','#5b504d','#776a64')]);o=np.zeros((h2,w2,4),np.uint8);o[...,:3]=RAMP[np.digitize(L,[9,15,22,31,42,54,70,92])]
    ln=A(lines)>.42;o[ln,:3]=C('#020202');p=np.pad(ln,1);hl=(p[:-2,1:-1])&~ln&m;o[hl,:3]=np.minimum(o[hl,:3]*1.5+14,120)
    cy,cx=(P+ch*.50),(W*.47) if cut is None else cut;r=np.sqrt((xx-cx)**2+(yy-cy)**2);rad=[36,88,190][round(lv*2)];heat=A(np.clip([1.25,1.05,1.0][round(lv*2)]-r/rad,0,1)*(big if lv else lines))
    for t,cc in((.18,'#5a140a'),(.34,'#a92f0e'),(.52,'#ee6a1c'),(.74,'#ffc65a')):o[(heat>t)&m,:3]=C(cc)
    ey=A(br&(yy<P+ch*.42)&face)>.4;bl=A(br&~(yy<P+ch*.42))>.4;o[bl,:3]=C(['#3a3230','#a92f0e','#ffa03a'][round(lv*2)]);o[ey,:3]=C(['#b8704a','#ff9a3c','#ffe3a0'][round(lv*2)])
    p=np.pad(m,1);e2=m&(~p[:-2,1:-1]|~p[1:-1,2:]);o[e2&~(heat>.18),:3]=np.maximum(o[e2&~(heat>.18),:3],C('#6d6a80'));o[...,3]=m*255;o[~m]=0;return o,heat*m
if __name__=='__main__':
    B=(414-414+0,509,412,338);b,_=comp.back('bell',0,0,7,'#6a7098');b=comp.fog(b,0,'#2c2e58',.5);px=2;F=np.zeros((360,641,4),np.uint8);H2=np.zeros((360,641),np.float32);gy=300;X=[0,205,408];comp.tiles(F,gy,0,comp.CI['P'])
    for i,lv in enumerate((0,.5,1)):
        o,h=char(B,lv,crown=(222,48,84,6) if len(sys.argv)<2 else None);ys=np.where(o[...,3].any(1))[0][-1];y=gy-ys;t=F[y:y+o.shape[0],X[i]:X[i]+o.shape[1]];o=o[:t.shape[0],:t.shape[1]];t[:]=np.where(o[...,3:]>0,o,t);H2[y:y+o.shape[0],X[i]:X[i]+o.shape[1]]=h[:o.shape[0],:o.shape[1]]
    u=cv2.resize(F,None,fx=2,fy=2,interpolation=0)[:720,:1280];hh=cv2.GaussianBlur(cv2.resize(H2,None,fx=2,fy=2)[:720,:1280],(0,0),22)[...,None];o=np.where(u[...,3:]>0,u[...,:3],b).astype(np.float32)+hh*C('#ff7a20')*1.1
    R=np.random.default_rng(3)
    for i in range(120):
        k=i%3;x=int(X[k]*2+110+R.normal()*80+ -60*R.random());y=int(R.random()*420+130);z=2;o[y:y+z,x:x+z]=C('#3a3438' if R.random()>k*.33 else '#ff8a2c')
    cv2.imwrite('char.png',np.clip(o,0,255).astype(np.uint8))
