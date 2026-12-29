"""Willow, the ten regulars, the thirteen classmates, their clothes, hats and poses."""
from .things import *
BT={'n':(1,1,1),'tall':(1,1.42,.96),'small':(.92,.66,.98),'round':(1.5,.95,1.08),'lanky':(.82,1.62,.9),'tiny':(.78,.52,.86),'wide':(1.38,1.18,1.06),'big':(1.75,1.4,1.12)}
clip_n=0
ARMS={'down':("M-11 -62Q-20 -54 -20 -40","M11 -62Q20 -54 20 -40"),'up':("M-11 -62Q-25 -68 -27 -88","M11 -62Q25 -68 27 -88"),'wave':("M-11 -62Q-20 -54 -20 -40","M11 -62Q26 -64 29 -86"),
 'read':("M-11 -62Q-21 -50 -11 -45","M11 -62Q21 -50 11 -45"),'hip':("M-11 -62Q-27 -52 -14 -43","M11 -62Q20 -54 20 -40"),'chin':("M-11 -62Q-20 -54 -20 -40","M11 -62Q24 -54 13 -68"),'carry':("M-11 -62Q-33 -78 -23 -112","M11 -62Q33 -78 23 -112"),
 'point':("M-11 -62Q-20 -54 -20 -40","M11 -62Q22 -62 36 -72"),'present':("M8 -59Q18 -46 30 -50","M-3 -59Q8 -44 27 -47"),'cheer':("M-11 -62Q-25 -68 -27 -88","M11 -62Q20 -54 20 -40"),'show':("M-11 -62Q-20 -54 -20 -40","M11 -62Q22 -48 29 -58"),'none':(),'desk':("M-11 -62Q-21 -56 -19 -45","M11 -62Q21 -56 19 -45"),'one':("M11 -62Q20 -54 20 -40",),'onel':("M-11 -62Q-20 -54 -20 -40",),'pointl':("M-11 -62Q-20 -66 -32 -62","M11 -62Q20 -54 20 -40"),'cross':("M-11 -62Q-23 -50 5 -53","M11 -62Q23 -48 -5 -50")}
H_={}
USED=[]
SCF=['#a5606a','#c2a262','#8f7a9b','#7f8b78','#7a88a3','#b98b78','#6f8f94']
def bow(x,y,s,rot=10):
    o='';l="M0 0C-50 -78 -128 -104 -164 -80C-186 -50 -186 38 -160 66C-124 84 -50 50 0 0Z"
    for f in(1,-1):
        global clip_n;clip_n+=1
        o+=f'<g transform="scale({f} 1)"><path d="{l}" fill="{W}" stroke="{W}" stroke-width="26"/><clipPath id="wb{clip_n}"><path d="{l}"/></clipPath><g clip-path="url(#wb{clip_n})">'+''.join(C(0,0,q,'none',K,25) for q in(52,104,156))+f'</g><path d="{l}" fill="none" stroke="{K}" stroke-width="13"/></g>'
    o+=f'<rect x="-27" y="-30" width="54" height="60" rx="18" fill="{W}" stroke="{K}" stroke-width="13"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'
def ring(x0,y0,x1,y1,r0,r1,ph=0):
    p=[];y=y0;k=0
    while y<=y1:
        t=(y-y0)/(y1-y0);r=r0+(r1-r0)*t;p.append((x0+(x1-x0)*t+(1 if (k+ph)%2 else -1)*r*.2,y,r));y+=r*1.05;k+=1
    return ''.join(C(a,b,r+1.2,'#3a3743','none',0,r*.8+1.2) for a,b,r in p)+''.join(C(a,b,r,K,K,0,r*.8) for a,b,r in p)+''.join(L(f"M{a-r*.55:.1f} {b-r*.05:.1f}Q{a:.1f} {b+r*.6:.1f} {a+r*.55:.1f} {b-r*.2:.1f}",W,1.2) for a,b,r in p)
def cu(x,y,r,f=1):
    p=[]
    for i in range(18):
        t=i/17;q=r*(.12+.5*t);a=f*t*5.6+.6;p.append(f"{x+q*math.cos(a):.1f} {y+q*math.sin(a):.1f}")
    return C(x,y,r,K,K,0)+L("M"+"L".join(p),W,1.25)
def boot(x,y,f=1,back=False):
    d=f"M{x-6} {y-13}H{x+6}V{y+2}H{x-6}Z" if back else f"M{x-6*f} {y-13}H{x+5.5*f}L{x+6*f} {y-6}Q{x+13*f} {y-5} {x+13*f} {y+2}H{x-6*f}Z"
    return B(d,1.4)+L(f"M{x-6*f} {y-1.2}H{x+(6 if back else 12)*f}",W,1.1)
def eyes(x,y,look=0,s=1,t=0,dn=0):
    o=''
    for d in(-1,1):
        e=1-.14*abs(t) if d*t>0 else 1;X=x+d*8.6*s*e
        o+=C(X+t*.6,y+1+dn,3*e,'#403d4a','none',0,4)+C(X+t*1.1+.7,y-.4+dn,1.1,W,W,0)+L(f"M{X-4.8*e} {y-2.2}Q{X} {y-4} {X+4.8*e} {y-2.2}",K,2)+L(f"M{X-4*e} {y-8.4}H{X+4*e}",K,1.7)
    return o
def willow(pose):
    o=''
    if pose=='walk':
        o+=ring(-20,-92,-31,-46,8.5,4.5)+ring(-13,-84,-22,-44,8.5,4.5,1)
        o+=C(-2,-90,25,K,K,0,23)
        o+=limb("M-5 -34L-17 -15",'s',10)+boot(-20,-3)+limb("M5 -34L15 -14",'s',10)+boot(17,-1)
        o+=limb("M-8 -62Q-20 -54 -22 -42",'k')+C(-22.5,-40,3.8,'#f7eee3',K,2)
        o+=B("M-9 -68Q2 -64 10 -68L22 -30Q0 -22 -23 -29Z")+''.join(C(5+i*1.4,-61+i*7.2,1.5,W,W,0) for i in range(5))
        o+=limb("M5 -62Q16 -56 23 -47",'k')+C(25,-45.5,3.8,'#f7eee3',K,2)
        o+=P("M-17 -91C-17 -112 24 -112 24 -90C24 -73 12 -67 3 -67S-17 -74 -17 -91Z")
        o+=eyes(7,-88,1,1,.8)+L("M8 -81q2 2 3 0",K,1.7)+L("M3 -74Q7 -77 11 -74",K,2)+L("M-8 -80l-1.5 3M-5 -80l-1.5 3",K,1.2)
        o+=ring(-14,-90,-15,-58,8,4.5)
        for c in((-22,-100,10,1),(-12,-111,11,1),(3,-114,11,-1),(16,-109,10,-1),(23,-100,7,-1),(-10,-101,8,-1),(2,-103,7.5,1),(13,-102,7,-1)):o+=cu(*c)
        return o+bow(2,-122,.17,8)
    if pose=='back':
        for x in(-8,8):o+=limb(f"M{x} -34V-12",'s',10)+boot(x,-1,1,True)
        o+=limb("M-10 -63Q-21 -52 -19 -41",'k')+C(-19,-38.5,3.8,'#f7eee3',K,2)
        o+=B("M-11 -68Q0 -64 11 -68L23 -29Q0 -21 -23 -29Z")+L("M0 -46V-25",W,1.3)
        o+=C(0,-91,25.5,K,K,0,23)
        o+=ring(-20,-86,-26,-46,8.5,4.5)+ring(20,-86,26,-46,8.5,4.5,1)+ring(-10,-84,-13,-42,8.5,5,1)+ring(10,-84,13,-42,8.5,5)+ring(0,-86,0,-39,9,5)
        for c in((-22,-98,9,1),(22,-98,9,-1),(-13,-108,10,1),(13,-108,10,-1),(0,-111,10,1),(-10,-94,8.5,-1),(10,-94,8.5,1),(0,-98,8,-1)):o+=cu(*c)
        o+=limb("M15 -60Q36 -64 39 -88",'k')+C(39.5,-91,3.8,'#f7eee3',K,2)
        return o+bow(2,-119,.17,-7)
    if pose=='crouch':
        o+=B('M-20 -40H20L25 -2Q0 3 -25 -2Z')
        for x in(-8,8):o+=limb(f"M{x} -27V-11",'s',11)+boot(x,1,1 if x>0 else -1)
        base=o;o=''
        o+=ring(-20,-46,-27,-10,8.5,5)+ring(20,-46,27,-10,8.5,5,1)+C(0,-46,25,K,K,0,22)
        o+=C(0,-46,20.5,'#f7eee3',K,2.2,19)+eyes(-4,-44,0,.95,-1,.3)+L("M-7 -37q1.5 1.6 3 0",K,1.7)+L("M-9 -31Q-5 -34 -1 -31",K,2)+L("M-15 -36l-1.5 3M-12 -36l-1.5 3M15 -36l1.5 3M12 -36l1.5 3",K,1.2)
        o+=B("M-17 -25Q0 -30 17 -25L16 -17Q0 -14 -16 -17Z")+limb("M-18 -25Q-19 -16 -8 -17",'k')+limb("M18 -25Q19 -16 8 -17",'k')+C(-5,-17,3.8,'#f7eee3',K,2)+C(5,-17,3.8,'#f7eee3',K,2)
        for c in((-22,-56,9,1),(22,-56,9,-1),(-13,-65,10,1),(13,-65,10,-1),(0,-68,10,1),(-10,-58,7.5,-1),(10,-58,7.5,1),(0,-59,7,-1)):o+=cu(*c)
        t=o+bow(6,-73,.155,14);return base+G(t,0,-10)
def end(d):
    n=[float(q) for q in TKN.findall(d)];return n[-2],n[-1]
