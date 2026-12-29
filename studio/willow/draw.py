"""Lines, colours, light and the pencil: everything the other modules draw with. Returns SVG strings."""
import math,random,re,colorsys
import xml.etree.ElementTree as ET
import numpy as np
from shapely.geometry import Point,Polygon,LineString,MultiPolygon,box as sbox
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely.affinity import translate,affine_transform
K="#111"
W="#fff"
SW=2.3
c30=.8660254
w2=1.9
WDP='#b6a28b'
INK='#403d4a'
DARK='#66636f'
PAPER='#faf7f1'
PALE='#f3eee5'
PTS=[]
IDS={}
act_=[]
SHC='#3f3a5c'
LX,LY=-.46,.31          # the light comes from the upper right: a point at height h throws its shadow here
ci_=[0]
WD1,WD2,WD3='#cbb8a0','#b6a28b','#a3907b'
sc_=[0]
R=random.Random(1)
def P(d,f=W,s=K,w=SW,x=''):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def L(d,s=K,w=SW,x=''):return P(d,'none',s,w,x)
def B(d,w=1.8):return P(d,K,K,SW)
def C(x,y,r,f=W,s=K,w=SW,ry=None):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{ry or r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def G(s,x=0,y=0,sc=1,fl=1,rot=0):return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({sc*fl} {sc})">{s}</g>'
def F(d,f,k,w=1.8):return P(d,K if f=='k' else W)
def limb(d,k='w',w=9.6):
    s=L(d,K,w)+L(d,'@k' if k=='k' else '@w',w-4.4)
    if k=='s':s+=f'<path d="{d}" fill="none" stroke="@z" stroke-width="{w-4.4}" stroke-dasharray="3.6 3.4"/>'
    return s
def dye(s,p):
    for q,c in p.items():s=s.replace('"@'+q+'"','"'+c+'"')
    return s
def tint(s,k=None,w=None):
    if k:s=s.replace('fill="#111"',f'fill="{k}"')
    if w:s=s.replace('fill="#fff"',f'fill="{w}"')
    return s
def star(x,y,r,f=W):
    return P("M"+"L".join(f"{x+(r if i%2==0 else r*.36)*math.sin(i*math.pi/4):.1f} {y-(r if i%2==0 else r*.36)*math.cos(i*math.pi/4):.1f}" for i in range(8))+"Z",f,f,.5)
def heart(x,y,s=1):return G(P("M0 6C-12 -3 -6 -11 0 -5C6 -11 12 -3 0 6Z",K,W,1.2),x,y,s)
def zzz(x,y):return ''.join(L(f"M{x+i*10} {y-i*13}h{5+i*2}l-{5+i*2} {6+i*2}h{5+i*2}",K,2.4) for i in range(3))
def note(x,y):return C(x,y,3.6,K,K,1,2.8)+C(x+12,y-2,3.6,K,K,1,2.8)+L(f"M{x+3} {y}v-16l12 -2v16",K,2.4)
def O(d,f,w=w2,x=''):return P(d,f,K,w,x)
def D_(d,w=1.15,c=K):return L(d,c,w)
def soft(d,c='#403d4a',o=.14):return P(d,c,'none',0,f'opacity="{o}"')
def dot(x,y,r,c,s='none',w=0,ry=None):return C(x,y,r,c,s,w,ry)
def tube(d,c,w=9.4):return L(d,K,w)+L(d,c,w-3.9)
def crl(x,y,r,c,f=1):
    p=[]
    for i in range(14):
        t=i/13;q=r*(.1+.56*t);a=f*t*5.2+.8;p.append(f"{x+q*math.cos(a):.1f} {y+q*math.sin(a):.1f}")
    return L("M"+"L".join(p),c,1.25)
def shd(c):
    v=[int(c[i:i+2],16) for i in(1,3,5)];l=sum(v)/3;a=.42 if l<150 else -.3
    return '#'+''.join('%02x'%int(q+(255-q)*a if a>0 else q*(1+a)) for q in v)
def shd2(c):return shade_(c,-.2)
def shade_(c,a):
    v=[int(c[i:i+2],16) for i in(1,3,5)];return '#'+''.join('%02x'%int(q*(1+a) if a<0 else q+(255-q)*a) for q in v)
rs=np.random.RandomState(4)
def lattice(n=128):return rs.rand(n,n)*2-1
LA=[lattice() for _ in range(6)]
def noise(l,x,y,wl):
    x/=wl;y/=wl;i,j=math.floor(x),math.floor(y);u,v=x-i,y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);A=LA[l];n=128
    return (A[i%n,j%n]*(1-u)+A[(i+1)%n,j%n]*u)*(1-v)+(A[i%n,(j+1)%n]*(1-u)+A[(i+1)%n,(j+1)%n]*u)*v
