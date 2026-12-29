"""Isometric rooms, islands, furniture and the Stage that assembles, shades and saves a picture."""
import os,json
from .people import *
STN=[('#c3bcb8','#9d9499'),('#aeb4b0','#8a908f'),('#b9aeb4','#94899a'),('#cdc4b6','#a69c90'),('#a3a9b5','#7f8594'),('#bdb5a2','#968e80')]
SH={'round':"M-19 0V-42Q-19 -62 0 -62Q19 -62 19 -42V0Z",'gothic':"M-18 0V-40Q-16 -58 0 -72Q16 -58 18 -40V0Z",'shoulder':"M-21 0V-44H-15Q-14 -52 -9 -54Q-6 -64 0 -64Q6 -64 9 -54Q14 -52 15 -44H21V0Z",'square':"M-17 0V-56H17V0Z",
 'heart':"M0 0C-16 -12 -28 -24 -26 -38C-24 -52 -8 -54 0 -42C8 -54 24 -52 26 -38C28 -24 16 -12 0 0Z",'cat':"M-20 0V-44L-21 -66L-10 -56H10L21 -66L20 -44V0Z",'coffin':"M-9 0L-19 -46L-10 -66H10L19 -46L9 0Z",'cloudy':"M-19 0V-40Q-30 -46 -22 -54Q-20 -66 -8 -62Q0 -72 8 -62Q20 -66 22 -54Q30 -46 19 -40V0Z",
 'broken':"M-18 0V-54L-12 -50L-6 -58L0 -48L7 -52L12 -44L18 -46V0Z",'moon':"M-6 0V-14Q-26 -20 -26 -42Q-24 -64 -2 -66Q-12 -56 -10 -42Q-6 -26 14 -26Q20 -26 24 -30Q20 -14 6 -13V0Z",'tiny':"M-11 0V-22Q-11 -34 0 -34Q11 -34 11 -22V0Z",'pot':"M-14 0Q-26 -20 -18 -34H-9Q-12 -44 -4 -46Q0 -54 4 -46Q12 -44 9 -34H18Q26 -20 14 0Z",'fish':"M-14 0L-6 -14Q-22 -26 -20 -44Q-14 -66 2 -68Q18 -62 20 -42Q20 -26 6 -14L14 0Z",'house':"M-18 0V-40L0 -62L18 -40V0Z"}