TKN=re.compile(r'-?\d+\.?\d*')
def face_base(fx,y,s):
    m=s.get('mood','calm');o='';lash=s.get('lash');sp=s.get('sp',8.4);patch=s.get('patch');tx,ty=s.get('tx',0),s.get('ty',0);at=abs(tx);T=1 if tx>=0 else -1
    XE={d:fx+d*sp*(1-.36*at if d*tx>0 else 1) for d in(-1,1)};ES={d:(1-.26*at if d*tx>0 else 1) for d in(-1,1)};down=ty>.5
    for d in(-1,1):
        X=XE[d];e=ES[d];ol=d;hid=lash and d*tx>.55
        if patch==d:continue
        if m=='joy':o+=L(f"M{X-4.6*e} {y+2}Q{X} {y-5} {X+4.6*e} {y+2}",K,2.1)
        elif m in('sleep','kiss'):o+=L(f"M{X-4.4*e} {y}Q{X} {y+4.4} {X+4.4*e} {y}",K,2.1)+D_(f"M{X+ol*3.6*e} {y+1.6}l{ol*2} 1.8M{X+ol*1.2} {y+2.6}l{ol*1} 2")
        elif m=='wink' and d==1:o+=L(f"M{X-4.4*e} {y+1}Q{X} {y-3} {X+4.4*e} {y+1.4}",K,2.1)
        elif m=='shock':o+=dot(X,y-.3,5.4*e,W,K,1.6,5.9)+dot(X+tx*1.9*e,y+ty*1.7,2.8*e+.2,'#403d4a','none',0,3.5)+dot(X+tx*1.9*e+.8,y+ty*1.7-1.3,1.1,W)
        elif m=='dizzy':o+=L(f"M{X-4*e} {y-3.4}l{8*e} 7M{X+4*e} {y-3.4}l{-8*e} 7",K,2)
        else:
            ry=3.1 if down else 4.5;yy=y+(2.3 if down else 1)+(ty*.6 if not down else 0);gx=tx*.7
            o+=dot(X+gx,yy,3.35*e+.1,'#403d4a','none',0,ry)+dot(X+gx+.8+tx*.5,yy-ry*.38,1.25,W)+dot(X+gx-1,yy+ry*.45,.62,W)
            t={'bored':(-1.6,-1.6),'sly':(-2.9,-1.2) if d<0 else (-1.2,-2.9)}.get(m)
            if t:o+=L(f"M{X-4.8*e} {y+t[0]+.9}Q{X} {y-3.6} {X+4.8*e} {y+t[1]+.9}",K,1.9)
            else:o+=L(f"M{X-4.2*e+gx*.5} {yy-ry*.45}Q{X+gx*.5} {yy-ry*1.75} {X+4.2*e+gx*.5} {yy-ry*.45}",K,1.7)
            if m=='sad':o+=''
        if lash and not hid and m not in('sleep','kiss','joy'):o+=D_(f"M{X+ol*4.4*e} {y-1.4}l{ol*3} {2.2 if down else -1.8}M{X+ol*4.7*e} {y+.2}l{ol*3} {3 if down else .2}",1.4)
        if s.get('brow',1):
            a,b={'sly':(-9.6,-6.6) if d<0 else (-6.6,-9.6),'sad':(-8,-11) if d<0 else (-11,-8),'shock':(-11.5,-11.5),'bored':(-7.6,-7.6)}.get(m,(-10.6,-10.6))
            if ty<-.4:a-=1.2;b-=1.2
            o+=L(f"M{X-4*e} {y+a}Q{X} {y+(a+b)/2-(1.6 if m not in('bored','sly') else 0)} {X+4*e} {y+b}",s.get('bc',K),1.8)
    nx=(XE[-1]+XE[1])/2+tx*1.6
    o+=D_(f"M{nx-1.6} {y+5.8}q1.6 1.8 3.4 0" if at<.3 else f"M{nx-T*.6} {y+4.6}q{T*3} 1.6 {-T*.4} 3",1.5)
    if s.get('blush',1) and at<.4:o+=dot(fx-14.5,y+7.5,3.6,'#c98f86','none',0,2.2).replace('/>',' opacity=".38"/>')+dot(fx+13.5,y+7.5,3.6,'#c98f86','none',0,2.2).replace('/>',' opacity=".38"/>')
    elif s.get('blush',1):o+=dot(fx-T*11.5,y+8,3.6,'#c98f86','none',0,2.2).replace('/>',' opacity=".38"/>')
    fx=fx*1.08;q=s.get('mouth','smile');Y=min(y+11,{'grin':-79.6,'o':-77.8,'tongue':-77.6,'kiss':-76,'fang':-77}.get(q,-75.4));lim=22*math.sqrt(max(0,1-((Y+(4 if q=='grin' else 1)+88)/20.5)**2))-({'grin':7.4,'o':5}.get(q,6.6))*(1-.18*at);fx=max(-lim,min(lim,fx));mg=len(o)
    o+={'smile':L(f"M{fx-4.5} {Y}Q{fx} {Y+4} {fx+4.5} {Y}",K,1.8),'flat':L(f"M{fx-3.6} {Y+1}H{fx+3.6}",K,1.8),'frown':L(f"M{fx-4} {Y+2}Q{fx} {Y-1.4} {fx+4} {Y+2}",K,1.8),
      'grin':O(f"M{fx-7} {Y-1}Q{fx} {Y+1} {fx+7} {Y-1}Q{fx+5} {Y+8} {fx} {Y+8}Q{fx-5} {Y+8} {fx-7} {Y-1}Z",'#6b4a50',1.7)+P(f"M{fx-5.6} {Y}Q{fx} {Y+1.4} {fx+5.6} {Y}L{fx+4.8} {Y+2.3}H{fx-4.8}Z",W,'none',0)+dot(fx,Y+6.4,2.7,'#c98f86','none',0,1.5),
      'o':dot(fx,Y+2,3,'#6b4a50',K,1.6,4),'fang':L(f"M{fx-5.5} {Y}Q{fx} {Y+3.6} {fx+5.5} {Y}",K,1.8)+P(f"M{fx-4} {Y+1.4}l1.1 3.4l1.3 -2.8ZM{fx+4} {Y+1.4}l-1.1 3.4l-1.3 -2.8Z",W,K,1),
      'smirk':L(f"M{fx-4} {Y+2}Q{fx+2} {Y+3} {fx+5} {Y-1.6}",K,1.8),'tongue':L(f"M{fx-5} {Y}Q{fx} {Y+3} {fx+5} {Y}",K,1.8)+O(f"M{fx} {Y+1.6}v3.6q2.2 2.8 4.2 0v-4.4Z",'#c98f86',1.4),
      'kiss':dot(fx+4.5,Y,2.5,'#b9787c',K,1.4),'wobble':L(f"M{fx-6} {Y+1}q2 -3 4 0t4 0t4 0",K,1.7),'none':''}[q]
    if q=='grin':o=o[:mg]+f'<g transform="translate({fx:.2f} {Y:.2f}) scale({1-.2*at:.2f} .94) translate({-fx:.2f} {-Y:.2f})">'+o[mg:]+'</g>'
    for e in s.get('fx',[]):
        if e=='freckles':o+=''.join(dot(fx+a,y+b,.75,'#a86f52') for a,b in((-12,4.6),(-15,6),(-10,7),(-13,8.4),(11,4.8),(14,6),(9.6,7.2),(12.4,8.6)))
        if e=='round':
            for d in(-1,1):o+=dot(XE[d],y,7.3*ES[d],'none',K,1.8,7.3)+D_(f"M{XE[d]-3.6*ES[d]} {y-4}l2.4 -1.6",1.1,'#fff')
            o+=D_(f"M{XE[-1]+7.2*ES[-1]} {y-1}L{XE[1]-7.2*ES[1]} {y-1}",1.7)+''.join(D_(f"M{XE[d]+d*7.2} {y-1}l{d*(5+at*3)} -2",1.7) for d in(-1,1) if d*tx<=.2)
        if e=='cateye':o+=''.join(G(L(f"M{-d*6} -2Q0 -5 {d*9} -7Q{d*7} 7 0 6Q{-d*6.4} 5 {-d*6} -2Z",'#7a5f86',2),XE[d],y).replace('scale(1 1)',f'scale({ES[d]:.2f} 1)') for d in(-1,1))+D_(f"M{XE[-1]+5.6*ES[-1]} {y-2}L{XE[1]-5.6*ES[1]} {y-2}",1.7,'#7a5f86')
        if e=='stitch' and tx<.5:o+=D_(f"M{fx+7} {y+15}Q{fx+12} {y+11} {fx+18} {y+8}M{fx+9} {y+11.6}l2.4 3.4M{fx+12.6} {y+9.4}l2.2 3.4M{fx+16} {y+7.2}l1.8 3",1.3)
        if e=='button':X=XE[1];o+=dot(X,y,6,'#8d95a9',K,1.8)+dot(X,y,3.9,'none',K,.9)+''.join(dot(X+a,y+b,.8,K) for a in(-1.4,1.4) for b in(-1.4,1.4))+D_(f"M{X-1.4} {y-1.4}l2.8 2.8M{X+1.4} {y-1.4}l-2.8 2.8",.9,'#f3eee5')
        if e=='plaster' and tx>-.5:o+=G(P("M-5 -2H5V2H-5Z",'#e2c4a4',K,1.2)+dot(-1,0,.5,K)+dot(1,0,.5,K),fx-12,y+9,1,1,-24)
        if e=='mole':o+=dot(fx+8,y+10.5,1,K)
        if e=='paint' and tx>-.5:o+=P(f"M{fx-17} {y+5}q3 -3 6 -.6q2 3 -1 4.4q-4 1 -5 -3.8Z",'#7f8fb0','none',0)
        if e=='whisk':o+=D_(f"M{fx-13} {y+7}l-6 -1M{fx-13} {y+9.6}l-6 1.4M{fx+13} {y+7}l6 -1M{fx+13} {y+9.6}l6 1.4",1.1)
        if e=='nose':o+=O(f"M{fx-3} {y+4}h6l-3 3.4Z",'#5b4d4c',1)
        if e=='soot':o+=''.join(P(f"M{fx+a} {y+b}q4 -3 7 0q1 4 -3 5q-5 0 -4 -5Z",'#5b5965','none',0,'opacity=".55"') for a,b in((-19,-5),(8,8),(-9,10)))
    return o