def wob(x,y,a=1.):
    return x+a*(1.7*noise(0,x,y,52)+.75*noise(1,x,y,15)),y+a*(1.7*noise(2,x,y,52)+.75*noise(3,x,y,15))
def mul(a,b):return (a[0]*b[0]+a[2]*b[1],a[1]*b[0]+a[3]*b[1],a[0]*b[2]+a[2]*b[3],a[1]*b[2]+a[3]*b[3],a[0]*b[4]+a[2]*b[5]+a[4],a[1]*b[4]+a[3]*b[5]+a[5])
def tf(s):
    m=(1,0,0,1,0,0)
    for n,a in re.findall(r'(\w+)\(([^)]*)\)',s or ''):
        v=[float(q) for q in re.split(r'[ ,]+',a.strip())]
        if n=='translate':t=(1,0,0,1,v[0],v[1] if len(v)>1 else 0)
        elif n=='scale':t=(v[0],0,0,v[1] if len(v)>1 else v[0],0,0)
        elif n=='rotate':
            c,s_=math.cos(math.radians(v[0])),math.sin(math.radians(v[0]));t=(c,s_,-s_,c,0,0)
            if len(v)>1:t=mul(mul((1,0,0,1,v[1],v[2]),t),(1,0,0,1,-v[1],-v[2]))
        else:t=tuple(v)
        m=mul(m,t)
    return m
TK=re.compile(r'([a-zA-Z])|(-?(?:\d+\.\d*|\.\d+|\d+)(?:e-?\d+)?)')
def segs(d):
    """-> list of subpaths: (closed,[seg...]) seg = list of control points"""
    t=[(a or float(b)) for a,b in TK.findall(d)];i=0;x=y=sx=sy=0;c=None;out=[];cur=[];q=None
    def n(k):
        nonlocal i;v=t[i:i+k];i+=k;return v
    while i<len(t):
        if isinstance(t[i],str):c=t[i];i+=1
        r=c.islower();C_=c.upper();ox,oy=(x,y) if r else (0,0)
        if C_=='Z':
            if (abs(x-sx)+abs(y-sy))>.01:cur.append([(x,y),(sx,sy)])
            out.append((True,cur));cur=[];x,y=sx,sy;continue
        if C_=='M':
            if cur:out.append((False,cur));cur=[]
            a=n(2);x,y=ox+a[0],oy+a[1];sx,sy=x,y;c='l' if r else 'L';q=None;continue
        p=(x,y)
        if C_=='L':a=n(2);x,y=ox+a[0],oy+a[1];cur.append([p,(x,y)])
        elif C_=='H':a=n(1);x=ox+a[0];cur.append([p,(x,y)])
        elif C_=='V':a=n(1);y=oy+a[0];cur.append([p,(x,y)])
        elif C_=='Q':a=n(4);q=(ox+a[0],oy+a[1]);x,y=ox+a[2],oy+a[3];cur.append([p,q,(x,y)]);continue
        elif C_=='T':a=n(2);q=(2*x-q[0],2*y-q[1]) if q else p;x,y=ox+a[0],oy+a[1];cur.append([p,q,(x,y)]);continue
        elif C_=='C':a=n(6);x,y=ox+a[4],oy+a[5];cur.append([p,(ox+a[0],oy+a[1]),(ox+a[2],oy+a[3]),(x,y)])
        elif C_=='S':
            a=n(4);pc=cur[-1][2] if cur and len(cur[-1])==4 else p;x,y=ox+a[2],oy+a[3];cur.append([p,(2*p[0]-pc[0],2*p[1]-pc[1]),(ox+a[0],oy+a[1]),(x,y)])
        elif C_=='A':
            a=n(7);X,Y=ox+a[5],oy+a[6];rr=a[0];dx,dy=X-x,Y-y;L_=math.hypot(dx,dy);rr=max(rr,L_/2);h=math.sqrt(max(0,rr*rr-L_*L_/4));s=1 if a[3]!=a[4] else -1
            cx,cy=(x+X)/2-s*h*dy/L_,(y+Y)/2+s*h*dx/L_;a0=math.atan2(y-cy,x-cx);a1=math.atan2(Y-cy,X-cx)
            if a[4] and a1<a0:a1+=2*math.pi
            if not a[4] and a1>a0:a1-=2*math.pi
            cur.append([(cx+rr*math.cos(a0+(a1-a0)*k/10),cy+rr*math.sin(a0+(a1-a0)*k/10)) for k in range(11)]);cur[-1].insert(0,'poly');x,y=X,Y
        q=None
    if cur:out.append((False,cur))
    return out
