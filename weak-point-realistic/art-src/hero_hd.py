# البطل القديم بدقة عالية وحواف حادة: يزيل الهالة المغبشة ويبرز الطيات. التشغيل: python3 hero_hd.py <a_hero> <f_hero> <مجلد الناتج>
import cv2,numpy as np,sys,json
K=.4/.75;C=lambda h:[int(h[i:i+2],16) for i in(5,3,1)]
RAMP=np.array([C(x) for x in('#050508','#0b0b11','#14141c','#1e1e29','#2a2a37','#393948','#4b4b5d','#626277','#7e7e95')])
T=np.array([10,17,25,34,44,56,72,96])
def crisp(c,K,W,H):
    c=c.astype(np.float32);al=c[...,3];g=c[...,:3].mean(-1);sol=cv2.copyMakeBorder((al>215).astype(np.uint8),9,9,9,9,cv2.BORDER_CONSTANT)
    core=cv2.erode(sol,np.ones((3,3)))[9:-9,9:-9];ins=cv2.dilate(cv2.erode(sol,np.ones((9,9))),np.ones((3,3)))[9:-9,9:-9]
    A=lambda m:cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32),(0,0),.55),np.float32([[K,0,0],[0,K,0]]),(W,H),flags=cv2.INTER_LINEAR)
    a=A(core);m=a>.45;L=A(np.where((g>95)&(ins==0),60,g)*core)/np.maximum(a,.05);b=cv2.GaussianBlur(L,(0,0),2);L=((L-b)*1.7+b-20)*1.2+20
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);m&=np.isin(l,[j for j in range(n) if s[j,4]>7])
    o=np.zeros((H,W,4),np.uint8);o[...,:3]=RAMP[np.digitize(L,T)];hi=A((g>140)&(ins>0)&(core>0));p=np.pad(m,1);e=m&(~p[:-2,1:-1]|~p[1:-1,2:]);o[e,:3]=np.maximum(o[e,:3],C('#5d6b92'))
    o[hi>.34,:3]=C('#aebfe0');o[hi>.55,:3]=C('#f4f8ff');o[...,3]=m*255;o[~m]=0;return o
if __name__=='__main__':
    ah,fh,out=sys.argv[1:4];a=cv2.imread(ah,-1);f=cv2.imread(fh,-1);W,H=230,202;w=lambda n,i:cv2.imwrite(f'{out}/{n}.webp',i,[cv2.IMWRITE_WEBP_QUALITY,101])
    s=np.zeros((5*H,6*W,4),np.uint8)
    for i in range(27):y,x=i//6,i%6;s[y*H:y*H+H,x*W:x*W+W]=crisp(a[y*379:y*379+379,x*432:x*432+432],K,W,H)
    w('hero_run',s)
    FR=[[1410,0,409,338,198,330],[1030,0,378,375,158,367],[579,0,449,389,230,381],[0,509,412,338,196,330],[414,509,383,271,234,263],[0,0,301,507,180,499],[303,0,274,506,163,498],[799,509,571,270,204,262]];k=K*.665;w2,h2=204,182;s=np.zeros((h2*2,w2*4,4),np.uint8);R=[]
    for i,(u,v,cw,ch,ax,ay) in enumerate(FR):
        g=crisp(f[v:v+ch,u:u+cw],k,int(cw*k),int(ch*k));y,x=i//4,i%4
        if g.shape[1]>w2:raise SystemExit((i,g.shape))
        s[y*h2:y*h2+g.shape[0],x*w2:x*w2+g.shape[1]]=g;R.append([x*w2,y*h2,g.shape[1],g.shape[0],round(ax*k),round(ay*k)])
    w('hero_idle',s);json.dump(R,open(out+'/hero_idle.json','w'))