def strands(pts,c,w=1.1):return ''.join(D_(p,w,c) for p in pts)
def hair(st,c,c2,l):
    y=-88;b=f='';cap=lambda fr,top=-116:O(f"M-23 -84C-27 {top} 27 {top} 23 -84{fr}Z",c)
    if st=='flame': # huge red curls
        pts=[(-26,-72,10),(26,-72,10),(-33,-86,11),(33,-86,11),(-31,-101,12),(31,-101,12),(-21,-114,12.5),(21,-114,12.5),(-7,-121,12.5),(8,-121,12.5),(-29,-60,8),(29,-60,8)]
        b=''.join(dot(x,yy,r+1.1,K) for x,yy,r in pts)+''.join(dot(x,yy,r,c) for x,yy,r in pts)+''.join(crl(x,yy,r,l,1 if x<0 else -1) for x,yy,r in pts)
        q=[(-19,-101,8),(-8,-106,8.4),(5,-107,8.4),(17,-102,8)]
        f=''.join(dot(x,yy,r+1,K) for x,yy,r in q)+''.join(dot(x,yy,r,c) for x,yy,r in q)+dot(0,-112,14,c)+''.join(crl(x,yy,r,l,1 if x<0 else -1) for x,yy,r in q)
        f+=''.join(O(f"M{x} {yy}q-5 -5 -1 -10q1 3 3 3q0 -5 3 -7q4 8 0 14Z",'#e3b96a',1.3) for x,yy in((-14,-129),(12,-131)))
    elif st=='slick':
        b='';f=O("M-23 -80C-28 -118 28 -118 23 -80Q21 -92 15 -98L2 -103L0 -95L-3 -103L-15 -98Q-21 -92 -23 -80Z",c)+strands(["M-5 -108Q-16 -106 -20 -92","M5 -108Q16 -106 20 -92","M-1 -110Q-9 -110 -14 -103","M2 -110Q9 -110 14 -103"],l)
    elif st=='moss':
        d="M-22 -72Q-36 -74 -33 -86Q-42 -94 -33 -103Q-34 -116 -21 -115Q-14 -128 0 -121Q13 -129 20 -116Q34 -117 32 -103Q42 -95 33 -86Q36 -74 22 -72Z"
        b=O(d,c)+strands([f"M{a} {q}q3 4 6 0" for a,q in((-31,-90),(-28,-104),(-15,-116),(4,-119),(18,-108),(27,-95),(-27,-79),(24,-81))],l,1.4)
        f=O("M-22 -86Q-25 -99 -14 -104Q0 -113 14 -104Q25 -99 22 -86Q17 -92 12 -95Q7 -91 2 -96Q-4 -91 -8 -96Q-14 -90 -22 -86Z",c)+''.join(shroom(x,yy,q,cc) for x,yy,q,cc in((-14,-118,.95,'#b98b78'),(1,-122,1.15,'#c9b48c'),(17,-112,.8,'#b98b78')))+flower(-29,-96,6,'#efe3cf')+flower(27,-88,5,'#d9c9dc')+leaf(24,-117,30)
    elif st=='splitbuns':
        g=lambda x,cc:O(f"M{x-9} -108Q{x-10} -121 {x} -122Q{x+10} -121 {x+9} -108Q{x} -101 {x-9} -108Z",cc)+D_(f"M{x-5} -112q5 -6 10 0M{x-3} -117q3 -3 6 0",1.2,l)
        b=g(-18,c)+g(18,c2)+O("M-24 -90Q-30 -72 -25 -62L-17 -68Z",c)+O("M24 -90Q30 -72 25 -62L17 -68Z",c2)
        f=O("M-23 -84C-26 -106 -12 -111 0 -111V-98Q-14 -97 -23 -84Z",c)+O("M23 -84C26 -106 12 -111 0 -111V-98Q14 -97 23 -84Z",c2)+strands(["M-5 -107Q-15 -104 -19 -94","M5 -107Q15 -104 19 -94"],l)+D_("M0 -111V-98M-2 -108h4M-2 -104h4M-2 -100h4",1.2)
    elif st=='wolf':
        b=O("M-24 -76L-33 -80L-28 -88L-36 -94L-27 -98L-31 -108L-21 -108L-19 -119L-9 -113L-2 -123L6 -113L17 -120L19 -109L31 -109L27 -98L36 -93L28 -87L33 -79L24 -76Z",c)
        b+=''.join(O(f"M{d*15} -108L{d*31} -130L{d*32} -102Z",c)+P(f"M{d*20} -109L{d*28.6} -122L{d*29} -106Z",c2,'none',0) for d in(-1,1))
        f=O("M-23 -82Q-25 -101 -12 -108L12 -108Q25 -101 23 -82L17 -92L12 -86L6 -95L0 -87L-5 -95L-12 -86L-16 -93Z",c)+strands(["M-10 -106l-3 7","M0 -107l-1 8","M9 -106l3 7","M-28 -92l5 3","M28 -92l-5 3"],l,1.2)+O("M-23 -80L-27 -72L-21 -74L-20 -67L-15 -73Z",c,1.5)+O("M23 -80L27 -72L21 -74L20 -67L15 -73Z",c,1.5)
    elif st=='drift':
        b=O("M-24 -92C-26 -116 24 -118 25 -94Q34 -88 30 -76Q42 -72 38 -58Q50 -52 52 -40Q38 -44 33 -52Q30 -40 38 -30Q22 -34 20 -52L-20 -54Q-24 -40 -34 -36Q-28 -46 -30 -56Q-38 -52 -44 -54Q-32 -62 -29 -72Q-34 -82 -24 -92Z",c)+strands(["M22 -80Q24 -64 34 -56","M-22 -78Q-22 -66 -30 -60","M26 -70Q32 -58 44 -48","M17 -64Q20 -48 28 -40"],l)
        f=O("M-23 -80C-28 -116 26 -116 23 -80Q21 -96 6 -102Q-4 -92 -14 -93Q-20 -90 -23 -80Z",c)+strands(["M6 -102Q-6 -104 -16 -96","M8 -106Q17 -102 20 -91"],l)
    elif st=='starbraids':
        def br(d):
            o=''
            for i in range(6):o+=O(f"M{d*(22+i*.6)} {-82+i*8.6}q{d*8} 2 {d*4} 8.6q{-d*7} 1.4 {-d*7} -3.4q-1 -4 {d*3} -5.2Z",c,1.7)+D_(f"M{d*(24+i*.6)} {-79+i*8.6}q{d*3} 1 {d*1} 4",1,l)
            return o+O(f"M{d*23} -31q{d*7} 4 {d*1} 12q{-d*7} -5 {-d*1} -12Z",c,1.5)+star(d*25,-31,5,'#e8cf86')
        b=br(-1)+br(1)
        f=O("M-23 -82C-27 -116 27 -116 23 -82Q19 -95 9 -96L-12 -97Q-20 -94 -23 -82Z",c)+strands(["M0 -110Q-14 -108 -19 -93","M0 -110Q14 -108 19 -93","M0 -110V-98"],l)+star(-14,-103,4.4,'#e8cf86')+star(-5,-107,3,'#e8cf86')+star(15,-101,3.6,'#e8cf86')
    elif st=='curtain': # covers one eye
        b=O("M-25 -92C-28 -118 28 -118 25 -92L27 -66L19 -70L14 -62L-14 -62L-19 -70L-27 -66Z",c)
        f=O("M-23 -82C-28 -118 28 -118 24 -78L22 -66Q19 -71 17 -68L13 -72L8 -68L3 -76Q-3 -92 -9 -101Q-19 -96 -23 -82Z",c)+strands(["M-8 -104Q6 -96 10 -74","M-4 -109Q14 -100 17 -74","M4 -110Q21 -102 21 -76"],l)
    elif st=='tentacle':
        b=''
        for x0,y0,x1,y1,q in((-20,-92,-34,-58,-1),(-22,-98,-42,-76,-1),(20,-92,34,-58,1),(22,-98,42,-76,1),(-12,-78,-22,-50,-1),(12,-78,22,-50,1)):
            d=f"M{x0} {y0}Q{x0+q*12} {(y0+y1)/2-6} {x1} {y1}q{q*4} 5 {q*8} 1q1 -4 {-q*3} -4";b+=L(d,K,11)+L(d,c,7.4)+''.join(dot(x0+(x1-x0)*t+q*4.5*(1-abs(2*t-1)),y0+(y1-y0)*t,1.2,c2) for t in(.35,.55,.75,.93))
        f=O("M-23 -82C-28 -116 28 -116 23 -82Q21 -92 14 -92Q11 -98 5 -93Q0 -99 -5 -93Q-11 -98 -14 -92Q-21 -92 -23 -82Z",c)+''.join(dot(x,yy,1.3,c2) for x,yy in((-15,-98),(-8,-102),(0,-104),(8,-102),(15,-98)))
    # everyday classmates
    elif st=='bob':
        b=O("M-25 -92C-27 -118 27 -118 25 -92L28 -68Q20 -62 14 -66L-14 -66Q-20 -62 -28 -68Z",c);f=O("M-23 -80C-27 -116 27 -116 23 -80L21 -92H-21Z",c)+strands(["M-12 -109L-14 -94","M-4 -111L-5 -94","M4 -111L5 -94","M12 -109L14 -94"],l)
    elif st=='puffs':
        b=''.join(O(f"M{d*16} -104Q{d*18} -120 {d*30} -117Q{d*42} -114 {d*38} -102Q{d*38} -90 {d*27} -91Q{d*17} -92 {d*16} -104Z",c)+crl(d*28,-104,10,l,d) for d in(-1,1));f=O("M-23 -84C-26 -114 26 -114 23 -84Q18 -97 0 -98Q-18 -97 -23 -84Z",c)+D_("M0 -110V-98",1.2,l)+dot(-17,-106,3,c2,K,1.3)+dot(17,-106,3,c2,K,1.3)
    elif st=='messy':
        f=O("M-23 -80L-28 -92L-22 -94L-24 -108L-13 -106L-9 -117L0 -109L9 -118L13 -107L25 -109L22 -95L28 -91L23 -80L18 -93L11 -88L6 -97L-1 -89L-7 -97L-13 -89L-18 -94Z",c)+strands(["M-9 -110l-1 8","M1 -106l1 8","M11 -108l-1 8"],l)
    elif st=='longwave':
        b=O("M-24 -92C-27 -118 27 -118 24 -92Q32 -80 27 -70Q34 -58 27 -48Q22 -42 14 -48H-14Q-22 -42 -27 -48Q-34 -58 -27 -70Q-32 -80 -24 -92Z",c)+strands(["M-24 -78Q-20 -68 -26 -58","M24 -78Q20 -68 26 -58"],l);f=O("M-23 -80C-27 -116 27 -116 23 -80Q20 -97 -6 -103Q-20 -96 -23 -80Z",c)+strands(["M-4 -106Q14 -103 19 -92","M-8 -106Q-17 -101 -20 -90"],l)
    elif st=='pony':
        b=O("M10 -112Q34 -124 38 -102Q42 -84 32 -70Q34 -88 24 -96Q16 -100 10 -112Z",c)+strands(["M20 -110Q34 -108 34 -88"],l);f=O("M-23 -82C-27 -116 27 -116 23 -82Q16 -99 -8 -99Q-19 -95 -23 -82Z",c)+strands(["M-8 -101Q6 -106 14 -108","M-16 -97Q-8 -107 6 -110"],l)+dot(13,-111,4,c2,K,1.4)
    elif st=='curl':
        q=[(-20,-94,9),(-14,-106,10),(0,-110,10.5),(14,-106,10),(20,-94,9),(-7,-100,7.5),(7,-100,7.5)];f=''.join(dot(x,yy,r+1,K) for x,yy,r in q)+''.join(dot(x,yy,r,c) for x,yy,r in q)+''.join(crl(x,yy,r,l,1 if x<0 else -1) for x,yy,r in q)
    elif st=='locs':
        b=''.join(tube(f"M{x} -96Q{x*1.35} -78 {x*1.25} {yy}",c,7.6)+dot(x*1.25,yy+1,2.4,c2,K,1.1) for x,yy in((-22,-56),(-16,-52),(22,-56),(16,-52)));f=O("M-23 -84C-27 -116 27 -116 23 -84Q14 -98 0 -98Q-14 -98 -23 -84Z",c)+strands(["M-14 -108Q-18 -100 -19 -92","M-5 -111V-99","M5 -111V-99","M14 -108Q18 -100 19 -92"],l)
    elif st=='bowl':f=O("M-24 -78C-30 -118 30 -118 24 -78L20 -89H-20Z",c)+strands(["M0 -111Q-14 -106 -16 -90","M0 -111Q14 -106 16 -90","M0 -111V-90","M0 -111Q-8 -104 -8 -90","M0 -111Q8 -104 8 -90"],l)
    elif st=='bunhi':
        b=dot(0,-116,11.5,c,K,w2)+D_("M-6 -118q6 -7 12 0M-6 -113q6 5 11 -1",1.2,l);f=O("M-23 -82C-26 -113 26 -113 23 -82Q17 -98 0 -100Q-17 -98 -23 -82Z",c)+strands(["M-4 -109Q-15 -104 -19 -92","M4 -109Q15 -104 19 -92"],l)+O("M-7 -108Q0 -104 7 -108L6 -111Q0 -108 -6 -111Z",c2,1.3)
    return b,f