def bez(p,t):
    while len(p)>1:p=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(p,p[1:])]
    return p[0]
f1=lambda v:('%.1f'%v).rstrip('0').rstrip('.').replace('-0.','-.') if abs(v)>=.05 else '0'
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
def ring_pts(c):return 'M'+'L'.join(f1(x)+' '+f1(y) for x,y in list(c)[:-1])+'Z'
def geo(g,mn=1.5):return ''.join(ring_pts(q.exterior.coords)+''.join(ring_pts(h.coords) for h in q.interiors if Polygon(h).area>mn) for q in (orient(p) for p in polys(g)) if q.area>mn)
def rawpts(d,m):
    out=[]
    for cl,S in segs(d):
        P=[]
        for g in S:
            pts=g[1:] if g[0]=='poly' else [bez(g,k/(1 if len(g)==2 else 7)) for k in range((1 if len(g)==2 else 7)+1)]
            P+=[(m[0]*p[0]+m[2]*p[1]+m[4],m[1]*p[0]+m[3]*p[1]+m[5]) for p in pts]
        out.append(P)
    return out
def sil(svg):
    """outline (shapely) of everything opaque in an svg fragment"""
    A=[]
    def walk(e,m):
        if e.tag=='clipPath':return
        m=mul(m,tf(e.get('transform')));o=float(e.get('opacity') or 1)
        if o<.5:return
        sc=math.sqrt(abs(m[0]*m[3]-m[1]*m[2]));fi=e.get('fill','none');st=e.get('stroke','none');sw=float(e.get('stroke-width') or 0)*sc
        if e.tag in('path','ellipse') and 'url' not in fi:
            if e.tag=='ellipse':
                if float(e.get('rx'))<=.2:return
                d=ell(*[float(e.get(q)) for q in('cx','cy','rx','ry')])
            else:d=e.get('d')
            for P in rawpts(d,m):
                if fi!='none' and len(P)>3:A.append(Polygon(P).buffer(0))
                if st!='none' and sw>2.4 and len(P)>1:A.append(LineString(P).buffer(sw/2,3))
        for c in e:walk(c,m)
    walk(ET.fromstring('<svg>'+svg+'</svg>'),(1,0,0,1,0,0))
    return unary_union(A).simplify(.5) if A else Polygon()