class World:
    def __init__(s,ox,oy,w,h,seed):s.ox,s.oy,s.w,s.h=ox,oy,w,h;s.bg=[];s.it=[];s.fg=[];s.occ=[];s.r=random.Random(seed)
    def p(s,x,y,z=0):return s.ox+(x-y)*c30,s.oy+(x+y)*.5-z
    def poly(s,pts,f=W,k=K,w=SW):return P("M"+"L".join("%.1f %.1f"%s.p(*q) for q in pts)+"Z",f,k,w,'data-f="1"')
    def fa(s,x,y,z,g):a,b=s.p(x,y,z);return f'<g transform="matrix({c30} .5 0 1 {a:.1f} {b:.1f})">{g}</g>'   # plane along x, y=const
    def fb(s,x,y,z,g):a,b=s.p(x,y,z);return f'<g transform="matrix({c30} -.5 0 1 {a:.1f} {b:.1f})">{g}</g>'  # plane along -y, x=const
    def fl(s,x,y,g,z=0):a,b=s.p(x,y,z);return f'<g transform="matrix({c30} .5 {-c30} .5 {a:.1f} {b:.1f})">{g}</g>'
    def hat(s,x,y,z,d,h,b):
        if b==K or h<8 or d<5:return ''
        o='';n=max(1,int(h/7))
        for i in range(n):
            v=z+3+i*7;l=d*s.r.uniform(.25,.7);y1=y+2
            if v>z+h-2:break
            a=s.p(x,y1,v);e=s.p(x,min(y1+l,y+d-1),v);o+=f"M{a[0]:.1f} {a[1]:.1f}L{e[0]:.1f} {e[1]:.1f}"
        return L(o,K,1)
    def fm(s,x,y,z,g):a,b=s.p(x,y,z);return f'<g transform="matrix({-c30} .5 0 1 {a:.1f} {b:.1f})">{g}</g>'  # plane along +y, x=const
    def box(s,x,y,z,w,d,h,t=W,a=W,b=W):
        return s.poly([(x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h)],a)+s.poly([(x+w,y+d,z),(x+w,y,z),(x+w,y,z+h),(x+w,y+d,z+h)],b)+s.hat(x+w,y,z,d,h,b)+s.poly([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)],t)
    def add(s,x0,x1,y0,y1,g,h=130,m=0):
        s.it.append((x0,x1,y0,y1,h,g));s.occ.append((x0-m,x1+m,y0-m,y1+m))
    def put(s,x,y,g,h=140,r=14,sc=1):
        a,b=s.p(x,y);s.add(x-r,x+r,y-r,y+r,G(g,a,b,sc),h,5)
    def free(s,x,y,r=16):
        a,b=s.p(x,y)
        return 25<a<s.w-25 and 60<b<s.h+70 and all(x+r<=o[0] or x-r>=o[1] or y+r<=o[2] or y-r>=o[3] for o in s.occ)
    def scatter(s,n,fn,x0,x1,y0,y1,r=16,ok=None):
        k=0
        for _ in range(n*60):
            if k>=n:break
            x,y=s.r.uniform(x0,x1),s.r.uniform(y0,y1)
            if s.free(x,y,r) and (not ok or ok(x,y)):s.put(x,y,fn(),r=r-3);k+=1
        return k
    def svg(s):
        I=s.it;n=len(I);bb=[]
        for x0,x1,y0,y1,h,g in I:bb.append((s.p(x0,y1)[0]-25,s.p(x1,y0)[0]+25,s.p(x0,y0)[1]-h,s.p(x1,y1)[1]+8))
        dep=[(i[0]+i[1]+i[2]+i[3]) for i in I];out=[[] for _ in I];deg=[0]*n
        for i in range(n):
            for j in range(i+1,n):
                a,b=bb[i],bb[j]
                if a[1]<b[0] or b[1]<a[0] or a[3]<b[2] or b[3]<a[2]:continue
                A,Bq=I[i],I[j];ab=A[1]<=Bq[0]+1 or A[3]<=Bq[2]+1;ba=Bq[1]<=A[0]+1 or Bq[3]<=A[2]+1
                if ab==ba:ab=dep[i]<=dep[j]
                u,v=(i,j) if ab else (j,i);out[u].append(v);deg[v]+=1
        left=set(range(n));order=[]
        while left:
            z=[i for i in left if deg[i]==0] or [min(left,key=lambda i:(deg[i],dep[i]))]
            i=min(z,key=lambda i:dep[i]);left.discard(i);order.append(i)
            for v in out[i]:deg[v]-=1
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}"><rect width="{s.w}" height="{s.h}" fill="{W}"/>'+''.join(s.bg)+''.join(I[i][5] for i in order)+''.join(s.fg)+'</svg>'
def stool3(w,x,y,k):
    s=shad3(w,[(x-14,y-12,0),(x+18,y-12,0),(x+18,y+20,0),(x-14,y+20,0)]);wd=[('#cbb8a0','#b6a28b','#a3907b'),('#b59f8a','#a08a76','#8d7865'),('#d6c8b2','#c2b299','#ae9d86')][k%3];cu=CU[k%10];a,b=w.p(x,y,28)
    leg=lambda dx,dy,h=22:w.box(x+dx,y+dy,0,5,5,h,*wd)
    if k%5==1: # round, three legs
        cx,cy=w.p(x,y);s+=tube(f"M{cx-4} {cy-20}L{cx-15} {cy-3}",wd[1],7)+tube(f"M{cx+4} {cy-20}L{cx+15} {cy-4}",wd[2],7)+tube(f"M{cx} {cy-18}V{cy+6}",wd[1],7)
        s+=P(f"M{cx-19} {cy-27}V{cy-21}Q{cx} {cy-9} {cx+19} {cy-21}V{cy-27}Z",wd[1],K,w2)+dot(cx,cy-27,19,cu,K,w2,10)
        return s+{1:D_(f"M{cx-9} {cy-30}Q{cx} {cy-24} {cx+9} {cy-30}M{cx} {cy-36}V{cy-18}",1),6:star(cx,cy-27,7,'#e8dfb9')}.get(k%10,'')
    if k in(8,13):
        cx,cy=w.p(x,y)
        if k==8: # little barrel
            s+=O(f"M{cx-16} {cy-26}Q{cx-22} {cy-10} {cx-15} {cy+3}Q{cx} {cy+12} {cx+15} {cy+3}Q{cx+22} {cy-10} {cx+16} {cy-26}Z",wd[1])+D_(f"M{cx-18.6} {cy-16}Q{cx} {cy-5} {cx+18.6} {cy-16}M{cx-18} {cy-4}Q{cx} {cy+7} {cx+18} {cy-4}",2.4,'#77727d')+D_(f"M{cx-7} {cy-18}V{cy+6}M{cx+7} {cy-18}V{cy+6}",1)+dot(cx,cy-26,16.4,wd[0],K,w2,8)+dot(cx,cy-27,12,cu,K,1.4,5.4)
            return s
        for z,cc,q in((0,'#7a88a3',0),(9,'#a5606a',2),(18,'#7f8b78',-1)): # three fat books
            s+=w.box(x-15+q,y-15,z,30,30,9,cc,cc,'#f0e7d6')
            for d in(3,6):p,t=w.p(x+15+q,y+14,z+d),w.p(x+15+q,y-14,z+d);s+=D_("M%.1f %.1fL%.1f %.1f"%(*p,*t),.8)
        c_=w.p(x,y,27);return s+star(c_[0]-1,c_[1],7,'#e8dfb9')
    if k%5==3: # crate
        s+=w.box(x-14,y-14,0,28,28,26,wd[0],wd[1],wd[2]);
        for z in(9,17):p,q,t=w.p(x-14,y+14,z),w.p(x+14,y+14,z),w.p(x+14,y-14,z);s+=D_("M%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*p,*q,*t),1.4)
        c_=w.p(x,y,26);return s+(O(f"M{c_[0]-21} {c_[1]}Q{c_[0]} {c_[1]-17} {c_[0]+21} {c_[1]}Q{c_[0]} {c_[1]+13} {c_[0]-21} {c_[1]}Z",cu,w2)+dot(c_[0],c_[1]-2,1.6,K))
    if k==9: # one leg replaced by books
        s+=leg(-13,-13)+leg(8,-13)+leg(8,8)
        for z,cc in((0,'#a5606a'),(7,'#7a88a3'),(14,'#7f8b78')):s+=w.box(x-15,y+5,z,12,11,7,cc,cc,'#f0e7d6')
    else:
        for dx,dy in((-13,-13),(8,-13),(-13,8),(8,8)):s+=leg(dx,dy)
        if k%5==2:p,q,t=w.p(x-11,y+13,9),w.p(x+13,y+13,9),w.p(x+13,y-11,9);s+=L("M%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*p,*q,*t),K,4.4)+L("M%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*p,*q,*t),wd[0],1.6)
    s+=w.box(x-15,y-15,22,30,30,6,cu,wd[1],wd[2])
    ex={0:lambda:P(f"M{a-9} {b-1}l8 -5l9 4l-8 5Z",'#d9c39c',K,1.2)+D_(f"M{a-7} {b-3}l2 2M{a-1} {b-7}l2 2M{a+6} {b-3}l-2 2",1),2:lambda:heart(a,b,1.1).replace('#111',shade_(cu,-.3)),
        4:lambda:O(f"M{a-20} {b-1}Q{a} {b-20} {a+20} {b-1}Q{a} {b+14} {a-20} {b-1}Z",cu,w2)+D_(f"M{a-20} {b}l-4 3M{a+20} {b}l4 3",2)+dot(a,b-4,1.7,K),5:lambda:D_(f"M{a-12} {b}L{a+4} {b-8}M{a-6} {b+3}L{a+10} {b-5}M{a+1} {b+6}L{a+15} {b-1}",1.8,'#efe8dc'),
        7:lambda:G(O("M-6 0Q-9 -9 0 -8Q9 -9 6 0Q3 4 0 2Q-3 4 -6 0Z",'#a5606a',1.4)+D_("M0 -8l2 -4",1.4)+leaf(1,-9,40,'#8fa088',.5),a,b),8:lambda:G(mon(4),a,b+2,.62),9:lambda:D_(f"M{a-8} {b-2}q8 6 16 0",1.2)}.get(k%10)
    return s+(ex() if ex else '')
