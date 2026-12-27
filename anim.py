import math, pyfiglet
from xml.sax.saxutils import escape as e
import re, json, urllib.request
def stars(n):
    try:
        h=urllib.request.urlopen("https://github.com/eneshikmetkayim/"+n,timeout=20).read().decode()
        return int(re.search(r'"stargazerCount":(\d+)',h).group(1))
    except Exception:
        return None
STARS={n:stars(n) for n in ["forge","kern","Tefas-API","microfortypescript"]}
def star(n): return "" if STARS[n] is None else f"\u2605 {STARS[n]}"
CW, N, DUR = 8.4, 36, 3.6
W, H = 860, 610

def donut(A, B, w=38, h=20):
    out=[[" "]*w for _ in range(h)]; z=[[0]*w for _ in range(h)]
    for j in range(0,628,6):
        for i in range(0,628,2):
            t,p=j/100,i/100
            st,ct,sp,cp=math.sin(t),math.cos(t),math.sin(p),math.cos(p)
            sA,cA,sB,cB=math.sin(A),math.cos(A),math.sin(B),math.cos(B)
            cx,cy=2+ct,st
            x=cx*(cB*cp+sA*sB*sp)-cy*cA*sB
            y=cx*(sB*cp-sA*cB*sp)+cy*cA*cB
            o=1/(5+cA*cx*sp+cy*sA)
            X,Y=int(w/2+32*o*x),int(h/2-17*o*y)
            L=cp*ct*sB-cA*ct*sp-sA*st+cB*(cA*st-ct*sA*sp)
            if 0<=X<w and 0<=Y<h and o>z[Y][X]:
                z[Y][X]=o; out[Y][X]=".,-~:;=!*#$@"[max(0,int(L*8))]
    return ["".join(r) for r in out]

def text(x,y,s,fill,extra=""):
    if fill in PURPLE and "bold" in extra: extra+=' stroke="#000" stroke-width="1.8" stroke-linejoin="round" paint-order="stroke"'
    return f'<text x="{x:.1f}" y="{y}" fill="{fill}" xml:space="preserve" textLength="{len(s)*CW:.1f}" lengthAdjust="spacingAndGlyphs" {extra}>{e(s)}</text>'