def smooth(P,first):
    s=('M' if first else '')+(f1(P[0][0])+' '+f1(P[0][1]) if first else '')
    if len(P)==2:return s+'L'+f1(P[1][0])+' '+f1(P[1][1])
    for i in range(1,len(P)-1):
        a=P[i];b=P[i+1] if i==len(P)-2 else ((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2)
        s+=f"Q{f1(a[0])} {f1(a[1])} {f1(b[0])} {f1(b[1])}"
    return s
def flat(d,m,amp=1.,off=(0,0)):
    PTS.clear()
    ap=lambda p:(m[0]*p[0]+m[2]*p[1]+m[4],m[1]*p[0]+m[3]*p[1]+m[5]);s='';bb=[9e9,9e9,-9e9,-9e9]
    for cl,S in segs(d):
        first=True;PTS.append([])
        for g in S:
            if g[0]=='poly':pts=[ap(p) for p in g[1:]]
            else:
                cp=[ap(p) for p in g];ln=sum(math.dist(a,b) for a,b in zip(cp,cp[1:]))
                n=max(1,round(ln/20)) if len(cp)==2 else max(4,min(18,round(ln/6)))
                pts=[bez(cp,k/n) for k in range(n+1)]
                if len(cp)>2 and n>=2: # keep curve through samples: push inner controls outward
                    pts=[pts[0]]+[(p[0]+.22*(2*p[0]-a[0]-b[0]),p[1]+.22*(2*p[1]-a[1]-b[1])) for a,p,b in zip(pts,pts[1:],pts[2:])]+[pts[-1]]
            pts=[wob(p[0]+off[0],p[1]+off[1],amp) for p in pts]
            for p in pts:bb=[min(bb[0],p[0]),min(bb[1],p[1]),max(bb[2],p[0]),max(bb[3],p[1])]
            s+=smooth(pts,first);first=False;PTS[-1]+=pts
        if cl:s+='Z'
    return s,bb
def ell(cx,cy,rx,ry):
    k=.5523;return f"M{cx-rx} {cy}C{cx-rx} {cy-k*ry} {cx-k*rx} {cy-ry} {cx} {cy-ry}C{cx+k*rx} {cy-ry} {cx+rx} {cy-k*ry} {cx+rx} {cy}C{cx+rx} {cy+k*ry} {cx+k*rx} {cy+ry} {cx} {cy+ry}C{cx-k*rx} {cy+ry} {cx-rx} {cy+k*ry} {cx-rx} {cy}Z"
def shade(c,a):
    v=[int(c[i:i+2],16) for i in(1,3,5)];return '#'+''.join('%02x'%max(0,min(255,round(q+(255-q)*a if a>0 else q*(1+a)))) for q in v)
def vectorize(svg,W_,H_,defs=''):
    IDS.clear();act_.clear()
    root=ET.fromstring(svg.replace('xmlns="http://www.w3.org/2000/svg"',''));grads={};clips=[];out=[];cid=[0]
    def grad(c):
        if c not in grads:grads[c]='c'+str(len(grads))
        return f'url(#{grads[c]})'
    def draw(d,e,m,op):
        sc=math.sqrt(abs(m[0]*m[3]-m[1]*m[2]));fi=e.get('fill','none');st=e.get('stroke','none');sw=float(e.get('stroke-width') or 0)*sc
        s,b=flat(d,m,1 if sc>.3 or 1 else .6)
        for q_ in act_:
            if op<1 or float(e.get('opacity') or 1)>.5:v_=IDS.setdefault(q_,[9e9,9e9,-9e9,-9e9]);IDS[q_]=[min(v_[0],b[0]),min(v_[1],b[1]),max(v_[2],b[2]),max(v_[3],b[3])]
        if b[2]<-20 or b[3]<-20 or b[0]>W_+20 or b[1]>H_+20:return
        big=max(b[2]-b[0],b[3]-b[1])
        if big<48:s,b=flat(d,m,.3 if big<16 else .5)
        if fi=='#111':fi=INK if big<10 else DARK
        elif fi=='#fff':fi=PAPER
        if st=='#111':st=INK
        elif st=='#fff':st=PALE
        o=float(e.get('opacity') or 1)*op
        if fi.startswith('#') and big>26 and o==1:fi=grad(fi)
        a=f'<path d="{s}"'+(f' fill="{fi}"' if fi!='none' else ' fill="none"')
        if st!='none' and sw>.05:
            a+=f' stroke="{st}"' if st!=INK else ' stroke="#403d4a"'
            a+=f' stroke-width="{f1(sw*.92)}"'
            if e.get('stroke-dasharray'):a+=f' stroke-dasharray="{" ".join(f1(float(q)*sc) for q in e.get("stroke-dasharray").split())}"'+(' style="stroke-linecap:butt"' if sw>3 else '')
        if o<1:a+=f' opacity="{o:.2f}"'
        out.append(a+'/>')
        # form shading: a cool crescent away from the light, a thin warm rim towards it
        if o==1 and not e.get('data-f'):
            if fi!='none' and (st==INK or st==PALE) and 11<big<215:
                g=unary_union([Polygon(p).buffer(0) for p in PTS if len(p)>3]).buffer(-sw*.42)
                if g.area>30:
                    q=min(b[2]-b[0],b[3]-b[1]);t=max(1.1,min(8,q*.15))
                    k_=geo(g.difference(translate(g,t,-t)).simplify(.4),2.5)
                    if k_:out.append(f'<path d="{k_}" fill="#3f3a5c" opacity=".17"/>')
                    if q>17:
                        k_=geo(g.difference(translate(g,-t*.42,t*.42)).simplify(.4),2.5)
                        if k_:out.append(f'<path d="{k_}" fill="#fff6df" opacity=".26"/>')
            elif fi=='none' and st not in(INK,DARK) and 3.6<sw<12 and big>9:
                s3,_=flat(d,m,.3 if big<16 else .5 if big<48 else 1,(-sw*.24,sw*.24));out.append(f'<path d="{s3}" fill="none" stroke="#3f3a5c" stroke-width="{f1(sw*.42)}" opacity=".17"/>')
        # loose second pen line
        if st==INK and 1.6<sw<3.4 and big>46 and o==1:
            s2,_=flat(d,m,1.55,(.9,-.7));out.append(f'<path d="{s2}" fill="none" stroke="#403d4a" stroke-width=".8" opacity=".5"/>')
    def walk(e,m,op):
        t=e.tag
        if t=='clipPath':return
        m=mul(m,tf(e.get('transform')))
        if t in('g','svg'):
            o=op;cp=e.get('clip-path');gid=e.get('id');mk=''
            if cp:
                c=root.find(f".//clipPath[@id='{cp[5:-1]}']");cid[0]+=1;s,_=flat(c[0].get('d'),m);clips.append(f'<clipPath id="k{cid[0]}"><path d="{s}"/></clipPath>');mk+=f' clip-path="url(#k{cid[0]})"'
            if e.get('opacity'):mk+=f' opacity="{e.get("opacity")}"'
            if gid:mk+=f' id="{gid}"'
            if mk:out.append(f'<g{mk}>')
            if gid:act_.append(gid)
            for c in e:walk(c,m,o)
            if gid:act_.pop()
            if mk:out.append('</g>')
        elif t=='path':draw(e.get('d'),e,m,op)
        elif t=='ellipse':
            if float(e.get('rx'))>.2:draw(ell(*[float(e.get(q)) for q in('cx','cy','rx','ry')]),e,m,op)
        elif t=='rect':
            x,y,w,h=[float(e.get(q) or 0) for q in('x','y','width','height')];r=float(e.get('rx') or 0)
            draw(f"M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z" if r else f"M{x} {y}H{x+w}V{y+h}H{x}Z",e,m,op)
        elif t=='raw':out.append(e.text)
    walk(root,(1,0,0,1,0,0),1)
    G_=''.join(f'<linearGradient id="{i}" x1=".8" y1="0" x2=".2" y2="1"><stop stop-color="{shade(c,.2)}"/><stop offset="1" stop-color="{shade(c,-.15)}"/></linearGradient>' for c,i in grads.items())
    return f'<defs>{defs}{G_}{"".join(clips)}</defs>',''.join(out)
def sh_path(g,o):d=geo(g);return P(d,SHC,'none',0,f'opacity="{o}"') if d else ''
def fall(g):return affine_transform(sil(g),[1,-LX,0,-LY*1.0,0,0])
def lgrad(i,x1,y1,x2,y2,c,o):return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>'
def slab(x0,y0,x1,y1,d,c,front='',side=WD3,top=None,sh=1,m=1):
    """a board that stands out of the wall by d (local wall units); m=-1 on the left wall"""
    f=lambda q,c_,w_=2:P("M"+"L".join(f"{a} {b}" for a,b in q)+"Z",c_,K,w_,'data-f="1"')
    g=P("M"+"L".join(f"{a} {b}" for a,b in((x0-9*m,y0+13),(x1-9*m,y0+13),(x1-9*m,y1+15),(x0-9*m,y1+15)))+"Z",SHC,'none',0,'opacity=".2" data-f="1"') if sh else ''
    return g+f(((x0,y0),(x1,y0),(x1-d,y0+d),(x0-d,y0+d)),top or WD1)+f(((x1,y0),(x1,y1),(x1-d,y1+d),(x1-d,y0+d)),side)+G(f(((x0,y0),(x1,y0),(x1,y1),(x0,y1)),c)+front,-d,d)
def recess(shape,wall,inner,d=13):
    """an opening that goes back into the wall"""
    ci_[0]+=1;i=f'rc{ci_[0]}'
    return P(shape,wall,K,2.6,'data-f="1"')+f'<clipPath id="{i}"><path d="{shape}"/></clipPath><g clip-path="url(#{i})">'+G(P(shape,SHC,'none',0,'opacity=".35" data-f="1"'),d*.55,-d*.55)+G(inner,d,-d)+'</g>'+P(shape,'none',K,3)
DEFS=lgrad('aoL',700,400,700+65*1,400+112,SHC,.34)+lgrad('aoR',700,400,700-65,400+112,SHC,.3)+lgrad('aoC1',700,250,500,250,SHC,.34)+lgrad('aoC2',700,250,848,250,SHC,.24)+'<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#565b7b"/><stop offset="1" stop-color="#8d8aa8"/></linearGradient><radialGradient id="soft"><stop stop-color="#3f3a5c" stop-opacity=".34"/><stop offset=".5" stop-color="#3f3a5c" stop-opacity=".2"/><stop offset="1" stop-color="#3f3a5c" stop-opacity="0"/></radialGradient><radialGradient id="pool"><stop stop-color="#f3f0c4" stop-opacity=".34"/><stop offset="1" stop-color="#f3f0c4" stop-opacity="0"/></radialGradient>'+'<radialGradient id="glow"><stop stop-color="#f7e2a8" stop-opacity=".6"/><stop offset=".45" stop-color="#f7e2a8" stop-opacity=".22"/><stop offset="1" stop-color="#f7e2a8" stop-opacity="0"/></radialGradient><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#565870"/><stop offset=".55" stop-color="#75738a"/><stop offset="1" stop-color="#96899b"/></linearGradient>'
def flw(x,y,r,c,m='#c2a262'):return ''.join(dot(x+r*.62*math.cos(i*1.257-.3),y+r*.62*math.sin(i*1.257-.3),r*.52,c,K,1) for i in range(5))+dot(x,y,r*.36,m,K,.8)
def tag(n,g):return f'<g id="t-{n}">{g}</g>'
def note2(x,y,c='#5b5965'):return tint(note(x,y),c)
def V(g,deg=0,lt=0,sat=1.):
    def f(m):
        c=m.group(1);r_,g_,b_=[int(c[i:i+2],16)/255 for i in(0,2,4)];h,l,s_=colorsys.rgb_to_hls(r_,g_,b_)
        if s_<.07 or l<.3 or l>.93 or c in('f0d79a','ead9b0','f3d99a','e3b96a'):return m.group(0)
        r_,g_,b_=colorsys.hls_to_rgb((h+deg/360)%1,max(.2,min(.95,l+lt)),min(1,s_*sat));return 'fill="#%02x%02x%02x"'%tuple(round(q*255) for q in(r_,g_,b_))
    return re.sub(r'fill="#([0-9a-f]{6})"',f,g)
def cutw(g,cut,wd=22,c='#dfe8ee',r2=1): # somebody standing in water
    sc_[0]+=1;i=f'sw{sc_[0]}';return f'<clipPath id="{i}"><path d="M-120 -260H120V{-cut}Q0 {-cut+9} -120 {-cut}Z"/></clipPath><g clip-path="url(#{i})">'+g+'</g>'+D_(f"M{-wd} {-cut+1}Q{-wd*.5:.0f} {-cut+7} 0 {-cut+7}Q{wd*.5:.0f} {-cut+7} {wd} {-cut+1}",2,c)+D_(f"M{-wd-9} {-cut+3}Q0 {-cut+17} {wd+9} {-cut+3}",1.4,c)