def shad3(w,pts,o=.16):return P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in pts)+"Z",'#4b4760','none',0,f'opacity="{o}"')
def wear(w,x,y,H,k):
    p=lambda u,v:w.p(x+u,y+v,H);S='#8a7461';o=''
    def at(u,v,g):a,b=p(u,v);return f'<g transform="matrix({c30} .5 {-c30} .5 {a:.1f} {b:.1f})">{g}</g>'
    o+=[lambda:at(100,14,D_("M0 5C-9 -2 -4 -9 0 -4C4 -9 9 -2 0 5Z",1.5,S)+D_("M-14 0h6M8 0h6",1.4,S)),lambda:at(60,40,P("M-14 0Q-8 -8 2 -5Q14 -8 13 2Q6 9 -4 6Q-14 8 -14 0Z",'#5b5965','none',0,'opacity=".28"')+dot(20,3,2.4,'#5b5965').replace('/>',' opacity=".28"/>')),
      lambda:at(110,30,D_("M0 0h9M0 4h9M0 8h9M2 -2v12M5 -2v12",1.2,S)+D_("M-20 2l4 6l8 -12",1.5,S)),lambda:at(70,30,C(0,0,9,'none',S,1.5)+C(14,6,9,'none',S,1.2)),lambda:at(90,12,star(0,0,8,S).replace('/>',' opacity=".7"/>')+D_("M12 -4l10 9M13 5l9 -9",1.5,S)),
      lambda:at(56,14,D_("M0 0L26 5M4 5L22 9M30 -2l8 8",1.3,S)),lambda:at(108,14,D_("M-6 0Q0 -8 6 0Q0 8 -6 0Z",1.4,S)+dot(0,0,2,S)),lambda:at(64,38,D_("M0 0q4 -8 8 0t8 0t8 0",1.5,S)),lambda:at(30,14,D_("M0 0v9M0 0l6 9v-9M10 0v9h5M10 4h4",1.4,S)),
      lambda:at(80,42,P("M0 0q6 -5 10 1q3 6 -4 6q-8 0 -6 -7Z",'#7e9181','none',0,'opacity=".45"')+P("M16 4q4 -3 6 1q0 4 -4 3Z",'#8f7a9b','none',0,'opacity=".45"')),lambda:at(24,42,D_("M0 0h10v6h-10ZM2 0v6M5 0v6M8 0v6",1,S)),
      lambda:at(96,40,D_("M0 0l5 -7l5 7M2 -2h6M14 -7v7M14 -7q7 1 0 4q8 2 0 3",1.4,S)),lambda:at(52,20,D_("M0 0a6 6 0 1 1 6 6M20 -4l-5 10",1.4,S))][k%13]()
    f=''
    if k%4==1:o+=w.fa(x,y+56,H,P("M54 0V15H102V0Z",'#c2ae95',K,1.5)+dot(78,8,2.4,'#c2a262',K,1.2)+(D_("M92 0q3 6 -1 9",1.6,'#a5606a') if k==5 else ''))
    if k%4==3:o+=w.fa(x,y+56,H,dot(36,10,3.4,'#c9a3ac',K,1.1)+dot(118,9.6,2.8,'#a9c0a4',K,1.1))
    return o
def shad(w,pts,o=.16):return P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in pts)+"Z",'#4b4760','none',0,f'opacity="{o}"')
def TRAIL(w): # somebody walked through the ink
    P_=[(405,972),(433,996),(470,1012),(505,1043),(545,1058),(580,1083),(613,1094),(648,1118),(676,1130)];o='';q=[]
    for (x0,y0),(x1,y1) in zip(P_,P_[1:]):q+=[(x0,y0,x1,y1),((x0+x1)/2,(y0+y1)/2,x1,y1)]
    for i,(X,Y,x1,y1) in enumerate(q):
        fx=lambda a,b:(((a-700)/c30+(b-400)*2)/2,((b-400)*2-(a-700)/c30)/2)
        u,v=fx(X,Y);u1,v1=fx(x1,y1);an=math.degrees(math.atan2(v1-v,u1-u))+90
        g=C(0,2.6,4.6,'#5f6590','none',0,4)+C(-5,-3.4,1.9,'#5f6590','none',0,2.5)+C(0,-5.4,2,'#5f6590','none',0,2.8)+C(5,-3.4,1.9,'#5f6590','none',0,2.5)
        o+=w.fl(u,v,G(G(g,6 if i%2 else -6,0),0,0,1,1,an)).replace('/>',f' opacity="{.95-i*.028:.2f}"/>')
    return o
PQ=lambda w,pts,f,o=1:P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in pts)+"Z",f,'none',0,f'data-f="1" opacity="{o}"')
CSS='<style>path{stroke-linecap:round;stroke-linejoin:round}</style>'
INKS=dict(k='#6c6a78',w='#f3eee5',z='#77707f',S='#f7eee3',H='#6b5d57',T='#8d95a9',A='#8d95a9',a='#efe8dc')
WEB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','web')
def write(name,svg):
    with open(os.path.join(WEB,name),'w') as f:f.write(svg)
def save(name,g,defs=DEFS):
    """draw the finished picture with the pencil, write web/levels/<name>.svg, return where every tag() sits"""
    d,b=vectorize(dye(g,INKS).replace('<rect width="1400" height="1330" fill="#fff"/>',''),2300,2230,defs)
    write(f'levels/{name}.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 1330">{CSS}{d}{b}</svg>')
    return {k[2:]:dict(x=round((v[0]+v[2])/2),y=round((v[1]+v[3])/2),rx=round((v[2]-v[0])/2),ry=round((v[3]-v[1])/2)) for k,v in IDS.items() if k.startswith('t-')}