def build(c):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Consolas,Menlo,\'DejaVu Sans Mono\',monospace" font-size="14">']
    css=f'''.f{{opacity:0;animation:f {DUR}s steps(1) infinite}}
@keyframes f{{0%{{opacity:1}}{100/N:.3f}%,100%{{opacity:0}}}}
.h{{animation:h 1.8s steps(1) infinite}}@keyframes h{{0%{{opacity:1}}8.333%,100%{{opacity:0}}}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.ty{{animation:ty .7s steps(30) both}}@keyframes ty{{from{{width:0}}}}
.flow{{stroke-dasharray:4 8;animation:fl .8s linear infinite}}@keyframes fl{{to{{stroke-dashoffset:-12}}}}'''
    o.append(f'<style>{css}</style>')
    o.append(f'<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="300" spreadMethod="reflect"><stop stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["g2"]}"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="600 0" dur="4s" repeatCount="indefinite"/></linearGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/><path d="M0 34H{W}" stroke="{c["line"]}"/>')
    for i,col in enumerate(("#ff5f57","#febc2e","#28c840")):
        o.append(f'<circle cx="{20+i*18}" cy="17" r="5.5" fill="{col}"/>')
    o.append(text(W/2-70,22,"enes@github: ~",c["d"]))
    art=[l.rstrip() for l in pyfiglet.figlet_format("ENES KAYIM",font="standard",width=200).split("\n") if l.strip()]
    ax=(W-max(map(len,art))*CW)/2
    for i,l in enumerate(art):
        s=l.lstrip(); o.append(text(ax+(len(l)-len(s))*CW,66+i*17,s,"url(#g)",'font-weight="bold"'))
    # anvil + swinging hammer
    orange=c["b"]
    def put(rows,x0,y0,col):
        return "".join(text(x0+(len(l)-len(l.lstrip()))*CW,y0+i*17,l.strip(),col,'font-weight="bold"') for i,l in enumerate(rows) if l.strip())
    def smil(attr,vals,times,extra=""):
        return f'<{attr} {extra} values="{vals}" keyTimes="{times}" dur="1.6s" repeatCount="indefinite"/>'
    anvil=["        _______________________","  <====|_______________________|","        \\___             _____/","            |           |","           _|           |_","          |_______________|"]
    o.append(f'<g>{smil("animateTransform","0 0;0 3;0 0;0 0","0;0.04;0.14;1",'attributeName="transform" type="translate"')}{put(anvil,40,320,c["t"])}</g>')
    o.append(f'<g>{smil("animateTransform","0 306 279;9 306 279;0 306 279;36 306 279;40 306 279;0 306 279","0;0.08;0.16;0.68;0.82;1",'attributeName="transform" type="rotate" calcMode="spline" keySplines=".2 .8 .4 1;.6 0 .8 .4;.4 0 .2 1;0 0 1 1;.9 0 1 .6"')}')
    o.append(put(["#####"]*5,130,250,"url(#g)")+text(130+5*CW,284,"="*16,c["t"],'font-weight="bold"')+'</g>')
    for dx,dy,ch,col in [(-48,-6,"*",orange),(-36,-24,"\\",orange),(-60,12,"--",orange),(52,6,"*",orange),(66,-10,"/",orange),(80,12,"--",orange),(-80,-18,".",orange),(108,-4,".",orange)]:
        move=smil("animateTransform",f"0 0;{dx//3} {dy//3};0 0","0;0.24;1",'attributeName="transform" type="translate"')
        show=smil("animate","1;0;0","0;0.24;1",'attributeName="opacity" calcMode="discrete"')
        o.append(f'<g>{move}{show}{text(151+dx,310+dy,ch,col,chr(102)+"ont-weight=\'bold\'")}</g>')
    o.append(text(40+12*CW,450,"F  O  R  G  E",c["d"]))
    # typed terminal
    lines=[("$ whoami","p"),("software developer","t"),("rust + native windows","t"),("",""),
           ("$ ls ~/work","p"),("forge      own UI stack + runtime","t"),("kern       drivers + hardware","t"),
           ("Tefas-API  TEFAS funds, 6 langs","t"),("microfortypescript  SIP in TS","t"),("",""),
           ("$ cat stack","p"),("Rust TypeScript C# Python Go Java","t"),("",""),("$ ","p")]
    x=420
    for i,(s,k) in enumerate(lines):
        if not s: continue
        y=190+i*21; d=0.4+i*0.55
        o.append(f'<clipPath id="c{i}"><rect class="ty" style="animation-delay:{d:.2f}s" x="{x}" y="{y-15}" width="420" height="21"/></clipPath>')
        r=s.split()[0]
        if r in STARS: o.append(text(788,y,star(r),orange))
        o.append(f'<g clip-path="url(#c{i})">{text(x,y,s,c["b"] if k=="p" else c["t"])}</g>')
    o.append(f'<rect class="cur" x="{x+2*CW}" y="{190+13*21-12}" width="9" height="15" fill="{c["a"]}"/>')
    # pipeline
    nodes=["[ ARCHITECTURE ]","[ BUILD ]","[ VERIFY ]","[ SHIP ]"]
    px=[60,285,480,675]
    for i,(n,p) in enumerate(zip(nodes,px)):
        o.append(text(p,556,n,c["t"]))
        if i<3: o.append(f'<path class="flow" d="M{p+len(n)*CW+10:.0f} 551H{px[i+1]-10}" stroke="{c["a"]}" stroke-width="2" fill="none"/>')
    m="EXPERIENCE.  ACTION.  EXCELLENCE."
    o.append(text(W/2-len(m)*CW/2,590,m,"url(#g)",'font-weight="bold"'))
    return "\n".join(o+["</svg>"])