def outfit_base(n,a,b,c,fx,bk=False):
    pre=o=over='';sl=a;hem=-27
    bt=lambda ys,x=0,r=1.7,cc=None:''.join(dot(x,q,r,cc or c,K,1) for q in ys)
    if n=='cardigan':
        o=O("M-9 -69L9 -69L19 -29Q0 -23 -19 -29Z",b)+D_("M-6 -46L-9 -30M0 -46V-28M6 -46L9 -30",1.1)+O("M-6 -69Q0 -58 6 -69L4 -72H-4Z",'#f3eee5',1.4)
        o+=O("M-6 -70L-14 -67L-20 -35Q-14 -32 -9 -34L-5 -58Z",a)+O("M6 -70L14 -67L20 -35Q14 -32 9 -34L5 -58Z",a)+D_("M-13 -60l2 3l-2 3l2 3M13 -60l-2 3l2 3l-2 3M-19 -38l9 1.6M19 -38l-9 1.6",1.2)+P("M-17 -46h7v7h-8Z",c,K,1.3)+D_("M-15.6 -44.6l4 4M-11.6 -44.6l-4 4",.9,'#f3eee5')+bt((-54,-46,-39),6.6,1.6,'#6a5a50')
    elif n=='waistcoat':
        pre=O("M-10 -70L-19 -80L-17 -66Q-30 -44 -27 -14Q-14 -20 0 -16Q14 -20 27 -14Q30 -44 17 -66L19 -80L10 -70Z",a)+P("M-15 -60Q-22 -40 -21 -20M15 -60Q22 -40 21 -20",'none',K,1.1);sl='#efe8dc'
        o=O("M-11 -69H11L13 -34H-13Z",'#efe8dc')+O("M-11 -68L-3 -58L0 -38L3 -58L11 -68L13 -37L4 -32L0 -36L-4 -32L-13 -37Z",b)+D_("M-9 -62L-9.6 -36M-6 -58L-6 -34M9 -62L9.6 -36M6 -58L6 -34",1.1,'#efe8dc')+O("M0 -66L-8 -70V-61ZM0 -66L8 -70V-61Z",c,1.4)+dot(0,-66,2,c,K,1.2)+bt((-52,-46),0,1.3,'#d9c48e')+O("M-10 -71L-20 -84L-16 -66ZM10 -71L20 -84L16 -66Z",a,1.6)
    elif n=='dungarees':
        o=O("M-11 -69Q0 -65 11 -69L13 -46H-13Z",b)+D_("M-12 -62H12M-12.5 -56H12.5M-13 -50H13",2,'#f3eee5')+O("M-9 -56H9L11 -44L15 -32H-15L-11 -44Z",a)+D_("M-8 -56L-9 -68M8 -56L9 -68",3.4)+D_("M-8 -56L-9 -68M8 -56L9 -68",1.6,a)+dot(-7.6,-54.6,1.7,'#d9c48e',K,1)+dot(7.6,-54.6,1.7,'#d9c48e',K,1)+O("M-5 -52H5V-45Q0 -42 -5 -45Z",c,1.3)+leaf(1.6,-51,18,'#9fb08d',.7);sl=b
    elif n=='patch':
        o=O("M-10 -69Q0 -65 10 -69L22 -27Q0 -20 -22 -27Z",a)+P("M-10 -69L-3 -67L-2 -52L-14 -54Z",b,K,1.1)+P("M-2 -52L12.6 -58L17 -43L0 -39Z",c,K,1.1)+P("M-14 -54L-2 -52L0 -39L-18.5 -39Z",'#c9b48c',K,1.1)+P("M-18.5 -39L0 -39L1 -23.6Q-12 -23.5 -22 -27Z",'#8d95a9',K,1.1)+P("M0 -39L17 -43L22 -27Q12 -24 1 -23.6Z",b,K,1.1)
        o+=D_("M-6 -53.6v3M4 -55.6l1 3M9 -57.6l1 3M-13 -40.6v3M-7 -40.6v3M6 -41.6l.6 3M12 -43l.6 3",1.1,'#f3eee5')+dot(8,-33,1.2,'#f3eee5')+dot(13,-32,1.2,'#f3eee5')+dot(10,-28,1.2,'#f3eee5')+O("M-9 -70Q-12 -62 -5 -62Q0 -58 5 -62Q12 -62 9 -70Q0 -66 -9 -70Z",'#f3eee5',1.4)
    elif n=='rugby':
        o=O("M-12 -69Q0 -65 12 -69L15 -38Q0 -34 -15 -38Z",a)+''.join(P(f"M{-12.4-i*1.1:.1f} {-62+i*9}Q0 {-58+i*9} {12.4+i*1.1:.1f} {-62+i*9}l.6 4.6Q0 {-53.4+i*9} {-13-i*1.1:.1f} {-57.4+i*9}Z",b,'none',0) for i in range(3))+L("M-12 -69L-15 -38Q0 -34 15 -38L12 -69",K,w2)+O("M-7 -70L0 -60L7 -70L4 -72L0 -66L-4 -72Z",'#f3eee5',1.4)+O("M-14 -38Q0 -34 14 -38L15 -25L11 -27L8 -23L3 -26L0 -33L-3 -26L-8 -23L-11 -27L-15 -25Z",c)
    elif n=='gown':
        o=O("M-9 -70Q0 -66 9 -70L14 -48Q25 -30 25 -12Q20 -8 16 -12Q11 -7 6 -11Q0 -6 -6 -11Q-11 -7 -16 -12Q-20 -8 -25 -12Q-25 -30 -14 -48Z",a)+D_("M-21 -22Q0 -15 21 -22M-10 -46Q-15 -30 -14 -20M10 -46Q15 -30 14 -20M0 -46V-18",1.1)+O("M-13 -52Q0 -48 13 -52L12 -47Q0 -43 -12 -47Z",b,1.4)+O("M-8 -72Q-11 -66 -6 -64Q-3 -61 0 -64Q3 -61 6 -64Q11 -66 8 -72Q0 -69 -8 -72Z",'#f3eee5',1.4)+dot(0,-62,2.6,c,K,1.3);hem=-10
    elif n=='turtle':
        o=O("M-13 -68Q0 -64 13 -68L16 -34Q0 -30 -16 -34Z",a)+D_("M-9 -62l2 4l-2 4l2 4l-2 4l2 4M0 -61l2 4l-2 4l2 4l-2 4l2 4M9 -62l2 4l-2 4l2 4l-2 4l2 4",1.1)+O("M-10 -72Q0 -68 10 -72L11 -64Q0 -59 -11 -64Z",a)+D_("M-6 -69v6M-2 -68v6M2 -68v6M6 -69v6M-15.4 -37Q0 -33 15.4 -37",1.1)
        over=D_("M-9 -66Q-7 -52 -5 -48M9 -66Q7 -52 5 -48",2.2,'#6a5a50')+O("M-9 -51H-5L-3.6 -54H3.6L5 -51H9V-39H-9Z",'#66636f',1.7)+dot(0,-45,4.4,'#c6d0dc',K,1.6)+dot(0,-45,1.8,K)+dot(6.4,-48.6,1,'#d9b06a')
    elif n=='starcape':
        pre=O("M-11 -70Q-32 -46 -30 -16Q-20 -20 -10 -15Q0 -19 10 -15Q20 -20 30 -16Q32 -46 11 -70Z",a)+''.join(star(x,q,z,'#e8cf86') for x,q,z in((-24,-34,3.6),(24,-38,3.2),(-19,-24,2.6),(20,-24,3.4),(-21,-46,2.2),(25,-27,2)))
        o=O("M-9 -69Q0 -65 9 -69L16 -29Q0 -24 -16 -29Z",b)+D_("M-12 -44Q0 -40 12 -44M-7 -40L-9 -29M0 -40V-27M7 -40L9 -29",1.1)+D_("M-16 -31Q0 -26 16 -31",1.6,'#e8cf86')+O("M-12 -70Q0 -60 12 -70L14 -61Q0 -52 -14 -61Z",a,1.6)+P("M2.6 -64A4 4 0 1 0 2.6 -57A5 5 0 0 1 2.6 -64Z",'#e8cf86',K,1.1)
    elif n=='hoodie':
        pre=O("M-15 -72Q0 -60 15 -72Q17 -80 12 -84H-12Q-17 -80 -15 -72Z",a);o=O("M-13 -69Q0 -64 13 -69L17 -31Q0 -26 -17 -31Z",a)+D_("M0 -61V-47M-8 -58Q0 -61 8 -58M-8.6 -53Q0 -56 8.6 -53M-7 -48Q0 -51 7 -48",2,'#efe8dc')+O("M-9 -43H9L11 -33H-11Z",a,1.3)+D_("M-16.6 -34Q0 -29 16.6 -34",1.1)+O("M-11 -71Q0 -58 11 -71L8 -74Q0 -65 -8 -74Z",a,1.5)+D_("M-4 -65v9M4 -65v7",1.5,'#efe8dc')
    elif n=='smock':
        o=O("M-11 -69Q0 -65 11 -69L22 -26Q14 -22 8 -25Q0 -20 -8 -25Q-14 -22 -22 -26Z",a)+D_("M-9 -52L-14 -30M9 -52L14 -30M-3 -50V-28",1)+''.join(P(f"M{x} {q}q3 -3 5 0q3 1 1 4q-1 3 -4 2q-4 -1 -2 -6Z",cc,'none',0) for x,q,cc in((-14,-40,'#7f8fb0'),(5,-46,'#b98b9c'),(2,-34,'#8fa088'),(11,-34,'#c9a86f'),(-7,-57,'#b98b9c')))+O("M4 -42H14L15 -34H4.6Z",a,1.2)+D_("M7 -42l-1 -8M10 -42l1 -7",2)+D_("M6 -50l-.4 -3M11 -49l.4 -3",2.6,'#7f8fb0')+O("M-10 -71Q0 -64 10 -71L11 -66Q0 -58 -11 -66Z",c,1.4)+O("M-6 -63L-12 -52L-5 -54L-3 -62Z",c,1.4)
    elif n=='blazer':
        o=O("M-9 -44H9L19 -26Q0 -21 -19 -26Z",b)+D_("M-9 -42L-13 -26M-3 -42L-4 -24M3 -42L4 -24M9 -42L13 -26",1.1)+O("M-12 -69Q0 -65 12 -69L15 -39H-15Z",a)+P("M-6 -69L0 -52L6 -69Z",'#f3eee5',K,1.3)+P("M-2 -65H2L3 -54L0 -50L-3 -54Z",c,K,1.1)+D_("M-6 -69L-8 -60L0 -51L8 -60L6 -69M0 -51V-39",1.4)+dot(3,-46,1.3,'#d9c48e',K,.8)+P("M-11 -59h6v6q-3 3 -6 0Z",c,K,1)
    elif n=='pinafore':
        o=O("M-10 -69Q0 -65 10 -69L13 -50H-13Z",'#efe8dc')+O("M-7 -58H7L9 -46L20 -27Q0 -21 -20 -27L-9 -46Z",a)+D_("M-7 -58L-8 -68M7 -58L8 -68",3.6)+D_("M-7 -58L-8 -68M7 -58L8 -68",1.7,a)+D_("M-17.6 -31Q0 -25 17.6 -31",1.4,'#f3eee5')+heart(0,-49,.55).replace('fill="#111"',f'fill="{c}"')+O("M-8 -70Q-10 -62 -3 -64L0 -66L3 -64Q10 -62 8 -70Q0 -66 -8 -70Z",'#f3eee5',1.3);sl='#efe8dc'
    elif n=='argyle':
        o=O("M-11 -69Q0 -65 11 -69L14 -34Q0 -30 -14 -34Z",a)+''.join(P(f"M{x} -57l4 6l-4 6l-4 -6Z",b,'none',0) for x in(-6,2.2,9.6))+''.join(P(f"M{x} -46l4 5l-4 5l-4 -5Z",c,'none',0) for x in(-9,-1.4,6.4))+L("M-11 -69L-14 -34Q0 -30 14 -34L11 -69",K,w2)+P("M-6 -69L0 -59L6 -69Z",'#f3eee5',K,1.3)+D_("M-14 -37Q0 -33 14 -37",1.1);sl='#efe8dc'
    elif n=='toggle':
        o=O("M-12 -69Q0 -65 12 -69L20 -24Q0 -19 -20 -24Z",a)+D_("M0 -62V-22",1.4)+''.join(D_(f"M-5 {q}H5",1.3)+P(f"M-2.6 {q-1.3}h5.2v2.6h-5.2Z",'#d9c48e',K,.9) for q in(-56,-47,-38))+O("M-15 -39h8v7h-9Z",a,1.2)+O("M15 -39h-8v7h9Z",a,1.2)+O("M-12 -71Q0 -62 12 -71L11 -64Q0 -56 -11 -64Z",b,1.5)
    elif n=='ruffle':
        o=O("M-10 -46H10L20 -26Q0 -20 -20 -26Z",a)+D_("M-15.6 -36Q0 -31 15.6 -36",1.1)+''.join(dot(x,q,1.1,'#f3eee5') for x,q in((-10,-41),(-3,-40),(4,-40),(10,-41),(-13,-30),(-5,-28),(4,-28),(13,-30)))+O("M-11 -69Q0 -65 11 -69L12 -45Q0 -42 -12 -45Z",'#efe8dc')+D_("M0 -64V-46M-4 -62q2 2 0 4t0 4t0 4M4 -62q2 2 0 4t0 4t0 4",1.1)+O("M0 -66L-9 -72V-60ZM0 -66L9 -72V-60Z",c,1.4)+dot(0,-66,2,c,K,1.1);sl='#efe8dc'
    if bk:
        rib=lambda cc,q:O(f"M0 {q}Q-12 {q-9} -13 {q-1}Q-12 {q+6} 0 {q}Q12 {q+6} 13 {q-1}Q12 {q-9} 0 {q}Z",cc,1.4)+D_(f"M-1 {q+1}l-4 11M1 {q+1}l4 11",2.2,cc)+dot(0,q,2.3,cc,K,1.2)
        if n=='ruffle':o=O("M-10 -46H10L20 -26Q0 -20 -20 -26Z",a)+D_("M-15.6 -36Q0 -31 15.6 -36M-6 -45L-10 -26M6 -45L10 -26",1.1)+O("M-11 -69Q0 -65 11 -69L12 -45Q0 -42 -12 -45Z",'#efe8dc')+D_("M-6 -64Q-4 -56 -6 -48M6 -64Q4 -56 6 -48",1)+rib(c,-44)
        elif n=='blazer':o=O("M-9 -44H9L19 -26Q0 -21 -19 -26Z",b)+D_("M-9 -42L-13 -26M-3 -42L-4 -24M3 -42L4 -24M9 -42L13 -26",1.1)+O("M-12 -69Q0 -65 12 -69L15 -39H2L0 -46L-2 -39H-15Z",a)+D_("M0 -66V-46M-11 -52Q0 -49 11 -52",1.2)+dot(-4,-50,1.2,'#d9c48e',K,.8)+dot(4,-50,1.2,'#d9c48e',K,.8)
        elif n=='smock':o=O("M-11 -69Q0 -65 11 -69L22 -26Q14 -22 8 -25Q0 -20 -8 -25Q-14 -22 -22 -26Z",a)+D_("M-9 -46L-14 -29M9 -46L14 -29M0 -40V-26",1)+P("M-15 -36q4 -3 6 1q0 4 -5 3Z",'#b98b9c','none',0)+P("M9 -58q4 -2 5 1q-1 4 -5 2Z",'#7f8fb0','none',0)+rib(c,-50)
        elif n=='turtle':o=O("M-13 -68Q0 -64 13 -68L16 -34Q0 -30 -16 -34Z",a)+D_("M-6 -62l2 4l-2 4l2 4l-2 4l2 4M4 -62l2 4l-2 4l2 4l-2 4l2 4M-15.4 -37Q0 -33 15.4 -37",1.1)+O("M-10 -72Q0 -68 10 -72L11 -64Q0 -59 -11 -64Z",a);over=''
        elif n=='pinafore':o=O("M-10 -69Q0 -65 10 -69L13 -46H-13Z",'#efe8dc')+D_("M-9 -68L8 -47M9 -68L-8 -47",3.8)+D_("M-9 -68L8 -47M9 -68L-8 -47",1.9,a)+O("M-11 -48H11L20 -27Q0 -21 -20 -27Z",a)+D_("M-17.6 -31Q0 -25 17.6 -31",1.4,'#f3eee5')+rib(c,-47)
        elif n=='argyle':o=o+P("M-7 -70L0 -56L7 -70Z",a,'none',0)+O("M-8 -71Q0 -66 8 -71L8 -67Q0 -62 -8 -67Z",'#efe8dc',1.3)
    return pre,o,sl,hem,over