class Stage:
    def __init__(s,D=770,seed=5,edge=26):
        s.D,s.E=D,edge;s.w=World(700,400,1400,1330,seed);s.r=s.w.r;s.FS=[];s.AO=[];s.floor=''
    def sky(s,moon=1,n=260):
        r=s.r;b='<rect x="-900" y="-900" width="3200" height="3130" fill="url(#sky)"/>'
        for _ in range(n):b+=star(r.uniform(-300,1700),r.uniform(-250,1580),r.choice([2,2,3,4,6]),'#efe6cf').replace('/>',' opacity=".85"/>')
        return b
    def rock(s,c='#a59c98',hang=()):
        w,r,D=s.w,s.r,s.D;L0,R0,F0=w.p(0,D),w.p(D,0),w.p(D,D);n=15;pts=[];ed=[];E=s.E-26
        for i in range(n+1):
            t=i/n;x=L0[0]+(R0[0]-L0[0])*t;e=E+((L0[1]+(F0[1]-L0[1])*(t*2)) if t<.5 else (F0[1]+(R0[1]-F0[1])*(t*2-1)));ed.append(e)
            pts.append((x,e+34+(70*math.sin(math.pi*t)+18)*(1 if i%2 else .45)+r.uniform(-8,8)))
        b=P(f"M{L0[0]} {L0[1]}L"+"L".join("%.0f %.0f"%p for p in pts)+f"L{R0[0]} {R0[1]}L{F0[0]} {F0[1]}Z",c);RK=Polygon([L0,*pts,R0,F0]).buffer(0)
        def rp(q,f,o):
            d=geo(Polygon(q).buffer(0).intersection(RK));return P(d,f,'none',0,f'data-f="1" opacity="{o}"') if d else ''
        for i in range(n):
            (xa,ya),(xb,yb)=pts[i],pts[i+1];mx=(xa+xb)/2;my=(ed[i]+ed[i+1])/2+44+20*(i%3)
            b+=rp([(xa,ya),(xb,yb),(xb,ed[i+1]+26),(mx,my)],SHC,[.2,.08,.15,.05][i%4])
            if i%2:b+=rp([(xa,ed[i]+26),(mx,my),(xa,ya)],'#fff6df',.14)
        b+=rp([L0,F0,R0,(R0[0],R0[1]+52+E),(F0[0],F0[1]+56+E),(L0[0],L0[1]+52+E)],SHC,.2)+rp([F0,*pts[8:],R0],'#5b5670',.18)
        for i in range(1,n):
            x,y=pts[i]
            for q in(-2,-1,1,2):
                if y-22-abs(q)*9>ed[i]+44:b+=L(f"M{x+q*13:.0f} {y-22-abs(q)*9:.0f}l{r.uniform(4,10):.0f} -{r.uniform(12,24):.0f}",K,1.1)
        for i,g in hang:b+=G(g,pts[i][0],pts[i][1]-14)
        return b
    def cast(s,g,a,b):s.FS.append(translate(fall(g),a,b))
    def soft(s,x,y,q):s.AO.append(s.w.fl(x,y,C(0,0,q,'url(#soft)','none',0)))
    def pt(s,u,v,z):p=s.w.p(u,v);return p[0]+LX*z,p[1]+LY*z
    def cbox(s,x,y,ww,d,h,z=0,legs=0):
        q=lambda z_:[s.pt(u,v,z_) for u,v in((x,y),(x+ww,y),(x+ww,y+d),(x,y+d))]
        if legs:
            s.FS.append(Polygon(q(h)))
            for a,c in((x+3,y+3),(x+ww-10,y+3),(x+3,y+d-10),(x+ww-10,y+d-10)):s.FS.append(Polygon([s.pt(a,c+7,0),s.pt(a+7,c,0),s.pt(a+7,c,h),s.pt(a,c+7,h)]).buffer(1))
        else:s.FS.append(Polygon(q(z)).union(Polygon(q(h))).convex_hull)
        s.AO.append(s.w.fl(x+ww/2,y+d/2,C(0,0,ww*.62+12,'url(#soft)','none',0,d*.95+12)))
    def put(s,x,y,g,h=150,rr=13,sc=1,shadow=1,z=0):
        a,b=s.w.p(x,y);g=G(g,0,-z)if z else g
        if shadow:s.cast(G(g,sc=sc) if sc!=1 else g,a,b);s.soft(x,y,rr*2.1+8)
        s.w.add(x-rr,x+rr,y-rr,y+rr,G(g,a,b,sc),h+z,3)
    def top(s,quad,items,o=.24):
        """things standing on a flat top: list of (a,b,g) in screen space; returns shadows+things"""
        ss=[translate(affine_transform(fall(g),[.8,0,0,.8,0,0]),a,b) for a,b,g in items]
        return (sh_path(unary_union(ss).intersection(Polygon(quad).buffer(-1)),o) if ss else '')+''.join(G(g,a,b) for a,b,g in items)
    def table(s,x,y,top,TW=156,TD=56,H=76,tk=0,cloth='',mid=''):
        w=s.w;leg=7;s.cbox(x,y,TW,TD,H,legs=1);g=''
        for a,c in((x+3,y+3),(x+TW-leg-3,y+3)):g+=w.box(a,c,0,leg,leg,H-7,WD1,WD2,WD3)
        g+=mid
        for a,c in((x+3,y+TD-leg-3),(x+TW-leg-3,y+TD-leg-3)):g+=w.box(a,c,0,leg,leg,H-7,WD1,WD2,WD3)
        g+=w.box(x,y,H-8,TW,TD,8,'#d3c2ab',WD2,WD3)
        for i in range(3):p,q=w.p(x+8+i*20,y+12+i*16,H),w.p(x+60+i*30,y+12+i*16,H);g+=L("M%.1f %.1fL%.1f %.1f"%(*p,*q),'#a3907b',.9)
        if tk is not None:g+=wear(w,x,y,H,tk)
        g+=L('M'+'L'.join('%.1f %.1f'%w.p(*q) for q in((x+1.5,y+TD-2.5,H),(x+TW-2,y+TD-2.5,H),(x+TW-2,y+2,H))),'#f3e8d4',1.3)+cloth
        g+=s.top([w.p(*q) for q in((x,y,H),(x+TW,y,H),(x+TW,y+TD,H),(x,y+TD,H))],[(*w.p(x+u,y+v,H),q) for u,v,q in sorted(top,key=lambda t:t[0]+t[1])])
        w.add(x,x+TW,y,y+TD,g,130,3)
    def seat(s,x,y,k,g='',hh=165):
        s.cbox(x-14,y-14,28,28,28)
        s.w.add(x-15,x+15,y-15,y+15,stool3(s.w,x,y,k)+(G(g,*s.w.p(x,y)) if g else ''),hh,1)
        if g:s.cast(g,*s.w.p(x,y))
    def finish(s,name,trail='',floor=None,extra=''):
        w,D=s.w,s.D;fl=floor or Polygon([w.p(*q) for q in((3,3),(D,3),(D,D),(3,D))])
        w.bg.append(''.join(s.AO)+sh_path(unary_union([g.buffer(0) for g in s.FS]).intersection(fl),.25)+trail)
        s.targets=save(name,w.svg(),DEFS+extra);return s.targets