themes=dict(dark=dict(bg="#1c1628",line="#3d3355",t="#ece9f5",d="#a39cb8",a="#b366ff",b="#ffc83d",g2="#e3b8ff"),
            light=dict(bg="#ffffff",line="#d8cdee",t="#1f1b2e",d="#655d7a",a="#8b2cf5",b="#9a6700",g2="#c77dff"))
PURPLE={"url(#g)"}|{c["a"] for c in themes.values()}
for n,c in themes.items(): open(f"{n}.svg","w").write(build(c))

# --- depth: matrix rain + clickable project cards ---
import random

def card(c,title,desc,tags,frames,dur):
    n=len(frames)
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="190" viewBox="0 0 420 190" font-family="Consolas,Menlo,\'DejaVu Sans Mono\',monospace" font-size="14">',
       f'<style>.f{{opacity:0;animation:f {dur}s steps(1) infinite}}@keyframes f{{0%{{opacity:1}}{100/n:.3f}%,100%{{opacity:0}}}}</style>',
       f'<rect x=".5" y=".5" width="419" height="189" rx="10" fill="{c["bg"]}" stroke="{c["line"]}"/>',
       text(18,28,title,c["a"],'font-weight="bold"'), text(362,28,star(title),c["d"]), text(18,50,desc,c["t"])]
    for k,fr in enumerate(frames):
        o.append(f'<g class="f" style="animation-delay:{k*dur/n:.2f}s">')
        o+= [text(18,82+i*19,l,c["a"]) for i,l in enumerate(fr) if l.strip()]
        o.append('</g>')
    o.append(text(18,174,tags,c["d"]))
    return "\n".join(o+["</svg>"])

def bar(p,w=24): return "["+"#"*p+"."*(w-p)+"]"
forge=[["$ forge build"+"."*(k%4),"ui       "+bar(min(24,k*2)),"runtime  "+bar(max(0,min(24,k*2-8))),"tooling  "+bar(max(0,min(24,k*2-16)))] for k in range(24)]
def scan(k):
    items=["drivers ","backup  ","hardware","tuning  "]
    return [f"{'>' if i==k//6 else ' '} {s} "+bar(k%6*4 if i==k//6 else (24 if i<k//6 else 0)) for i,s in enumerate(items)]
kern=[scan(k) for k in range(24)]
def wave(k):
    g=[[" "]*38 for _ in range(4)]
    for x in range(38):
        y=1.5+1.5*math.sin((x+k)*2*math.pi/19)*math.cos((x+k)*2*math.pi/38)
        g[int(round(y))][x]="*"
    return ["".join(r) for r in g]
tefas=[wave(k) for k in range(38)]
msgs=[("INVITE",1),("180 Ringing",0),("200 OK",0),("ACK",1),("BYE",1),("200 OK",0)]
def sip(k):
    i,s=divmod(k,8); m,right=msgs[i]; p=s*2
    lane=["-"]*30; pos=p if right else 29-p
    lane[pos]=">" if right else "<"
    return ["CLIENT"+" "*26+"SERVER","  |"+" "*(9 if right else 12)+m, "  |"+"".join(lane)+"|","  |"+" "*30+"|"]
sipf=[sip(k) for k in range(48)]
cards=[("forge","forge","Own UI stack + managed runtime, in Rust","RUST / WINDOWS / RUNTIME",forge,3.6),
 ("kern","kern","Windows system and driver utility","C# / HARDWARE / DIAGNOSTICS",kern,4.8),
 ("tefas","Tefas-API","TEFAS fund data over pure HTTP","PY / TS / GO / C# / JAVA / RUST",tefas,3.8),
 ("sip","microfortypescript","MicroSIP logic in TypeScript","TYPESCRIPT / SIP / TESTS",sipf,7.2)]
for n,c in themes.items():
    s=build(c)
    mark=f'<path d="M0 34H{W}" stroke="{c["line"]}"/>'
    assert mark in s
    open(f"{n}.svg","w").write(s.replace(mark,mark))
    for f,title,desc,tags,fr,dur in cards:
        open(f"{f}-{n}.svg","w").write(card(c,title,desc,tags,fr,dur))