def stu(s,**k):
    s={**s,**k};v=s.get('view','f');q=v=='q';bk=v=='b';s.setdefault('tx',.55 if q else 0);tx,ty=s['tx'],s.get('ty',0);at=abs(tx);T=1 if tx>=0 else -1;fx=tx*7;fy=ty*(5.6 if ty>0 else 4.4);sk=s.get('sk','#f1e0cf');sx,sy,hz=BT[s.get('bt','n')];y=-88
    pre,body,sl,hem,over=outfit(s['of'],*s['c'],fx,bk);arm=s.get('arm','down');A=ARMS[arm];sl=s.get('sl',sl)
    def armf(d):
        if bk and arm=='desk':return tube(d,sl)
        x,yy=end(d);return tube(d,sl)+dot(x,yy,4.1,sk,K,1.8)
    legs=''
    if not s.get('seat'):
        lg=s.get('lg','plain');lc=s.get('lc','#f3eee5');bc=s.get('shoe','#5b5560');th=11.4 if lg=='trouser' else 9.4;wk=s.get('walk')
        for d in(-1,1):
            x=d*7;p=f"M{d*5} -36L{d*13} -9" if wk else f"M{x} -36V-9";X=d*13 if wk else x
            legs+=tube(p,lc if lg!='bare' else sk,th)
            if lg in('stripe','sock'):legs+=f'<path d="{p}" fill="none" stroke="{s.get("lc2","#66636f")}" stroke-width="{th-3.9}" stroke-dasharray="3.4 3.4"/>'
            if lg=='bare':legs+=O(f"M{X-5} {-17 if d<0 else -13}h10V-6h-10Z",lc,1.5)+D_(f"M{X-4.4} {-14 if d<0 else -10.6}h8.8",1.2,s.get('lc2','#8d95a9'))
            if lg=='trouser':legs+=D_(f"M{X-5} -12h10",1.2)
            f=1 if q else d
            legs+=O(f"M{X-5.4*f} -11H{X+4.6*f}L{X+5*f} -6Q{X+11*f} -5 {X+11*f} 1H{X-5.6*f}Z" if not bk else f"M{X-5.4} -11H{X+5.4}V1H{X-5.4}Z",bc,1.8)+D_(f"M{X-5*f} -1.6H{X+10*f}" if not bk else f"M{X-5} -1.6H{X+5}",1.1,'#efe8dc')+('' if bk else D_(f"M{X-1*f} -9.4l{4.4*f} 1.2M{X-.4*f} -6.6l{4.6*f} 1",1.1,'#efe8dc'))
    b='';front='';back=''
    if arm=='present':back=armf(A[0]);front=armf(A[1])
    else:front=''.join(armf(d) for d in A)
    if arm=='read' and not bk:front=O("M-15 -60L0 -56L15 -60V-42L0 -38L-15 -42Z",s.get('bookc','#8f7a9b'),1.7)+D_("M0 -56V-38M-11 -54l7 1.6M-11 -49l7 1.6",1.1,'#f3eee5')+front
    if bk:body=back+body+front;pp=''
    hb,hf=hair(s['hs'],s['hc'],s.get('hc2',s['hc']),s.get('hl',shd(s['hc'])))
    ear=''.join(dot(d*22,y+3+fy*.3,4,sk,K,1.7,4.6) for d in(-1,1) if at<.3) if s.get('ears',1) else ''
    near=s.get('hc2') if (tx<0 and s['hs']=='splitbuns') else s['hc'];xi=-19+5*at
    hd=''
    if bk:
        sh=-tx*4.5;st_=s.get('hl',shd(s['hc']))
        hd=''.join(dot(d*22+tx*3,y+4,4,sk,K,1.7,4.6) for d in(-1,1) if d*tx>-.3)+dot(0,y,22,sk,K,w2,20.5)
        hd+=O(f"M{-23} {y+9}C{-28} {y-29} {28+sh*.6 if T>0 else 28} {y-29} {23 if T<0 or at<.3 else 23-at*8} {y+9+fy*.4}Q{sh} {y+26} -23 {y+9}Z" if T>0 or at<.3 else f"M23 {y+9}C28 {y-29} -28 {y-29} {-23+at*8} {y+9+fy*.4}Q{sh} {y+26} 23 {y+9}Z",s['hc'])+strands([f"M{-12+sh} -103Q{-17+sh} -92 {-13+sh} -76",f"M{sh} -106V-73",f"M{12+sh} -103Q{16+sh} -92 {12+sh} -77"],st_) if s['hs'] not in('curl','messy') else hd
        if s['hs']=='curl':
            pts=[(-19,-78,8.5),(19-at*3,-78,8.5),(-23,-91,9.5),(23,-91,9.5),(-15,-104,10.5),(15,-104,10.5),(0,-109,10.5),(-9,-74,8.5),(5,-73,8.5),(-11,-90,10),(9,-91,10),(0,-98,9.5),(-1,-82,9)]
            hd+=''.join(dot(px+sh*.5,q,z+1.1,K) for px,q,z in pts)+dot(sh*.5,-90,20,s['hc'])+''.join(dot(px+sh*.5,q,z,s['hc'])+crl(px+sh*.5,q,z,st_,1 if px<0 else -1) for px,q,z in pts)
        if s['hs']=='messy':
            hd+=O("M-22 -74L-29 -88L-22 -92L-26 -107L-14 -106L-9 -117L0 -109L9 -118L13 -107L26 -108L22 -94L29 -89L21 -74L14 -68L9 -73L3 -65L-3 -72L-10 -66L-14 -73Z",s['hc'])+strands(["M-12 -100l-3 10","M0 -103v11","M12 -100l3 10","M-6 -86l-2 9","M7 -86l2 9"],st_)
    else:
        hd=ear+dot(0,y,22,sk,K,w2,20.5)+soft(f"M-20 {y+8}Q0 {y+25} 20 {y+8}Q12 {y+20.5} 0 {y+20.5}Q-12 {y+20.5} -20 {y+8}Z",'#8a5a50',.13)
        hd+=cyc(fx,y+fy,s) if s.get('eye1') else face(fx,y+fy,s)
        hf_=f'<g transform="translate({tx*3.6:.2f} {ty*(4.2 if ty>0 else 2):.2f}) scale({1-.1*at:.3f} 1)">{hf}</g>'
        if at>=.3:
            sd=O(f"M{xi+3} {y-19}C-27 {y-19} -26 {y-2} -22.5 {y+8}Q-19 {y+15} {xi} {y+13}L{xi+3} {y+2}Q{xi+2} {y-9} {xi+3} {y-19}Z",near)+D_(f"M{xi-2} {y-14}Q-20 {y-6} {-19} {y+6}",1.1,s.get('hl',shd(near)))
            if s.get('ears',1):sd+=dot(xi+.4,y+5+fy*.3,3.6,sk,K,1.7,4.8)+D_(f"M{xi-.6} {y+3.4+fy*.3}q2.6 .4 1.4 3.4",1)
            hd+=G(sd,0,0,1,1) if T>0 else f'<g transform="scale(-1 1)">{sd}</g>'
        hd+=hf_
    roll=(tx*ty*5 if not bk else 0)
    if roll:hd=f'<g transform="rotate({roll:.1f} 0 -68)">{hd}</g>';hb=f'<g transform="rotate({roll*.6:.1f} 0 -68)">{hb}</g>'
    tz=68*hz-68*sy;H=lambda g:f'<g transform="translate({0 if bk else tx*1.5:.1f} {tz:.1f}) scale({hz})">{g}</g>'
    B_=lambda g:f'<g transform="scale({sx} {sy})">{g}</g>'
    out=('' if s.get('seat') or s.get('nosh') else dot(3,1,19*sx,'#4b4760','none',0,6).replace('/>',' opacity=".2"/>'))
    out+=B_(pre)+(s.get('tail','') if not s.get('seat') else '')+(H(hb) if not bk else '')+B_(back+legs+body+over+front if not bk else legs+body)+H(hd)+(H(hb) if bk else '')+(s.get('ex','') if not k.get('noex') else '')
    out=dye(out,dict(k='#6c6a78',w='#f3eee5',z='#77707f'))
    if s.get('ghost'):out=f'<g opacity=".74">{out}</g>'
    return G(out,0,27*sy-27) if s.get('seat') else out