class Case:
    """a shelf unit; side 'a' runs along x with its front towards +y, side 'b' runs along y with its front towards +x"""
    def __init__(s,st,side,x,y,l,h,rows,dp=26,wood=('#a08672','#8d7564','#7b6558'),z0=0):
        s.st,s.w,s.r=st,st.w,st.r;s.side,s.x,s.y,s.l,s.h,s.rows,s.dp,s.wd,s.z0=side,x,y,l,h,rows,dp,wood,z0
    def q(s,u,d,z):return (s.x+u,s.y+d,z+s.z0) if s.side=='a' else (s.x+d,s.y+u,z+s.z0)
    def pl(s,pts,c,k=K,w=1.5):return s.w.poly([s.q(*p) for p in pts],c,k,w)
    def sh(s,pts,o):return PQ(s.w,[s.q(*p) for p in pts],SHC,o)
    def bx(s,u,d,z,lu,ld,h,t,a,b):
        q=s.q
        front=s.pl([(u,d+ld,z),(u+lu,d+ld,z),(u+lu,d+ld,z+h),(u,d+ld,z+h)],a);end_=s.pl([(u+lu,d+ld,z),(u+lu,d,z),(u+lu,d,z+h),(u+lu,d+ld,z+h)],b);tp=s.pl([(u,d,z+h),(u+lu,d,z+h),(u+lu,d+ld,z+h),(u,d+ld,z+h)],t)
        return front+end_+tp
    def lt(s,p,z,g):a=s.q(p,s.dp-3,z);return s.w.fa(*a,g) if s.side=='a' else s.w.fm(*a,g)
    def book(s,u,bw,bh,z,c,k,side=True,d0=6):
        d1=s.dp-3;lite=sum(int(c[i:i+2],16) for i in(1,3,5))>480;ic='#5b5560' if lite else '#efe4cf'
        o=s.pl([(u+bw,d1,z),(u+bw,d0,z),(u+bw,d0,z+bh),(u+bw,d1,z+bh)],shade_(c,-.22),K,1.1) if side else ''
        o+=s.pl([(u,d0,z+bh),(u+bw,d0,z+bh),(u+bw,d1,z+bh),(u,d1,z+bh)],'#efe6d6',K,1.1)+s.pl([(u,d1,z),(u+bw,d1,z),(u+bw,d1,z+bh),(u,d1,z+bh)],c,K,1.3)
        ln=lambda *zs:D_(''.join("M%.1f %.1fL%.1f %.1f"%(*s.w.p(*s.q(u+1.2,d1,z+bh*f)),*s.w.p(*s.q(u+bw-1.2,d1,z+bh*f))) for f in zs),1.3,ic)
        m=bw/2;t=k%9
        if t==0:o+=ln(.86,.78)
        elif t==1:o+=ln(.88,.12)+(s.lt(u,z,star(m,-bh*.55,min(4.4,m-1),ic)) if bw>8 else '')
        elif t==2:o+=s.lt(u,z,P(f"M{bw*.2:.1f} {-bh*.8:.1f}h{bw*.6:.1f}v{bh*.32:.1f}h-{bw*.6:.1f}Z",'#f3ece0',K,.8))
        elif t==3:o+=ln(.9,.3,.24,.18)
        elif t==4:o+=s.lt(u,z,''.join(dot(m,-bh*f,1.3,ic) for f in(.8,.62,.44,.26)))
        elif t==5:o+=ln(.8)+(s.lt(u,z,dot(m,-bh*.45,min(4,m-1.3),'none',ic,1.2)) if bw>8 else '')
        elif t==6:o+=s.lt(u,z,D_(f"M{m} {-bh*.85:.1f}V{-bh*.2:.1f}",1.6,ic))
        elif t==7:o+=ln(.7,.62,.54)
        return o
    def row(s,u0,u1,z,hm,gags):
        """fill one compartment; gags = [(u,width,svg)] stand in for books"""
        r=s.r;o='';u=u0+2;gs=sorted(gags,key=lambda g:g[0]);sha=[]
        def item(g):
            a,b=s.w.p(*s.q(g[0],s.dp*.55,z));return G(g[2],a,b)
        while u<u1-5:
            if gs and u+6>gs[0][0]-gs[0][1]/2:
                g=gs.pop(0);o+=item(g);u=max(u,g[0]+g[1]/2);continue
            lim=gs[0][0]-gs[0][1]/2 if gs else u1-2;x=r.random()
            if x<.05 and u+16<lim:u+=r.uniform(5,11);continue
            if x<.13 and u+34<lim: # a lying pile
                zz=z
                for i in range(r.randint(2,3)):
                    bh=r.uniform(6,9);bl=r.uniform(24,31);c=r.choice(BC);o+=s.bx(u+r.uniform(0,3),6,zz,bl,s.dp-9,bh,shade_(c,.12),c,'#efe6d6');zz+=bh
                u+=36;continue
            bw=r.uniform(6.5,13.5);bh=hm*r.uniform(.6,.9)
            if u+bw>lim:
                if gs:u=lim;
                else:break
                continue
            o+=s.book(u,bw,bh,z,r.choice(BC),r.randrange(9));u+=bw+.5
        for g in gs:o+=item(g)
        return o
    def draw(s,gags={},cell=100,topper=[]):
        W1,W2,W3=s.wd;l,h,dp=s.l,s.h,s.dp;n=max(1,round(l/cell));cw=(l-7)/n;base=9;rh=(h-base-7)/s.rows
        o=''
        back=[(0,1,0),(l,1,0),(l,1,h),(0,1,h)];o+=s.pl(back,'#74635a')+s.pl([(0,0,0),(0,dp,0),(0,dp,h),(0,0,h)],shade_(W1,-.12))
        o+=s.bx(0,0,0,l,dp,base,W1,W2,W3)
        for i in range(s.rows):
            z=base+i*rh
            o+=s.sh([(7,1,z),(l-7,1,z),(l-7,1,z+rh*.5),(7,1,z+rh*.5)],.12)+s.sh([(7,1,z+rh-16),(l-7,1,z+rh-16),(l-7,1,z+rh),(7,1,z+rh)],.35)
            for c in range(n):
                u=c*cw;o+=s.bx(u,2,z,7,dp-2,rh-5,W1,W2,W3)
                o+=s.row(u+7,u+cw,z,rh-7,gags.get((i,c),[]))
            o+=s.bx(l-7,2,z,7,dp-2,rh-5,W1,W2,W3)
            # the shelf above throws a shadow on what stands below it
            o+=s.sh([(7,dp-3,z+rh-14),(l-7,dp-3,z+rh-14),(l-7,dp-3,z+rh-5),(7,dp-3,z+rh-5)],.2)
            o+=s.bx(0,0,z+rh-5,l,dp,5,W1,W2,W3)
        o+=s.bx(-4,-0,h,l+8,dp+5,8,shade_(W1,.16),W2,W3)
        quad=[s.w.p(*s.q(u,d,h+8)) for u,d in((-4,0),(l+4,0),(l+4,dp+5),(-4,dp+5))]
        o+=s.st.top(quad,[(*s.w.p(*s.q(u,d,h+8)),g) for u,d,g in topper])
        # end panel decoration
        a=s.q(l,dp,0)
        if s.side=='a':o+=s.w.fb(*a,P(f"M5 -14V{-h+18}Q{dp/2} {-h+6} {dp-5} {-h+18}V-14Z",'none',K,1.2)+star(dp/2,-h*.62,6,'#d9c39c')+dot(dp/2,-h*.36,3,'#d9c39c',K,.9))
        return o
