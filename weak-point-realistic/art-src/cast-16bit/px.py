import cv2,numpy as np
S=cv2.imread('old_a_hero.webp',-1)
RED=['#2a0c14','#5c1626','#96263a','#d2485a'];C=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.uint8)
RAMP=[C(x) for x in('#07070c','#101018','#1b1b26','#2a2a38','#3f3f52','#5e5e76')]
def hero(i,px,scarf=0,rimc='#9db4ff'):
    c=S[i//6*379:i//6*379+379,i%6*432:i%6*432+432].astype(np.float32);al=c[...,3];g=c[...,:3].mean(-1)
    sol=(al>200).astype(np.uint8);core=cv2.erode(sol,np.ones((3,3)))  # نزيل الهالة البيضاء
    k=.4/px;w,h=round(432*k),round(379*k);R=lambda m:cv2.resize(m.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
    a=R(core);m=a>.36;L=R(g*core)/np.maximum(a,.05);bl=cv2.GaussianBlur(L,(0,0),2.2);L=(L-bl)*1.9+bl
    v=np.digitize(L,[17,31,46,62,84]);o=np.zeros((h,w,4),np.uint8);o[...,3]=m*255
    for j in range(6):o[v==j,:3]=RAMP[j]
    hi=R((g>150)&(core>0));o[(hi>.2)&m,:3]=C('#e8f2ff')
    if scarf:
        # الوشاح: الأشرطة الطائرة خلف الرأس فقط
        y,x=np.mgrid[0:h,0:w];hx,hy=scarf[0]*k,scarf[1]*k;z=m&(x<hx)&(y<hy)&(y>scarf[2]*k)
        for lo,hi2,cc in((0,1,0),(1,3,1),(3,5,2),(5,6,3)):o[z&(v>=lo)&(v<hi2),:3]=C(RED[cc])
    o[~m]=0;p=np.pad(m,1);t=m&(~p[:-2,1:-1]);rr=m&~p[1:-1,2:];o[t|rr,:3]=(C(rimc)*.62).astype(np.uint8);o[t&rr,:3]=C(rimc)
    return o
def up(o,px,W=440,H=390,z=2):
    o=cv2.resize(o,None,fx=px*z/2*1.25,fy=px*z/2*1.25,interpolation=cv2.INTER_NEAREST);return o
if __name__=='__main__':
    bg=cv2.imread('style4.png');bg=cv2.resize(cv2.imread('e2.png')[150:420,20:560],None,fx=1,fy=1)
    F=[24,0,3,10,8,17];Sx={24:(262,225,60)};rows=[]
    for name,px,sc in(('now',0,0),('A',2,0),('B',2,1),('C',3,0)):
        row=[]
        for f in F:
            t=np.zeros((379,432,3),np.uint8)+np.array([78,52,48],np.uint8)
            if px==0:
                k=.2;c=S[f//6*379:f//6*379+379,f%6*432:f%6*432+432];c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);c=cv2.resize(c,(432,379),interpolation=cv2.INTER_NEAREST)
                m=c[...,3:]/255.;t=(t*(1-m)+c[...,:3]*m).astype(np.uint8)
            else:
                o=hero(f,px,{24:(160,245,130),0:(166,228,130),3:(174,154,60),10:(146,255,130),8:(134,250,160),17:(158,262,110)}[f] if sc else 0);o=cv2.resize(o,(432,379),interpolation=cv2.INTER_NEAREST);t=np.where(o[...,3:]>0,o[...,:3],t)
            row.append(t[20:360,0:432])
        r=np.hstack(row);cv2.putText(r,name,(12,48),cv2.FONT_HERSHEY_SIMPLEX,1.5,(255,255,255),4,cv2.LINE_AA);rows.append(r)
    cv2.imwrite('hopt.png',np.vstack(rows))