def cyc(fx,y,s):
    tx,ty=s.get('tx',0),s.get('ty',0)
    y+=3.4;o=dot(fx,y-1,9.6,W,K,2)+dot(fx+tx*3.8,y-1+ty*3,5.2,'#8aa38f',K,1.4)+dot(fx+tx*4.3,y-1+ty*3.4,2.7,'#403d4a')+dot(fx+tx*4+1.6,y-3+ty*3,1.5,W)+L(f"M{fx-10.4} {y-4}Q{fx} {y-14} {fx+10.4} {y-4}",K,2)+L(f"M{fx-7} {y-14}Q{fx} {y-17.6} {fx+7} {y-14}",K,1.9)
    return o+(lambda y:L(f"M{fx-6} {y+13}Q{fx} {y+17.6} {fx+6} {y+13}",K,1.8)+O(f"M{fx+1} {y+15.2}v2.6h3v-3Z",W,1)+''.join(dot(fx+d*14.5,y+9,3.6,'#b58f94','none',0,2.2).replace('/>',' opacity=".4"/>') for d in(-1,1)))(min(y,-88.5))
def boot2(x,y,c,f=1):return O(f"M{x-5.4*f} {y-12}H{x+4.6*f}L{x+5*f} {y-6}Q{x+11*f} {y-5} {x+11*f} {y+1}H{x-5.6*f}Z",c,1.8)+D_(f"M{x-5*f} {y-1.6}H{x+10*f}",1.1,'#efe8dc')
def skel2(a1,a2):
    bn='#f3ead9';o=C(3,1,17,'#4b4760','none',0,6).replace('/>',' opacity=".2"/>')
    for d in(-1,1):o+=tube(f"M{d*5} -36L{d*8} -20",bn,7)+tube(f"M{d*8} -19L{d*7} -5",bn,6.4)+dot(d*8,-19.5,3,bn,K,1.4)+O(f"M{d*4} -5h{d*12}q{d*1} 5 {-d*2} 5h{-d*10}Z",bn,1.5)
    o+=L("M0 -66V-38",K,6.4)+L("M0 -66V-38",bn,3)+D_("M-2.4 -62h4.8M-2.4 -57h4.8M-2.4 -52h4.8M-2.4 -47h4.8M-2.4 -42h4.8",1)
    o+=''.join(L(f"M{-1.5} {-62+i*6.4}Q{-13+i*1.6} {-62+i*6.4} {-9+i*1.4} {-55+i*6}M1.5 {-62+i*6.4}Q{13-i*1.6} {-62+i*6.4} {9-i*1.4} {-55+i*6}",K,4.6)+L(f"M{-1.5} {-62+i*6.4}Q{-13+i*1.6} {-62+i*6.4} {-9+i*1.4} {-55+i*6}M1.5 {-62+i*6.4}Q{13-i*1.6} {-62+i*6.4} {9-i*1.4} {-55+i*6}",bn,2.2) for i in range(3))
    o+=O("M-10 -40Q-12 -32 -4 -32Q0 -36 4 -32Q12 -32 10 -40Q0 -35 -10 -40Z",bn,1.6)
    for d in(a1,a2):x,y=end(d);o+=tube(d,bn,6.6)+dot(x,y,3.6,bn,K,1.5)
    o+=O("M-19 -90C-21 -112 21 -112 19 -90Q19 -80 11 -77V-70Q0 -66 -11 -70V-77Q-19 -80 -19 -90Z",bn)+dot(-12,-87,4.6,'#5b5965',K,1.2)+dot(3,-87,5.4,'#5b5965',K,1.2)+dot(-13.6,-86.6,1.5,'#f3eee5')+dot(1,-86.6,1.6,'#f3eee5')+P("M-5.5 -82l-2 3.4h4Z",K,K,.5)+D_("M-11 -75.6Q0 -72.6 11 -75.6M-6 -77v7M-2 -76.4v8M2 -76.4v8M6 -77v7",1.2)+D_("M9 -103l-3 4l3 3",1.1)
    return o+O("M0 -106L-12 -113V-101ZM0 -106L12 -113V-101Z",'#a5606a',1.4)+dot(0,-107,2.4,'#a5606a',K,1.2)
def glance(sx,sy,tx,ty):
    dx,dy=tx-sx,ty-sy;n=math.hypot(dx,dy)+1e-6;k=min(1,n/70);a=max(-.85,min(.85,dx/n*1.15))*k;b=max(-.85,min(.9,dy/n*1.1))*k;return dict(tx=round(a,2),ty=round(b,2))
def beret(c):return O("M-24 -98Q-32 -116 -4 -121Q26 -122 27 -103Q12 -97 -24 -98Z",c)+O("M0 -120q0 -4 3 -5",c,1.8)+D_("M-20 -101Q4 -100 24 -105",1.1)
def beanie(c,c2):return O("M-23 -92C-26 -122 26 -122 23 -92Z",c)+D_("M-10 -112V-98M0 -115V-98M10 -112V-98",1.1)+O("M-25 -89Q0 -98 25 -89L24 -97Q0 -106 -24 -97Z",c2)+dot(0,-119,6,c2,K,1.7)+D_("M-3 -121l2 2M3 -121l-2 2M0 -116v3",1)
def witchhat(c,b):return O("M-37 -98Q0 -84 37 -98Q22 -107 18 -107L10 -132L22 -143Q4 -149 -5 -134L-18 -107Q-24 -106 -37 -98Z",c)+P("M-18 -107Q0 -100 18 -107L16 -114Q0 -107 -15.6 -114Z",b,K,1.4)+D_("M6 -132l-6 2M8 -126l-8 3",1.1)
H_['pippa']=dict(name='Pippa Ember',sk='#f7e6d6',hs='flame',hc='#b8674a',hl='#e0a27c',of='cardigan',c=('#c2a262','#7f8b78','#8d95a9'),fx=['freckles','round'],mood='shock',mouth='grin',lg='stripe',lc='#f3eee5',lc2='#b8674a',shoe='#6a5a50',arm='read',bookc='#7e9181',ears=0,bc='#8a4a36')
H_['barty']=dict(name='Barty Fang',sk='#e4e0e6',hs='slick',hc='#4f4c5c',of='waistcoat',c=('#6f5a72','#8f6a72','#a5606a'),mood='bored',mouth='fang',lg='trouser',lc='#5b5965',shoe='#4a4753',arm='show',bt='lanky',blush=0,ex=carrot(26,-100,-20))
H_['moss']=dict(name='Moss Underwood',sk='#c9d4b8',hs='moss',hc='#7f9470',hl='#b9c9a4',of='dungarees',c=('#8b7868','#a9b89a','#c9b48c'),mood='calm',mouth='smile',fx=['freckles'],lg='trouser',lc='#8b7868',shoe='#6f7d5f',arm='down',bt='round',ex=snail(23,-57,.95))
H_['juniper']=dict(name='Juniper Stitch',sk='#e9dfe6',hs='splitbuns',hc='#55525e',hc2='#e6ddcf',hl='#a7a1ad',of='patch',c=('#a595ab','#b98b9c','#8fa088'),mood='happy',mouth='smirk',fx=['stitch','button'],patch=1,lash=1,lg='sock',lc='#efe6d8',lc2='#a595ab',shoe='#5b5560',arm='hip')
H_['gus']=dict(name='Gus Howell',sk='#e0bf9f',hs='wolf',hc='#94735c',hc2='#d9b8a0',hl='#c9a88e',of='rugby',c=('#7c8b99','#d9cdb4','#8b7a66'),mood='joy',mouth='fang',fx=['nose','plaster'],lg='bare',lc='#f3eee5',shoe='#6a5a50',arm='wave',bt='small',ears=0,tail=TAIL)
H_['isolde']=dict(name='Isolde Drift',sk='#e6ecf2',hs='drift',hc='#d3dbe8',hl='#a3afc6',of='gown',c=('#c3cde0','#a7b2cc','#8d9dc0'),mood='sad',mouth='smile',lash=1,lg='plain',lc='#dfe6f0',shoe='#9aa6c0',arm='show',ghost=1,nosh=1,ex=lantern(29,-38))
H_['otis']=dict(name='Otis Eyeland',sk='#bccab4',hs='bowl',hc='#7a6f86',of='turtle',c=('#c2b190','#c2b190','#8d95a9'),eye1=1,lg='trouser',lc='#66708a',shoe='#5b5560',arm='down',bt='wide',hat=1,ex='')
H_['nova']=dict(name='Nova Crane',sk='#8a6350',hs='starbraids',hc='#474a66',hl='#8086ab',of='starcape',c=('#5f6590','#a7b0c8','#e8cf86'),mood='happy',mouth='grin',lash=1,lg='plain',lc='#474a66',shoe='#8f7356',arm='point',ex=scope(34,-72,-28))
H_['theo']=dict(name='Theo Crow',sk='#f3e6da',hs='curtain',hc='#a39a94',hl='#d9d2cb',of='hoodie',c=('#5f5d6c','#efe8dc','#5f5d6c'),mood='shy',mouth='flat',look=-.7,lg='trouser',lc='#7c8b99',shoe='#efe8dc',arm='down',ex=raven(-7,-111,.9))
H_['ines']=dict(name='Ines Inkwell',sk='#cfa184',hs='tentacle',hc='#6f8f94',hc2='#d3e0dc',of='smock',c=('#e6dcc8','#7f8fb0','#b98b9c'),mood='sly',mouth='tongue',fx=['paint','mole'],lg='plain',lc='#7a6f86',shoe='#6a5a50',arm='wave')
def hero(n,**k):
    s={**H_[n],**k};o=stu(s)
    if n=='otis':
        sx,sy,hz=BT['wide'];g=f'<g transform="translate(0 {68*hz-68*sy:.1f}) scale({hz})">'+G(beanie('#a595ab','#e6dcc8'),0,-7)+'</g>';o+=G(g,0,27*sy-27) if s.get('seat') else g
    if n=='ines':
        g=beret('#8a5f6c');o+=g+('' if s.get('arm')!='wave' or s.get('seat') else L("M29 -86L36 -106",K,4)+L("M29 -86L36 -106",'#c9a86f',1.8)+L("M36 -106l2 -5",'#7f8fb0',4))
    return o