def openbig(st,x,y,bw,bd,inside):
    w=st.w;o=w.box(x-7,y-7,0,bw+14,bd+14,6,'#8a5f6c','#6f4c58','#5f4250');st.cbox(x-7,y-7,bw+14,bd+14,22)
    for s_ in(0,1):
        x0=x+s_*bw/2;o+=w.box(x0,y,6,bw/2,bd,16,'#f3ece0','#e3d8c6','#d3c7b4')
        for z in(9.5,13,16.5,19):p,q=w.p(x0+1,y+bd,z),w.p(x0+bw/2-1,y+bd,z);o+=L("M%.1f %.1fL%.1f %.1f"%(*p,*q),'#a99c8a',.9)
    for z in(10,14,18):p,q=w.p(x+bw,y+bd-1,z),w.p(x+bw,y+1,z);o+=L("M%.1f %.1fL%.1f %.1f"%(*p,*q),'#a99c8a',.9)
    a,b,c,d=[w.p(*q) for q in((x+bw/2-14,y,22.2),(x+bw/2+12,y,22.2),(x+bw/2+12,y+bd,22.2),(x+bw/2-14,y+bd,22.2))]
    o+=P("M"+"L".join("%.1f %.1f"%q for q in(a,b,c,d))+"Z",SHC,'none',0,'opacity=".14" data-f="1"')+L("M%.1f %.1fL%.1f %.1f"%(*w.p(x+bw/2,y,22),*w.p(x+bw/2,y+bd,22)),K,1.8)
    return o+inside
def ext3(w,x,y,z,shape,t,fc,sd,face='',side='a'):
    """a flat shape cut from thick stone; side a: front to +y, side b: front to +x"""
    M=(lambda k:w.fa(x,y+k,z,'@')) if side=='a' else (lambda k:w.fm(x+k,y,z,'@'))
    polys_=[sil(M(k).replace('@',P(shape,W,'none',0))) for k in [t*i/8 for i in range(9)]]
    body=unary_union(polys_).buffer(.6,2).buffer(-.4,2).simplify(.55)
    return P(geo(body),sd,K,2,'data-f="1"'),M(t).replace('@',P(shape,fc,K,1.8,'data-f="1"')+face),body
def cross(k):return ["M-5 0V-34H-19V-45H-5V-66H5V-45H19V-34H5V0Z","M-4.500 0V-30Q-20 -26 -19 -40Q-20 -52 -5 -48V-66H5V-48Q20 -52 19 -40Q20 -26 4.500 -30V0Z".replace('.500','.5')][k%2]
def mot(k):
    d=lambda q,w_=1.5:D_(q,w_,ik)
    return [lambda:d("M-7 -40Q-9 -50 0 -50Q9 -50 7 -40L4 -37V-33H-4V-37ZM-3 -43h.1M3 -43h.1M-9 -43Q-17 -50 -16 -36M9 -43Q17 -50 16 -36",1.6)+dot(-3,-43,1.7,ik)+dot(3,-43,1.7,ik),
     lambda:d("M-7 -48H7M-7 -30H7M-5 -48Q-5 -41 0 -39Q5 -37 5 -30M5 -48Q5 -41 0 -39Q-5 -37 -5 -30",1.6)+P("M-3 -31L0 -36L3 -31Z",ik,'none',0),
     lambda:d("M0 -28V-47M0 -47Q-14 -52 -13 -32M0 -47Q-8 -49 -7 -32M0 -47Q14 -52 13 -32M0 -47Q8 -49 7 -32M0 -47Q-3 -44 -2 -34",1.5),
     lambda:d("M-10 -40Q0 -50 10 -40Q0 -30 -10 -40ZM0 -49v-4M-8 -47l-3 -3M8 -47l3 -3",1.5)+dot(0,-40,3,ik),
     lambda:d("M-8 -34L8 -46M8 -34L-8 -46",2)+''.join(dot(a,b,2,ik) for a,b in((-8,-34),(8,-46),(8,-34),(-8,-46)))+d("M-4 -50q4 -4 8 0v3h-8Z"),
     lambda:d("M-9 -33Q-11 -44 -2 -45L5 -48L8 -44L6 -36Q2 -31 -9 -33ZM5 -48l2 -5M8 -44l5 -2")+dot(3,-42,1.2,ik),
     lambda:d("M0 -30V-44M0 -44a5 5 0 1 0 .1 0M0 -33h6M0 -37h4",2),
     lambda:d("M-12 -33H12M-12 -33Q-13 -47 0 -47Q13 -47 12 -33M0 -47v-3M0 -33v9q3 3 5 0",1.5),
     lambda:d("M-4 -46q-6 4 -2 9t10 2t2 -10t-10 -1M-8 -50l2 4M8 -52l-3 5M-13 -40h5M9 -36h5",1.4),
     lambda:d("M-9 -38Q0 -46 9 -38Q0 -30 -9 -38ZM9 -38l6 -5v10Z")+dot(-5,-39,1.1,ik),
     lambda:P("M-3 -50A9 9 0 1 0 7 -36A10 10 0 0 1 -3 -50Z",ik,'none',0)+star(5,-46,3,ik)+star(9,-40,2,ik),
     lambda:d("M-7 -32V-46L2 -49V-35M-10 -31a3 2.500 0 1 0 .1 0M-1 -34a3 2.500 0 1 0 .1 0".replace('.500','.5'),1.6),
     lambda:d("M-6 -50V-32Q0 -28 6 -32V-50M-6 -44H6M-9 -50H9M0 -50v-4",1.5),
     lambda:d("M0 -30Q-10 -34 -8 -42Q-6 -48 0 -42Q6 -48 8 -42Q10 -34 0 -30Z",1.6)+d("M-1 -42l3 3l-3 3l2 4",1.2)][k%14]()
def lines(n,y0=-22,wd=11):return D_(''.join(f"M-{wd-(i%2)*3} {y0+i*6}H{wd-(i%3)*2}" for i in range(n)),1.2,'#8b838a')
def bunting(p,q,n,k0,sag=26):
    o='';pts=[]
    for i in range(n+1):t=i/n;pts.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t+sag*4*t*(1-t)))
    o+=L("M"+"L".join("%.1f %.1f"%a for a in pts),K,1.6)
    for i in range(n):
        a,b=pts[i],pts[i+1];an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));o+=G(flag(k0+i),(a[0]+b[0])/2,(a[1]+b[1])/2-1,1,1,round(an,1))
    return o
