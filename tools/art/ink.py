# 前回の部品(parts.json)をペン画に変換して置く
import json,re,math,os
from pen import Pen,K,PP
PT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data','parts.json'),encoding='utf-8'))
FM={"#2a4a7a":K,"#1f3550":K,"#f4efe4":PP,"#c8673e":"c2","#6f8f72":"url(#hG)","#d9a441":"url(#hY)","#bcd0e0":"c1","#8fb0d8":"c1","#e2c99a":PP,"#a98a6b":"url(#hB)","#7a5a44":"url(#hD)","#b5c9a8":PP,"#dca79b":"c1"}
SM={"#2a4a7a":K,"#1f3550":K,"#f4efe4":PP,"#c8673e":"c2","#8fb0d8":"c1","#bcd0e0":"c1","#dca79b":"c1"}
RESULT={}
class Ink(Pen):
    used=[]
    def sp(s,key,x,y,k=1,flip=0,r=0,ow=1.35):
        if y<-100 or k<.05:return
        Ink.used.append(key);src=PT[key];out=[]
        for m in re.finditer(r'<g[^>]*>|</g>|<(path|circle|ellipse|rect)[^>]*/>',src):
            t=m.group(0)
            if not m.group(1):out.append(t);continue
            f=re.search(r' fill="([^"]*)"',t);st=re.search(r' stroke="([^"]*)"',t);w=re.search(r' stroke-width="([^"]*)"',t)
            fc=f.group(1) if f else 'none';sc=st.group(1) if st else None;wv=float(w.group(1)) if w else 2
            nf=FM.get(fc,fc if fc=='none' else "url(#hB)");nf={'c1':s.c1,'c2':s.c2}.get(nf,nf)
            t=re.sub(r' (fill|stroke|stroke-width|opacity)="[^"]*"','',t);b=t[:-2]
            if fc!='none' and nf.startswith('url'):out.append(f'{b} fill="{PP}"/>')
            if sc is None:
                out.append(f'{b} fill="{nf}"'+(f' stroke="{K}" stroke-width="{ow*.6/k:.2f}"' if nf!=PP and nf!=K else '')+'/>');continue
            ns=SM.get(sc,PP);ns={'c1':s.c1,'c2':s.c2}.get(ns,ns)
            if fc=='none' and wv>=4.5 and ns!=K:
                out.append(f'{b} fill="none" stroke="{K}" stroke-width="{wv+ow/k:.2f}"/>{b} fill="none" stroke="{ns}" stroke-width="{max(1,wv-ow/k):.2f}"/>')
            elif fc=='none' and wv>=4:out.append(f'{b} fill="none" stroke="{ns}" stroke-width="{wv}"/>')
            else:
                if sc not in SM:ns=K
                out.append(f'{b} fill="{nf}" stroke="{ns}" stroke-width="{(ow if wv>=2 else ow*.7)/k:.2f}"/>')
        s.o.append(f'<g transform="translate({x:.1f} {y:.1f})'+(f' rotate({r})' if r else '')+f' scale({-k if flip else k} {k})">'+''.join(out)+'</g>')
    def many(s,*a):
        for t in a:s.sp(*t)
    def moon(s,x,y,R=60):s.F(f"M{x} {y-R}a{R} {R} 0 1 0 {R*.62:.0f} {R*1.78:.0f} {R*1.2:.0f} {R*1.2:.0f} 0 0 1-{R*.62:.0f}-{R*1.78:.0f}z",s.c2)
    def star4(s,pts):
        for x,y in pts:s.L(f"M{x} {y-6}v12M{x-6} {y}h12",1.2)
    def hill(s,pts,f=PP,w=1.6,hat=1):
        d=f"M{pts[0][0]} {pts[0][1]}"
        for i in range(1,len(pts)-1):
            a,b=pts[i],pts[i+1];d+=f"Q{a[0]} {a[1]} {(a[0]+b[0])/2 if i<len(pts)-2 else b[0]:.0f} {(a[1]+b[1])/2 if i<len(pts)-2 else b[1]:.0f}"
        s.L(d,w,f)
    def fin(s,name):
        d='<defs>'
        for i,a,g,w in(("hG",38,5.2,1.1),("hY",-35,7.5,.75),("hB",90,4.4,.85),("hD",40,3.3,1.5)):
            d+=f'<pattern id="{i}" width="{g}" height="{g}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{g}" height="{g}" fill="{PP}"/><path d="M0 {g/2}h{g}" stroke="{K}" stroke-width="{w}"/></pattern>'
        RESULT['svg']=s.svg().replace('<defs>',d,1);RESULT['c']=(s.c1,s.c2)