def torso():   # slumped forward on the desk, behind it
    return P("M-24 -30Q-32 -62 -20 -80Q-8 -93 10 -88Q27 -82 26 -58L25 -30Z",'#7c8b99')+D_("M-27 -62Q0 -74 26 -64M-26 -52Q0 -64 26 -54",3,'#d9cdb4')+L("M20 -74Q12 -60 14 -36M-14 -80Q-6 -86 4 -85",K,1.3)
def nap():
    sk,hr,tp='#e0bf9f','#94735c','#7c8b99';hb,hf=hair('wolf',hr,'#d9b8a0','#c9a88e')
    o=P("M-30 -4Q-34 -34 -14 -40H16Q36 -32 31 -2Z",tp)                       # shoulders
    f=G(hb,0,88)+C(0,0,22,sk,K,SW,20.5)
    f+=L("M-13 1q4 4 8 0M5 1q4 4 8 0",K,2.1)                              # shut eyes
    m=lambda d,w=1.7:L(d,MK,w)                                           # the marker scribbles
    f+=m("M-17 1C-17 -7 -2 -7 -2 1C-2 9 -17 9 -17 1ZM2 1C2 -7 17 -7 17 1C17 9 2 9 2 1ZM-2 0Q0 -2 2 0M-17 -1l-5 -3")
    f+=m("M0 11Q-5 7 -10 11Q-15 15 -18 11Q-19 7 -15 8M0 11Q5 7 10 11Q15 15 18 11Q19 7 15 8",2.3)
    f+=m("M-13 -9l5 2M13 -9l-5 2",2)
    f+=G(hf,0,88)+O("M-3 4.6h6l-3 3.4Z",'#5b4d4c',1)
    o+=G(f,1,-25,1,1,-9)
    o+=limb("M-29 -7Q-24 5 4 1",'k',11).replace('@k',tp)+limb("M31 -6Q24 7 -8 4",'k',11).replace('@k',tp)+C(-11,3.5,4.6,sk,K,2)
    o+=''.join(L(f"M{x} {y}h{q}l-{q} {q+1}h{q}",K,2) for x,y,q in((27,-56,4.5),(35,-66,6),(46,-78,7.5)))
    # the neighbour's arm and marker, tip still on the cheek
    o+=tube("M62 24Q56 -6 41 -9",'#e6dcc8')
    o+=L("M25 -17L43 -9",K,7)+L("M29 -15.2L43 -9",'#f3eee5',3.6)+L("M23 -18L27 -16.2",MK,3.4)+C(39,-10,4.4,'#cfa184',K,2)
    return o
def bg(of,c,hs,hc,sk,**k):
    N[0]+=1;return stu(dict(of=of,c=c,hs=hs,hc=hc,sk=sk,**{**dict(lg='plain',lc='#efe6d8',shoe='#5b5560',mood='happy'),**k}))
def her(n,**k):N[0]+=1;return hero(n,**k)
def g_guitar_(r):
    c_='#66708a';sk='#ab8a72'
    def ar(d):x,y=end(d);return tube(d,c_)+dot(x,y,4.1,sk,K,1.8)
    b_='#b98b62'
    return bg('hoodie',(c_,'',''),'locs','#55525e',sk,hc2='#c9b48c',mood='happy',mouth='grin',arm='none',tx=.7,ty=.7,lg='trouser',lc='#7a6f86',shoe='#efe8dc')+tube("M6 -47L43 -73",'#8f7356',6.4)+O("M40 -78L52 -81L49 -70L42 -69Z",'#8f7356',1.6)+O("M11 -50Q18 -37 4 -34Q-1 -21 -16 -24Q-30 -34 -18 -46Q-9 -48 -5 -56Q6 -63 11 -50Z",b_)+dot(-3,-42,4.4,'#5b5560',K,1.2)+D_("M-12 -34L43 -74M-10 -32L45 -72",.8,'#f3eee5')+D_("M-15 -37l5 7",2)+ar("M-11 -62Q-24 -48 -8 -40")+ar("M11 -62Q28 -56 31 -64")+note(50,-104)
ARMS.update(cam=("M-11 -62Q-23 -52 -10 -45","M11 -62Q23 -52 10 -45"),shush=("M-11 -62Q-20 -54 -20 -40","M11 -62Q28 -58 9 -75"),nose=("M-11 -62Q-20 -54 -20 -40","M11 -62Q26 -60 11 -76"),
  hug=("M-11 -62Q-14 -48 14 -52","M11 -62Q24 -54 24 -46"),reachl=("M-11 -62Q-26 -70 -38 -86","M11 -62Q20 -54 20 -40"),reach=("M-11 -62Q-20 -54 -20 -40","M11 -62Q26 -70 38 -86"),rail=("M-11 -62Q-22 -70 -20 -84","M11 -62Q22 -70 20 -84"),
  both=("M-9 -60Q8 -46 24 -54","M11 -62Q20 -56 32 -60"),low=("M-11 -62Q-18 -46 -8 -34","M11 -62Q18 -46 8 -34"),sit=("M-11 -62Q-20 -48 -8 -38","M11 -62Q20 -48 8 -38"))
def face(fx,y,s):
    fxs=s.get('fx',[]);tx,ty=s.get('tx',0),s.get('ty',0)
    if s.get('mood')=='skull':
        c=s.get('pc','#8f7a9b');gx,gy=s.get('gx',tx*2.4),s.get('gy',ty*2.4);o=''
        for d in(-1,1):
            X=fx+d*9;o+=''.join(dot(X+7.4*math.cos(i*.785),y+7.8*math.sin(i*.785),2.3,c,'none',0) for i in range(8))+dot(X,y,6.4,'#55515f',K,1.4,6.8)
            if s.get('shut'):o+=D_(f"M{X-4} {y+.5}Q{X} {y+4} {X+4} {y+.5}",1.6,'#f3eee5')
            else:o+=dot(X+gx,y+gy,1.9,'#f3eee5')
        o+=P(f"M{fx} {y+7}q-4 -1 -2.6 3.4h5.2q1.400 -4.400 -2.600 -3.400Z".replace('00',''),'#55515f','none',0)
        Y=min(y+14.5,-73.5);o+=(L(f"M{fx-10} {Y-1.5}Q{fx} {Y+3.500} {fx+10} {Y-1.5}".replace('.500','.5'),K,1.7)+D_(f"M{fx-6} {Y-2}v4M{fx-2} {Y-.8}v4M{fx+2} {Y-.8}v4M{fx+6} {Y-2}v4",1.2)) if not s.get('laugh') else O(f"M{fx-9} {Y-2.5}Q{fx} {Y} {fx+9} {Y-2.5}Q{fx+6} {Y+5} {fx} {Y+5}Q{fx-6} {Y+5} {fx-9} {Y-2.5}Z",'#6b4a50',1.6)+P(f"M{fx-7.5} {Y-1.6}Q{fx} {Y+.4} {fx+7.5} {Y-1.6}L{fx+6} {Y+1}H{fx-6}Z",W,'none',0)
        o+=flw(0+fx*.4,-104,4.6,c)+D_(f"M{fx-15} {y+11}q-3 2 -1 4M{fx+15} {y+11}q3 2 1 4",1.2,c)
        return o
    pre=''
    if 'petals' in fxs:
        for d in(-1,1):pre+=''.join(dot(fx+d*(9+q*3.4),y+(8.6-q*1.6),1.5-.2*q,s.get('pc','#8f7a9b'),'none',0) for q in range(3))+P(f'M{fx+d*9} {y-16}l2 2.6l-2 2.6l-2 -2.6Z',s.get('pc','#8f7a9b'),'none',0)
    o=pre+face_base(fx,y,s)
    if 'petals' in fxs:o+=D_(f"M{fx-11} -76.500l3 1.500M{fx+11} -76.500l-3 1.500M{fx-9} -78l.6 4M{fx+9} -78l-.6 4".replace('500','5'),1.1)+flw(fx*.5,-103,3.6,s.get('pc','#8f7a9b'))
    if 'xeye' in fxs:X=fx+8.4*(1-.36*abs(tx) if tx>0 else 1);o+=dot(X,y,5.8,'#d9cfd8',K,1.3)+D_(f"M{X-3} {y-3}l6 6M{X+3} {y-3}l-6 6M{X-5} {y-4}l2 1M{X+5} {y+4}l-2 -1",1.6)
    return o
def B_(of,c,hs,hc,sk,**k):return dict(of=of,c=c,hs=hs,hc=hc,sk=sk,**{**dict(lg='plain',lc='#efe6d8',shoe='#5b5560',mood='happy'),**k})
CAST={'puffs':B_('pinafore',('#7c8b99','','#b98b9c'),'puffs','#6b5d57','#ab8a72',hc2='#b98b9c'),'locs':B_('ruffle',('#8fa088','','#a595ab'),'locs','#55525e','#8a6c5a',hc2='#d9c48e'),
 'bob':B_('blazer',('#66708a','#8b8892','#a5606a'),'bob','#c9b99f','#f1e0cf'),'spike':B_('argyle',('#98a791','#c9b48c','#7f8b78'),'messy','#5f6470','#e6cdb6',lg='trouser',lc='#66636f'),
 'yawn':B_('toggle',('#b39c84','#8d95a9',''),'curl','#6b5d57','#ab8a72',lg='trouser',lc='#7c8b99'),'snow':B_('blazer',('#7f8b78','#8b7868','#c9b48c'),'messy','#ddd7cd','#f1e0cf'),
 'bun':B_('smock',('#c6cad9','','#8fa088'),'bunhi','#8b7868','#e6cdb6',hc2='#a595ab',lg='stripe',lc2='#a595ab'),'bowl':B_('turtle',('#a595ab','',''),'bowl','#ddd7cd','#f3e6da',bt='small',lg='trouser',lc='#66708a'),
 'pony':B_('argyle',('#c9b99f','#8b7868','#a08a6c'),'pony','#a5674f','#f1e0cf',hc2='#8fa088',fx=['round','freckles'],lg='trouser',lc='#7f8b78'),'hood':B_('hoodie',('#8d95a9','',''),'bob','#6b5d57','#e6cdb6',lg='trouser',lc='#66636f',shoe='#efe8dc'),
 'cloud':B_('pinafore',('#98a791','','#a595ab'),'curl','#ddd7cd','#ab8a72',bt='small',lg='stripe',lc2='#98a791'),'climb':B_('argyle',('#a595ab','#c6c2bf','#7a6f8c'),'messy','#8b7868','#e6cdb6',lg='trouser',lc='#66708a'),
 'dance':B_('ruffle',('#8f7a9b','','#c9b48c'),'longwave','#c9b99f','#cfae92',lg='stripe',lc2='#8f7a9b')}
def kid(n,**k):
    USED.append(n)
    if n in H_:return hero(n,**k)
    return stu({**CAST[n],**k})
def crew(extra=('willow','guitar','legs')):
    want=set(CAST)|set(H_)|set(extra);got=set(USED)
    print('kids',len(got),'missing',want-got,'twice',{q for q in got if USED.count(q)>1})