class Lv(Stage):
    def K(s,n,x,y,add='',pre='',h=150,rr=13,z=0,shadow=1,sc=1,fn=None,**k):
        g=pre+(fn(n,**k) if fn else kid(n,**k))+add;s.put(x,y,g,h,rr,sc,shadow,z)
    def at(s,x,y,z,g,dx=0,dy=0,sc=1,fl=1,rot=0):a,b=s.w.p(x,y,z);return G(g,a+dx,b+dy,sc,fl,rot)
    def bits_(s,L_):
        for x,y,g in L_:
            if s.w.free(x,y,5):s.put(x,y,g,60,6)
            else:print('no room',x,y)
    def quad(s,x,y,ww,d,z):return [s.w.p(*q) for q in((x,y,z),(x+ww,y,z),(x+ww,y+d,z),(x,y+d,z))]
    def solid(s,x,y,ww,d,h,t,a,b,items=(),front='',side='',z=0,extra='',hh=90,m=2):
        """box with things on top; items (u,v,svg)"""
        w=s.w;s.cbox(x,y,ww,d,z+h,z);g=w.box(x,y,z,ww,d,h,t,a,b)
        if front:g+=w.fa(x,y+d,z,front)
        if side:g+=w.fb(x+ww,y+d,z,side)
        g+=s.top(s.quad(x,y,ww,d,z+h),[(*w.p(x+u,y+v,z+h),q) for u,v,q in sorted(items,key=lambda t:t[0]+t[1])])+extra
        w.add(x,x+ww,y,y+d,g,h+z+hh,m)
    def room(s,floor,wl,wr,edge=('#aa9ea6','#94899a'),rock='#a39a9c',hang=(),Z=300,moon=(1290,150,50),beam=(W1,W2,W3),lip='#e6dcd6'):
        w,r,D=s.w,s.r,s.D;X,Y,q_=moon;b=s.sky()+C(X,Y,q_*3.4,'url(#glow)','none',0).replace('/>',' opacity=".6"/>')+dot(X,Y,q_,'#efe3c4',K,1.8)+dot(X-q_*.32,Y-q_*.28,q_*.16,'#e2d3ae')+dot(X+q_*.28,Y+q_*.32,q_*.22,'#e2d3ae')+dot(X+q_*.44,Y-q_*.36,q_*.1,'#e2d3ae')
        b+=s.rock(rock,hang)
        for a in((0,D,D,D,edge[0]),(D,D,D,0,edge[1])):
            b+=w.poly([(a[0],a[1],0),(a[2],a[3],0),(a[2],a[3],-26),(a[0],a[1],-26)],a[4]);o=''
            for i in range(1,14):t=i/14;x=a[0]+(a[2]-a[0])*t;y=a[1]+(a[3]-a[1])*t;o+="M%.1f %.1fL%.1f %.1f"%(*w.p(x,y,-26 if i%2 else -13),*w.p(x,y,-13 if i%2 else 0))
            b+=D_(o+"M%.1f %.1fL%.1f %.1f"%(*w.p(a[0],a[1],-13),*w.p(a[2],a[3],-13)),1.3)
        b+=floor(w,r,D)+w.poly([(0,0,0),(D,0,0),(D,0,Z),(0,0,Z)],wr)+w.poly([(0,0,0),(0,D,0),(0,D,Z),(0,0,Z)],wl)
        TT=22;b+=w.poly([(0,0,Z),(D,0,Z),(D,-TT,Z),(-TT,-TT,Z),(-TT,D,Z),(0,D,Z)],lip)+w.poly([(D,0,0),(D,-TT,0),(D,-TT,Z),(D,0,Z)],shade_(wr,-.2))+w.poly([(0,D,0),(-TT,D,0),(-TT,D,Z),(0,D,Z)],shade_(wl,.12))
        s.ao=PQ(w,[(0,0,0),(D,0,0),(D,150,0),(0,150,0)],'url(#aoR)',.999)+PQ(w,[(0,0,0),(0,D,0),(150,D,0),(150,0,0)],'url(#aoL)',.999)+PQ(w,[(0,0,0),(0,230,0),(0,230,Z),(0,0,Z)],'url(#aoC1)',.999)+PQ(w,[(0,0,0),(170,0,0),(170,0,Z),(0,0,Z)],'url(#aoC2)',.999)
        w.bg.append(b);s.beam=PQ(w,[(0,0,286),(0,D,286),(0,D,270),(0,0,270)],SHC,.2)+PQ(w,[(0,0,286),(D,0,286),(D,0,270),(0,0,270)],SHC,.2)+w.box(0,0,286,11,D,14,*beam)+w.box(0,0,286,D,11,14,*beam)
    def shadeup(s):s.w.bg.append(s.ao+s.beam)
    def land(s,top,edge,E=58,blobs=(),tuft='#6f7a64',lip='#7f8b72',rock='#9c938f',hang=(),moon=(700,120,74),side=(),side2=(),path=None,pc=('#d3c8b8','#e3dacb','#c2b6ab'),ntuft=170,sky=None):
        w,r,D=s.w,s.r,s.D;X,Y,q_=moon;b=s.sky(n=300)+C(X,Y,q_*3.2,'url(#glow)','none',0).replace('/>',' opacity=".55"/>')+dot(X,Y,q_,'#efe3c4',K,1.8)+dot(X-q_*.32,Y-q_*.28,q_*.16,'#e2d3ae')+dot(X+q_*.28,Y+q_*.32,q_*.22,'#e2d3ae')+dot(X+q_*.44,Y-q_*.36,q_*.1,'#e2d3ae')+s.rock(rock,hang)
        for a in((0,D,D,D,edge[0]),(D,D,D,0,edge[1])):
            b+=w.poly([(a[0],a[1],0),(a[2],a[3],0),(a[2],a[3],-E),(a[0],a[1],-E)],a[4]);F=w.fa if a[1]==a[3] else w.fb;X0=(0,D) if a[1]==a[3] else (D,D)
            for i in range(30):b+=F(*X0,0,G(dot(0,0,r.uniform(1.6,4.4),r.choice([shade_(a[4],.2),shade_(a[4],-.2),shade_(a[4],.35)]),K if i%3==0 else 'none',1),r.uniform(10,760),r.uniform(16,E-6)))
            b+=F(*X0,0,P("M0 0H770V7"+''.join(f"Q{770-i*20-10} {r.uniform(9,16):.0f} {770-i*20-20} {r.uniform(5,9):.0f}" for i in range(38))+"L0 7Z",lip,K,1.3,'data-f="1"'))
        for x,g in side:b+=w.fa(x,D,0,g)
        for u,g in side2:b+=w.fb(D,D-u,0,g)
        b+=w.poly([(0,0,0),(D,0,0),(D,D,0),(0,D,0)],top)
        for _ in range(46 if blobs else 0):x,y=r.uniform(20,D-60),r.uniform(20,D-60);b+=w.fl(x,y,P("M0 0Q20 -14 44 -4Q62 4 48 22Q22 34 4 22Q-14 12 0 0Z",r.choice(blobs),'none',0,f'data-f="1" opacity="{r.uniform(.3,.6):.2f}"'))
        s.path=path
        if path is not None:
            s.path=pl=path.intersection(sbox(2,2,D-2,D-2));b+=P(geo(s.proj(pl).simplify(1.6)),pc[0],K,1.4,'data-f="1"');c1=c2=''
            for i in range(520):
                x,y=r.uniform(6,764),r.uniform(6,764)
                if pl.contains(Point(x,y).buffer(8)):
                    q=r.uniform(5,9);X,Y=w.p(x,y);st=f"M{X-q:.1f} {Y:.1f}q{q*.3:.1f} {-q*.62:.1f} {q:.1f} {-q*.58:.1f}t{q*.95:.1f} {q*.6:.1f}q{-q*.3:.1f} {q*.6:.1f} {-q:.1f} {q*.56:.1f}t{-q*.95:.1f} {-q*.58:.1f}Z"
                    if i%2:c1+=st
                    else:c2+=st
            b+=P(c1,pc[1],'#8b838a',.8,'data-f="1"')+P(c2,pc[2],'#8b838a',.8,'data-f="1"')
        gr=''
        for _ in range(ntuft):
            x,y=r.uniform(10,D-10),r.uniform(10,D-10)
            if s.path is None or not s.path.contains(Point(x,y)):X,Y=w.p(x,y);gr+=f"M{X-3:.0f} {Y:.0f}l-2 -6M{X:.0f} {Y:.0f}v-8M{X+3:.0f} {Y:.0f}l2 -6"
        w.bg.append(b+(D_(gr,1.1,tuft) if gr else ''))
    def proj(s,g):return affine_transform(g,[c30,-c30,.5,.5,700,400])
    def frame(s,wall,u,z,ww,hh,c,inner,bgc='#efe4cf',name=None):
        """a picture on wall 'a' (right) or 'b' (left); inner drawn with origin bottom middle"""
        m=1 if wall=='a' else -1;i=f'fr{len(s.w.bg)}_{int(u)}_{int(z)}';b=6
        g=slab(0,-hh,ww,0,5,c,P(f"M{b} {-hh+b}H{ww-b}V{-b}H{b}Z",bgc,K,1.4,'data-f="1"')+f'<clipPath id="{i}"><path d="M{b} {-hh+b}H{ww-b}V{-b}H{b}Z"/></clipPath><g clip-path="url(#{i})">'+G(inner,ww/2,-b,1,m)+'</g>'+L(f"M{b} {-hh+b}H{ww-b}V{-b}H{b}Z",K,1.5),side=shade_(c,-.25),top=shade_(c,.2),m=m)
        g=tag(name,g) if name else g;s.w.bg.append(s.w.fa(u,0,z,g) if wall=='a' else s.w.fm(0,u,z,g))
