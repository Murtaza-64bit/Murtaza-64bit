# الخلفية السينمائية وطريق 16 بت: تعديلات على عالم المرحلة (world3d)
def apply(sub,cut,src):
    # نسخة مغوّشة من الخلفية تُحسب مرة واحدة: القريب والبعيد خارج التركيز، بقراءة إضافية واحدة فقط
    sub("const ready=id=>{const a=tex(id,__I('bg_'+id)),","""const soft=id=>{const k='s_'+id;if(texs[k])return texs[k].ok;const t=texs[k]={ok:false},im=new Image();im.onload=()=>{let c=document.createElement('canvas');c.width=240;c.height=135;c.getContext('2d').drawImage(im,0,0,240,135);for(let i=0;i<2;i++){const o=document.createElement('canvas');o.width=240;o.height=135;const g=o.getContext('2d');let n=0;for(let y=-1;y<2;y++)for(let x=-1;x<2;x++){g.globalAlpha=1/++n;g.drawImage(c,x*1.3,y*1.3)}c=o}
  t.t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t.t);for(const[q,v]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,q,v);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);t.ok=true;if(G.mode==='pause')render()};im.src=__I('bg_'+id);return false};
const WARM={bell:[1,.5,.17],light:[1,.66,.3],oven:[1,.4,.1],clock:[1,.72,.38],scales:[1,.8,.35],tailor:[1,.36,.42],rabbit:[1,.45,.25],king:[.8,.35,1]};
const ready=id=>{soft(id);const a=tex(id,__I('bg_'+id)),""")
    sub("return a&&b};\nconst box","return a&&b&&texs['s_'+id].ok};\nconst box")
    sub("uniform sampler2D tex,dep;uniform float T,cam,base,mode,sc;uniform vec3 haze;varying vec2 s;","uniform sampler2D tex,dep,sof;uniform float T,cam,base,mode,sc;uniform vec3 haze,key,warm;varying vec2 s;")
    sub("vec3 c=texture2D(tex,uv).rgb;\n // بروز","vec3 c=texture2D(tex,uv).rgb;float of=smoothstep(.07,.4,abs(d-.56));c=mix(c,texture2D(sof,uv).rgb,of*.92);\n // بروز")
    sub("float rel=-(gx*L.x+gy*L.y);","float rel=-(gx*L.x+gy*L.y)*(1.-of*.8);")
    sub("gl_FragColor=vec4(c,1.);}`);\n// الأرضية",""" // ضوء سينمائي: تباين أعمق، وشعاعان مائلان، ومصابيح دافئة بعيدة
 c=pow(max(c,0.),vec3(1.2))*1.12*mix(vec3(1.),key,.2);
 float ya=s.y/720.;for(int i=0;i<2;i++){float f=float(i),x0=mod(820.+f*470.-cam*(.55+f*.2),1900.)-240.,w=(46.+f*18.)*(.5+ya*1.2),q=(s.x-x0+s.y*.52)/w;c+=key*exp(-q*q)*(1.-ya*.75)*(.2-f*.06)*(.72+.28*no(vec2(q*3.+f*9.,T*.25)))*(mode>1.5&&mode<2.5?.25:1.);}
 for(int i=0;i<2;i++){float f=float(i),x0=mod(1130.+f*880.-cam*.8,1860.)-290.;c+=warm*glo(s,vec2(x0,340.+f*50.),200.-f*30.)*(.34-f*.08)*(.92+.08*sin(T*8.+f*3.)*sin(T*3.1+f));}
 gl_FragColor=vec4(c,1.);}`);
// الأرضية""")
    sub("if(u.key)gl.uniform3fv(u.key,key);return u}","if(u.key)gl.uniform3fv(u.key,key);if(u.warm)gl.uniform3fv(u.warm,WARM[id]);if(u.sof)gl.uniform1i(u.sof,2);return u}")
    sub("gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,dep.t);","gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,texs['s_'+id].t);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,dep.t);")
    # الأرض المنظورية تبقى للماء فقط؛ الطريق الحجري صار بلاط 16 بت
    sub("for(const g of segs){const y=sy(g.y);if(y<0||y>980)continue;","if(wet>1)for(const g of segs){const y=sy(g.y);if(y<0||y>980)continue;")
    sub("y=gy-190*zs*(1-s)+3,","y=gy-(wet>1?190*zs*(1-s):0)+3,")
    sub("put(q.t,q.x,q.y-4,q.w1,q.H1*.55,{vf:1","if(wet>1)put(q.t,q.x,q.y-4,q.w1,q.H1*.55,{vf:1")
    sub("const face=prog(RV,N+`uniform sampler2D tex;uniform float","const face=prog(RV,N+`float b2(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float b4(vec2 a){return b2(a*.5)*.25+b2(a);}\nuniform sampler2D tex,sof;uniform float cam,base,sc;uniform vec3 warm;uniform float")
    a=" if(plat>.5){float u=(x-gr.x)/(gr.y-gr.x),ed=";z=" gl_FragColor=vec4(c,1.);}`);\nconst spr="
    cut(a,z,""" // بلاط 16 بت: بكسل الطريق = وحدتان، وستة ألوان لكل مرحلة، وتظليل منقّط
 vec2 q=floor(vec2(x,y)/2.);float W=floor((gr.y-gr.x)/2.),lx=q.x-floor(gr.x/2.),ed=min(lx,W-1.-lx);
 if(plat>.5){float bot=17.-floor(max(0.,7.-ed)*1.1)+floor(h(vec2(floor(q.x/3.),3.))*3.);if(q.y>=bot)discard;}
 vec3 st=mix(haze,vec3(dot(haze,vec3(.4))),.3)*.95+.02;vec3 p0=st*.17,p1=st*.42,p2=st*.72,p3=st*1.08,p4=mix(st*1.75,key*.55,.25),p5=mix(st*2.3,key,.5);
 float r=floor((q.y-5.)/16.),xx=q.x+mod(r,2.)*16.,bx=mod(xx,32.),by=mod(q.y-5.,16.),n=h(vec2(floor(xx/32.),r+2.));
 c=n<.2?p3:n>.78?p1:p2;if(by==1.||bx==1.)c=n<.2?p4:p3;if(by==15.||bx==31.)c=n>.78?p0:p1;if(by==0.||bx==0.)c=p0;
 else if(h(floor(vec2(q.x/3.,q.y/2.)))>.955)c*=.78;
 else{float ck=h(vec2(floor(xx/32.),r+40.));if(ck>.82){float cx=6.+ck*16.+floor(by*.5)+floor(h(vec2(by,ck))*2.)-4.;if(bx==floor(cx)&&by>2.&&by<13.)c=p0;}}
 if(q.y<5.){c=p4;if(q.y==0.)c=p5;if(q.y==1.&&h(vec2(floor(q.x/4.),9.))>.55)c=p5;if(q.y==3.)c=p3;if(mod(q.x,24.)==0.)c=p1;if(q.y==4.)c=p0;}
 if(plat<.5){float b=b4(q);if((q.y-26.)/42.>b)c*=.52;if((q.y-62.)/56.>b)c=p0;if(ed<1.)c=p0;else if(ed<2.&&q.y>4.)c=p3;}
 // سطح رطب: ضوء الخلفية ينعكس عليه بنعومة
 if(q.y>4.&&plat<.5){vec2 rp=vec2(fold(cam/sc+320.+(s.x-640.)/sc),(gy-(s.y-gy)*1.3-base)/sc+290.);vec3 rf=texture2D(sof,clamp(rp/vec2(640,360),vec2(.01),vec2(.99))).rgb;c+=rf*rf*1.1*(1.-smoothstep(0.,120.,y))*(.55+.45*no(vec2(x*.02,y*.05)));}
 for(int i=0;i<2;i++){float f=float(i),x0=mod(1130.+f*880.-cam*.8,1860.)-290.;c+=warm*c*exp(-pow((s.x-x0)/230.,2.))*1.1;}
 gl_FragColor=vec4(c,1.);}`);
const spr=""")
    sub("gl.disable(gl.BLEND);gl.bindTexture(gl.TEXTURE_2D,main.t);u=use(face);","gl.disable(gl.BLEND);gl.bindTexture(gl.TEXTURE_2D,main.t);u=use(face);")
    # تعتيم الأطراف فوق اللعبة وتحت النصوص، ولون حافة البطل من ضوء المرحلة
    sub("window.world3d={canvas:bg,","window.KEYC=()=>{const k=KEY[G.lv?.id||G.b?.d.id]||[.6,.9,1];return'rgb('+k.map(v=>Math.round(Math.min(1,v*1.05)*255))+')'};const vg=document.createElement('div');vg.style.cssText='position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 48%,transparent 52%,rgba(4,2,12,.55) 100%)';cv.after(vg);\nwindow.world3d={canvas:bg,")