def eyes_at(w,x,y,t,hh=98):
    h=w.p(x,y);return glance(h[0],h[1]-hh,*t)
TIGHTS=lambda:G(dye(limb("M-6 0L-16 -34",'s',10)+limb("M6 0L20 -30",'s',10),dict(w='#f3eee5',z='#8a7a92'))+tint(B("M-20 -34h-6l-8 -10h16Z")+B("M18 -30h8l6 -11l-15 1Z"),'#6a5a50'))
WIL=lambda p:dye(willow(p),dict(k='#66636f',w='#f7eee3',z='#55525e'))
def guitarist(hat='',**k):
    USED.append('guitar');c_='#66708a';sk='#ab8a72'
    def ar(d):x,y=end(d);return tube(d,c_)+dot(x,y,4.1,sk,K,1.8)
    b_='#b98b62';k={**dict(mood='joy',mouth='grin',tx=.5,ty=.2),**k}
    return stu(B_('hoodie',(c_,'',''),'locs','#55525e',sk,hc2='#c9b48c',arm='none',lg='trouser',lc='#7a6f86',shoe='#efe8dc'),**k)+hat+tube("M6 -47L43 -73",'#8f7356',6.4)+O("M40 -78L52 -81L49 -70L42 -69Z",'#8f7356',1.6)+O("M11 -50Q18 -37 4 -34Q-1 -21 -16 -24Q-30 -34 -18 -46Q-9 -48 -5 -56Q6 -63 11 -50Z",b_)+dot(-3,-42,4.4,'#5b5560',K,1.2)+D_("M-12 -34L43 -74M-10 -32L45 -72",.8,'#f3eee5')+D_("M-15 -37l5 7",2)+ar("M-11 -62Q-24 -48 -8 -40")+ar("M11 -62Q28 -56 31 -64")
def outfit2(n,*a,**k):
    if n=='turtle0':q=outfit_base('turtle',*a,**k);return (*q[:4],'')
    return outfit_base(n,*a,**k)
CAST['bowl']['of']='turtle0'
def hangarms(c,sk,y=-104,dx=15,sh=-42):return ''.join(tube(f"M{d*9} {sh}Q{d*17} {sh-14} {d*dx} {y+4}",c)+dot(d*dx,y,4.1,sk,K,1.8) for d in(-1,1))
def skel(of,c,hat='',**k):
    s=dict(of=of,c=c,hs='none',hc='#f3ead9',sk='#f3ead9',mood='skull',ears=0,blush=0,lg='plain',lc='#f3ead9',shoe='#5b5560',arm='down',tx=0,hl='#f3ead9');s.update(k);sx,sy,hz=BT[s.get('bt','n')];h_=f'<g transform="translate(0 {68*hz-68*sy:.1f}) scale({hz})">{hat}</g>' if hat else '';return stu(s)+(G(h_,0,27*sy-27) if s.get('seat') else h_)
def acc(): # little accordion between two hands
    return O("M-22 -58H-12V-36H-22Z",ROS,1.5)+O("M12 -58H22V-36H12Z",ROS,1.5)+O("M-12 -57L-8 -55L-4 -57L0 -55L4 -57L8 -55L12 -57V-37L8 -39L4 -37L0 -39L-4 -37L-8 -39L-12 -37Z",CRE,1.4)+D_("M-8 -55V-39M-4 -57V-37M0 -55V-39M4 -57V-37M8 -55V-39M-19 -53h4M-19 -48h4M-19 -43h4",1)
def calaca(c,f):return O("M-8 -3Q-11 -18 0 -18Q11 -18 8 -3L5 0H-5Z",'#f6efe2',1.5)+dot(-3.4,-10,2.6,c)+dot(3.4,-10,2.6,c)+D_("M-3 -3v2.500M0 -3v2.500M3 -3v2.500".replace('.500','.5'),1)+flw(0,-16,2.8,f)
def flag(k): # papel picado, every one cut differently
    c=[ROS,PUR,BLU,ORG,GRN,'#b98b9c','#6f8f94','#c2a262'][k%8];ct='#efe6da';e=["L6 27L3 31L0 27L-3 31L-6 27L-10 31","Q7.500 25 5 31Q2.500 25 0 31Q-2.500 25 -5 31Q-7.500 25 -10 31","L5 26L0 32L-5 26L-10 31"][k%3].replace('.500','.5')
    m=[lambda:dot(0,14,5.4,ct,'none',0)+dot(-2,13,1.4,c)+dot(2,13,1.4,c)+P("M-3 18h6v3h-6Z",ct,'none',0),lambda:flw(0,15,6.4,ct,c).replace(f'stroke="{K}"','stroke="none"'),lambda:star(0,15,7.5,ct),lambda:heart(0,16,.9).replace('#111',ct),lambda:P("M2 8A7 7 0 1 0 2 22A8 8 0 0 1 2 8Z",ct,'none',0)+star(5,12,2.4,ct),lambda:P("M-7 19Q-9 9 -3 9L-3 6L0 9L3 6V9Q9 9 7 19Z",ct,'none',0),lambda:P("M0 8L6 15L0 22L-6 15Z",ct,'none',0)+dot(0,15,2.2,c),lambda:P("M-8 11Q-4 7 0 12Q4 7 8 11Q6 20 0 15Q-6 20 -8 11Z",ct,'none',0),lambda:D_("M0 7V23M-6 11L6 19M6 11L-6 19",2.2,ct),lambda:''.join(dot(x,y,1.7,ct) for x in(-5,0,5) for y in(9,14,19))][k%10]()
    return P(f"M-10 2H10V31{e}Z",c,K,1.3)+m+''.join(dot(x,5.4,.9,ct) for x in(-7,-3.5,0,3.5,7))
def outfit(n,a,b,c,fx,bk=False):
    if n=='bath':
        shp="M-11 -69Q0 -64 11 -69L14 -42L16 -26Q9 -23 2 -26L0 -33L-2 -26Q-9 -23 -16 -26L-14 -42Z"
        o=O(shp,b)+''.join(P(f"M{-11.6-i*1.05:.1f} {-61+i*10}Q0 {-57+i*10} {11.6+i*1.05:.1f} {-61+i*10}l.6 5Q0 {-52+i*10} {-12.2-i*1.05:.1f} {-56+i*10}Z",a,'none',0) for i in range(3))+P("M-15 -32L-2 -31L-2 -26Q-9 -23 -16 -26ZM15 -32L2 -31L2 -26Q9 -23 16 -26Z",a,'none',0)+L(shp,K,w2)+D_("M-7 -69Q0 -62 7 -69",1.3)
        return '',o,a,-27,''
    if n=='coat':
        o=O("M-12 -69Q0 -65 12 -69L20 -26Q0 -20 -20 -26Z",a)+P("M-20 -29Q0 -23 20 -29L20.500 -23Q0 -17 -20.500 -23Z".replace('.500','.5'),'#f3eee5',K,1.4)+D_("M0 -62V-24",1.3)
        if not bk:o+=''.join(dot(4,q,1.7,'#d9c48e',K,1) for q in(-54,-45,-36))+D_("M-15 -40l7 1M15 -40l-6 1",1.5)
        o+=O("M-13 -72Q0 -62 13 -72L13 -64Q0 -54 -13 -64Z",b,1.6)+D_("M-8 -69l-2 5M-3 -67l-1 5M3 -67v5M8 -69l1 5",1)+(O("M5 -61L12 -63L14 -45L7 -44Z",b,1.5)+D_("M8 -44v3M11 -44.500v3".replace('.500','.5'),1.2) if not bk else O("M-10 -62L-3 -61L-5 -44L-12 -45Z",b,1.5))
        return '',o,a,-26,''
    return outfit2(n,a,b,c,fx,bk)
def spec(n):return H_[n] if n in H_ else CAST[n]
def bath(n,**k):
    s=spec(n);c=[q for q in s['c'] if q][0];return {**dict(of='bath',c=(c,'#efe8dc',''),lg='plain',lc=s['sk'],shoe=s['sk'],tail=s.get('tail','')),**k}
def headfit(n,hat,k={}):
    sx,sy,hz=BT[k.get('bt',spec(n).get('bt','n'))];g=f'<g transform="translate({k.get("tx",0)*1.5:.1f} {68*hz-68*sy:.1f}) scale({hz})">{hat}</g>';return G(g,0,27*sy-27) if k.get('seat') else g
def muffs(c):return D_("M-23 -88Q-22 -113 0 -113Q22 -113 23 -88",5.4)+D_("M-23 -88Q-22 -113 0 -113Q22 -113 23 -88",2.4,c)+dot(-23,-84,6.6,c,K,1.8,7.6)+dot(23,-84,6.6,c,K,1.8,7.6)
def bobble(c,c2):return O("M-24 -92C-25 -120 25 -120 24 -92Z",c)+O("M-26 -88Q0 -97 26 -88L25 -96Q0 -105 -25 -96Z",c2)+dot(0,-116,6,c2,K,1.7)+D_("M-12 -108l5 5M0 -112v7M12 -108l-5 5",1.2,c2)
def cold(n,j=0,**k):
    s=spec(n);c=[q for q in s['c'] if q][0];q={**dict(of='coat',c=(c,SCF[j%7],''),lg='trouser' if s.get('lg')!='stripe' else 'stripe'),**k}
    hat='' if n in('otis','ines','nova','gus','moss','pippa','isolde') and j%3!=1 else muffs(SCF[(j+3)%7]) if j%3 or s['hs'] in('messy','curl','puffs','flame','moss','wolf','bunhi','splitbuns','tentacle','drift') else bobble(SCF[(j+3)%7],'#efe6d8')
    return kid(n,**q)+(headfit(n,hat,q) if hat else '')
def sitk(n,**k): # sitting on an edge, legs hanging; origin = the edge
    s={**spec(n),**k};lc=s.get('lc','#efe6d8') if s.get('lg')!='bare' else s['sk'];w_=11 if s.get('lg')=='trouser' else 9.4;sp=k.pop('sp',0);l=k.pop('ln',22)
    lg=''.join(tube(f"M{d*7} -2L{d*(8+sp)} {l}",lc,w_)+(f'<path d="M{d*7} -2L{d*(8+sp)} {l}" fill="none" stroke="{s.get("lc2","#66636f")}" stroke-width="{w_-3.9}" stroke-dasharray="3.4 3.4"/>' if s.get('lg') in('stripe','sock') else '')+boot2(d*(8+sp),l+9,s.get('shoe','#5b5560'),d) for d in(-1,1))
    return G(kid(n,seat=True,**k),0,20)+lg
def chefs(n,j=0,**k): # everybody gets an apron, no two alike
    c=['#efe8dc','#c9a3b0','#a9c0c9','#c2a262','#a9b08c','#b9a5c0','#d9b69a','#9fb0ba'][j%8]
    ap=P("M-10 -60L10 -60L12 -48L17 -28Q0 -23 -17 -28L-12 -48Z",c,K,1.6)+D_("M-10 -60L-7 -69M10 -60L7 -69",1.6)+(''.join(dot(x,y,1.7,shade_(c,-.3)) for x,y in((-5,-54),(5,-52),(0,-44),(-9,-36),(8,-36),(0,-32))) if j%3==0 else D_("M-11 -52H11M-13 -44H13M-15 -36H15",1.4,shade_(c,-.22)) if j%3==1 else heart(0,-42,.7).replace('#111','#a5606a'))
    return ap