def tiles(c,d,m='#8a7a70',T=55,crack=()):
    def f(w,r,D):
        b=w.poly([(0,0,0),(D,0,0),(D,D,0),(0,D,0)],c);da=mo='';n=int(D/T)
        for i in range(n):
            for j in range(n):
                pa="M"+"L".join("%.0f %.0f"%w.p(*p) for p in((i*T,j*T),(i*T+T,j*T),(i*T+T,j*T+T),(i*T,j*T+T)))+"Z"
                if (i+j)%2:da+=pa
                if r.random()<.22:mo+=pa
        return b+P(da,d,'none',0,'data-f="1" opacity=".62"')+P(mo,m,'none',0,'data-f="1" opacity=".12"')+D_(''.join("M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f"%(*w.p(i*T,0),*w.p(i*T,D),*w.p(0,i*T),*w.p(D,i*T)) for i in range(1,n)),.9)+''.join(D_("M%.0f %.0fl12 5l6 -3l10 7"%w.p(*q),1) for q in crack)
    return f
def glass(w,x,y,ww,d,z,h):
    q=lambda *p:"M"+"L".join("%.1f %.1f"%w.p(*a) for a in p)+"Z"
    return P(q((x,y+d,z),(x+ww,y+d,z),(x+ww,y+d,z+h),(x,y+d,z+h)),'#dfe9ee',K,1.6,'data-f="1" opacity=".26"')+P(q((x+ww,y+d,z),(x+ww,y,z),(x+ww,y,z+h),(x+ww,y+d,z+h)),'#cfdde6',K,1.6,'data-f="1" opacity=".3"')+w.poly([(x,y,z+h),(x+ww,y,z+h),(x+ww,y+d,z+h),(x,y+d,z+h)],'none',K,1.7)+w.poly([(x,y+d,z),(x+ww,y+d,z),(x+ww,y+d,z+h),(x,y+d,z+h)],'none',K,1.7)+w.poly([(x+ww,y+d,z),(x+ww,y,z),(x+ww,y,z+h),(x+ww,y+d,z+h)],'none',K,1.7)+D_("M%.0f %.0fl14 -20M%.0f %.0fl8 -12"%(w.p(x+ww*.2,y+d,z+h*.5)[0],w.p(x+ww*.2,y+d,z+h*.5)[1],w.p(x+ww*.3,y+d,z+h*.5)[0],w.p(x+ww*.3,y+d,z+h*.5)[1]+6),2,'#f3f7f8')
def table3(S,x,y,ww,d,h,t,a,b,items=(),hh=90,z=0,extra=''):
    w=S.w;S.cbox(x,y,ww,d,h,legs=1);g=''.join(w.box(x+u,y+v,0,7,7,h-6,t,a,b) for u,v in((3,3),(ww-10,3),(3,d-10),(ww-10,d-10)))+w.box(x,y,h-6,ww,d,6,t,a,b)
    w.add(x,x+ww,y,y+d,g+S.top(S.quad(x,y,ww,d,h),[(*w.p(x+u,y+v,h),q) for u,v,q in sorted(items,key=lambda t:t[0]+t[1])])+extra,h+hh,2)
