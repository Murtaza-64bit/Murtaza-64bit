// سماء البرج: قمر وغيوم ومدينة قوطية بثلاث طبقات، بكامل دقة الشاشة
const skyP=prog(RV,N+`uniform float T,camx,cy,al;varying vec2 s;
vec4 city(vec2 p,float seed,float W0,vec3 col,vec3 fog,float lit){float i=floor(p.x/W0),r=h(vec2(i,seed)),r2=h(vec2(i+9.,seed)),x=fract(p.x/W0)*W0-W0*.5,hw=W0*(.2+.16*r2),H=90.+r*190.,y=-p.y;
 float body=step(abs(x),hw)*step(y,H),sp=step(y,H+hw*(2.2+r2*1.6)*(1.-abs(x)/(hw*1.12)))*step(H-4.,y),pin=step(abs(x),1.1)*step(y,H+hw*(2.2+r2*1.6)+20.)*step(H,y);
 float tx=abs(abs(x)-hw*.86),tur=step(tx,hw*.16)*step(y,H+18.+10.*r)+step(y,H+18.+10.*r+hw*1.1*(1.-tx/(hw*.2)))*step(H,y)*step(tx,hw*.2);
 float low=step(y,38.+46.*h(vec2(floor(p.x/(W0*.37)),seed+4.))+10.*step(.5,fract(p.x/9.)));
 float a=clamp(body+sp+pin+tur+low,0.,1.);float side=smoothstep(-hw,hw,x);vec3 c=col*(.72+.7*side*body+.5*side*sp);c*=.88+.12*step(.12,fract(y/13.))+.12*(no(p*.3)-.5);
 vec2 w=vec2(mod(x+hw*.5,hw)-hw*.5,mod(y,54.)-26.);float win=step(length(vec2(w.x,max(w.y-6.,0.)))+step(w.y,-10.)*20.,4.4)*body*step(.45,h(vec2(floor(y/54.)+i*3.,seed+floor((x+hw*.5)/hw))));
 float gl=exp(-dot(w,w)/190.)*body*step(.45,h(vec2(floor(y/54.)+i*3.,seed+floor((x+hw*.5)/hw))));c+=lit*(vec3(1.,.66,.25)*win+vec3(.8,.36,.1)*gl*.35);c=mix(c,fog,smoothstep(130.,-30.,y)*.85);return vec4(c,a);}
void main(){vec2 m=vec2(965.,172.);float q=s.y/720.;vec3 c=mix(vec3(.035,.05,.16),vec3(.2,.2,.46),smoothstep(0.,.75,q));c=mix(c,vec3(.42,.3,.55),smoothstep(.55,1.,q)*.7);
 vec2 g=floor(s/7.),f=fract(s/7.)-.5;float st=h(g+3.);c+=vec3(.8,.86,1.)*step(.988,st)*smoothstep(.3,.0,length(f))*(.5+.5*sin(T*2.+st*900.))*(1.-q);
 float d=distance(s,m);vec2 k=(s-m)/92.;float cr=fbm(k*2.6+4.)*.6+fbm(k*7.)*.3;vec3 mo=vec3(.92,.94,1.)*(.62+.62*smoothstep(.25,.65,cr));mo*=.72+.28*smoothstep(1.,.1,length(k-vec2(-.3,-.3)));c=mix(c,mo,smoothstep(93.,90.5,d));c+=vec3(.42,.5,.9)*(exp(-d/120.)*.55+exp(-d*d/90000.)*.25)*step(90.,d);
 vec2 cp=vec2(s.x*.0026-T*.012+camx*.00012,s.y*.0075);float cl=fbm(cp+fbm(cp*1.7)*.8),cm=smoothstep(.46,.78,cl)*smoothstep(620.,80.,s.y);float edge=smoothstep(.46,.56,cl)-smoothstep(.56,.72,cl);c=mix(c,vec3(.13,.14,.33)+vec3(.55,.6,.95)*(edge*.5+.2)*exp(-d/330.),cm*.86);
 vec3 fo=vec3(.36,.28,.55);float py=cy*.05;vec4 z=city(vec2(s.x+camx*.06,s.y-610.+py),1.,118.,vec3(.15,.15,.36),fo,.5);c=mix(c,z.rgb,z.a);c=mix(c,fo,fbm(vec2(s.x*.004+T*.02,s.y*.01))*smoothstep(380.,620.,s.y)*.55);
 z=city(vec2(s.x+camx*.14,s.y-690.+py*2.),7.,176.,vec3(.075,.07,.2),fo*.7,.9);c=mix(c,z.rgb,z.a);c=mix(c,fo*.8,fbm(vec2(s.x*.005-T*.03+camx*.0006,s.y*.011))*smoothstep(470.,720.,s.y)*.6);
 gl_FragColor=vec4(c,al);}`);
// جدار حجري داخل البرج والسرداب من نقش الحجر الأصلي
const wallP=prog(RV,N+`uniform sampler2D tex;uniform float T,camx,zs,heat,al;uniform vec2 gr,yr;varying vec2 s;
float fold(float x,float n){x=mod(x,n*2.);return x>n?n*2.-x:x;}
void main(){float x=camx+(s.x-640.)/zs,y=(s.y-yr.x)/zs;vec2 q=vec2(x*.94+600.,y);float row=floor(q.y/108.);vec2 uv=vec2(fold(q.x*.55+row*171.,640.)/640.,(307.+fract(q.y/108.)*50.)/360.),e=vec2(1.5/1920.,1.5/1080.);
 vec3 c=texture2D(tex,uv).rgb;float rl=dot(texture2D(tex,uv-e).rgb-texture2D(tex,uv+e).rgb,vec3(.33));c=pow(c,vec3(.8))*.66;c*=1.+clamp(rl*3.,-.4,.7);c*=.5+.8*fbm(vec2(x*.004,y*.005));
 float ed=min(x-gr.x,gr.y-x);c*=.35+.65*smoothstep(0.,90.,ed);c=mix(c,vec3(.13,.1,.25),.24+.2*fbm(vec2(x*.004-T*.04,y*.006)));
 float b=(yr.y-s.y)/zs;c+=heat*vec3(1.,.34,.07)*(exp(-max(b,0.)/210.)*(.26+.04*sin(T*7.+x*.01))+.02)*(.5+no(vec2(x*.01,y*.016-T*.0)));c=mix(c,c*vec3(1.1,.86,.78),heat);gl_FragColor=vec4(c,al*smoothstep(0.,60.,y));}`);
