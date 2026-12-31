from willow import *
def scene():
    FS=[];AO=[];N[0]=0;D=770;W_,H_=1400,1330;w=World(700,400,W_,H_,12);r=w.r;Z=300
    b=f'<rect x="-900" y="-900" width="3200" height="3130" fill="url(#sky)"/>'
    for _ in range(260):b+=star(r.uniform(-300,W_+300),r.uniform(-250,H_+250),r.choice([2,2,3,4,6]),'#efe6cf').replace('/>',' opacity=".85"/>')
    b+=C(1258,122,170,'url(#glow)','none',0).replace('/>',' opacity=".6"/>')+P('M1284 62C1236 52 1200 84 1200 122C1200 162 1232 184 1268 180C1300 176 1316 158 1320 146C1280 160 1246 140 1246 108C1246 86 1262 68 1284 62Z','#efe3c4',K,1.8)+C(1222,118,5,'#e2d3ae','none',0)+C(1240,152,7,'#e2d3ae','none',0)
    for x,y,h,q in():
        b+=P(f"M{x-q/2} 1500V{y}L{x} {y-q*1.3}L{x+q/2} {y}V1500Z",'#56566c','none',0)+''.join(P(f"M{x-6+dx} {y+50+k*70}v-16q6 -9 12 0v16Z",'#d9c79a','none',0,'opacity=".7"') for k in range(5) for dx in(-14,14))
    # rock
    L0,R0,F0=w.p(0,D),w.p(D,0),w.p(D,D);n=15;pts=[];ed=[]
    for i in range(n+1):
        t=i/n;x=L0[0]+(R0[0]-L0[0])*t;e=(L0[1]+(F0[1]-L0[1])*(t*2)) if t<.5 else (F0[1]+(R0[1]-F0[1])*(t*2-1));ed.append(e)
        pts.append((x,e+34+(70*math.sin(math.pi*t)+18)*(1 if i%2 else .45)+r.uniform(-8,8)))
    b+=P(f"M{L0[0]} {L0[1]}L"+"L".join("%.0f %.0f"%p for p in pts)+f"L{R0[0]} {R0[1]}L{F0[0]} {F0[1]}Z",'#a59c98')
    b+=P(f"M{F0[0]} {F0[1]}L"+"L".join("%.0f %.0f"%p for p in pts[8:])+f"L{R0[0]} {R0[1]}Z",'#5b5670','none',0,'opacity=".18"')
    RK=Polygon([L0,*pts,R0,F0]).buffer(0)
    def rp(q,f,o):
        d=geo(Polygon(q).buffer(0).intersection(RK));return P(d,f,'none',0,f'data-f="1" opacity="{o}"') if d else ''
    for i in range(n): # facets, so the rock has weight
        (xa,ya),(xb,yb)=pts[i],pts[i+1];mx=(xa+xb)/2;my=(ed[i]+ed[i+1])/2+44+20*(i%3)
        b+=rp([(xa,ya),(xb,yb),(xb,ed[i+1]+26),(mx,my)],SHC,[.2,.08,.15,.05][i%4])
        if i%2:b+=rp([(xa,ed[i]+26),(mx,my),(xa,ya)],'#fff6df',.14)
    b+=rp([L0,F0,R0,(R0[0],R0[1]+52),(F0[0],F0[1]+56),(L0[0],L0[1]+52)],SHC,.2)
    for i in range(1,n):
        x,y=pts[i]
        for q in(-2,-1,1,2):
            if y-22-abs(q)*9>ed[i]+44:b+=L(f"M{x+q*13:.0f} {y-22-abs(q)*9:.0f}l{r.uniform(4,10):.0f} -{r.uniform(12,24):.0f}",K,1.1)
        if i%3==0:b+=G([D_('M0 -6Q-10 14 -2 30T-4 58',2)+''.join(leaf(px,py,q,'#8fa088',.8) for px,py,q in((-5,8,-70),(-3,20,60),(-4,32,-60),(-1,44,70),(-4,58,170))),D_('M-4 -6Q-2 16 -8 34M4 -6Q8 20 2 44',2)+''.join(dot(px,py,2.6,'#a5707a',K,1) for px,py in((-7,24),(-8,35),(5,20),(4,32),(2,45))),P('M-8 -8L-5 26L-1 10L3 38L6 -8Z','#a59c98',K,1.6),D_('M0 -6V30',1.4)+lantern(0,48),D_('M0 -6Q9 8 2 22Q-6 34 4 50Q8 56 2 60',3.4,'#7d8a74')+D_('M2 22l8 -2M0 38l-8 2',1.6,'#7d8a74')][(i//3)%5],x+8,y-30)
    for a in((0,D,D,D,'#b9aa9b'),(D,D,D,0,'#a39585')):
        b+=w.poly([(a[0],a[1],0),(a[2],a[3],0),(a[2],a[3],-26),(a[0],a[1],-26)],a[4])
        for i in range(1,18):
            t=i/18;x=a[0]+(a[2]-a[0])*t;y=a[1]+(a[3]-a[1])*t;b+=w.poly([(x,y,-26 if i%2 else -13),(x,y,-13 if i%2 else 0)],'none',K,1.3)
        b+=w.poly([(a[0],a[1],-13),(a[2],a[3],-13)],'none',K,1.3)
    b+=w.poly([(0,0,0),(D,0,0),(D,D,0),(0,D,0)],'#ddd1c1')
    for i in range(1,18):
        y=min(i*44,D);y0=(i-1)*44;x0=0;k_=0
        cuts=sorted([r.uniform(60,D-60) for _ in range(3)])+[D]
        for x1 in cuts:
            if r.random()<.45:b+=P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in((x0,y0),(x1,y0),(x1,y),(x0,y)))+"Z",r.choice(['#a08a72','#8f8794','#9a9a86']),'none',0,f'opacity="{r.uniform(.07,.17):.2f}"')
            if x1<D:b+=w.poly([(x1,y0,0),(x1,y,0)],'none',K,.9)
            x0=x1
        b+=w.poly([(0,y,0),(D,y,0)],'none',K,.9)
        for _ in range(3):
            x=r.uniform(20,D-90);yy=y0+r.uniform(10,34);p,q=w.p(x,yy),w.p(x+r.uniform(25,60),yy);b+=L(f"M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}",'#a3907b',.8)
    T=22
    b+=w.poly([(0,0,0),(D,0,0),(D,0,Z),(0,0,Z)],'#e9e3da')+w.poly([(0,0,0),(0,D,0),(0,D,Z),(0,0,Z)],'#d6d2d3')
    # wainscot
    b+=w.poly([(0,0,0),(D,0,0),(D,0,74),(0,0,74)],'#c2cab9')+w.poly([(0,0,0),(0,D,0),(0,D,74),(0,0,74)],'#aeb7a9')
    for i in range(1,20):
        b+=w.poly([(i*D/20,0,8),(i*D/20,0,70)],'none',K,.8)+w.poly([(0,i*D/20,8),(0,i*D/20,70)],'none',K,.8)
    b+=w.poly([(0,0,8),(D,0,8)],'none',K,1.3)+w.poly([(0,0,8),(0,D,8)],'none',K,1.3)
    # wallpaper: moons and stars, very faint
    for u in range(30,760,58):
        for v in range(100,290,50):
            uu=u+(29 if (v//50)%2 else 0)
            if uu<750:b+=w.fa(uu,0,v,star(0,0,5,'#8b8892')).replace('/>',' opacity=".3"/>')+w.fm(0,uu,v,star(0,0,5,'#77707f')).replace('/>',' opacity=".3"/>')
    b+=w.poly([(0,0,Z),(D,0,Z),(D,-T,Z),(-T,-T,Z),(-T,D,Z),(0,D,Z)],'#f1ebe1')
    b+=w.poly([(D,0,0),(D,-T,0),(D,-T,Z),(D,0,Z)],'#b3a9a4')+w.poly([(0,D,0),(-T,D,0),(-T,D,Z),(0,D,Z)],'#c9c1ba')
    pq=lambda pts,f,o=1:P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in pts)+"Z",f,'none',0,f'data-f="1" opacity="{o}"')
    # soft darkness where walls and floor meet, and a warm pool of light in the middle of the room
    b+=pq([(0,0,0),(D,0,0),(D,150,0),(0,150,0)],'url(#aoR)',.999)+pq([(0,0,0),(0,D,0),(150,D,0),(150,0,0)],'url(#aoL)',.999)
    b+=pq([(0,0,0),(0,230,0),(0,230,Z),(0,0,Z)],'url(#aoC1)',.999)+pq([(0,0,0),(170,0,0),(170,0,Z),(0,0,Z)],'url(#aoC2)',.999)
    b+=pq([(0,0,0),(0,D,0),(0,D,Z),(0,0,Z)],SHC,.09)
    # plaster fallen off: bricks underneath
    def bricks(pl,u,v,rows):
        o=P("M"+"L".join(f"{a} {q}" for a,q in((-4,2),(-9,-12),(2,-26),(-3,-40),(14,-47),(34,-44),(48,-49),(62,-36),(58,-22),(66,-8),(50,3),(30,-1),(14,6)))+"Z",'#b9a79c',K,1.5,'data-f="1"')
        for i,(a,q,wd) in enumerate(rows):o+=P(f"M{a} {q}h{wd}v9h-{wd}Z",['#b48f80','#a88376','#bd9b8a','#a99087'][i%4],K,1.1,'data-f="1"')
        return pl(u,v,o+P("M-3 -40L14 -47L34 -44L48 -49L62 -36L60 -31L47 -43L33 -38L15 -41L2 -34Z",SHC,'none',0,'opacity=".22" data-f="1"'))
    RW=[(2,-10,20),(25,-10,20),(48,-10,11),(5,-22,17),(25,-22,20),(1,-34,20),(24,-34,20),(47,-34,10),(12,-45,15)]
    b+=bricks(lambda u,v,g:w.fm(0,u,v,g),556,204,RW)+bricks(lambda u,v,g:w.fa(u,0,v,g),534,222,RW[:-1])
    b+=bricks(lambda u,v,g:w.fm(0,u,v,G(g,0,0,.7)),14,238,RW)
    # rails that really stand out: ceiling beam, dado rail, skirting board
    def rail(z,h,d,c,sh,skip=()):
        o=pq([(0,0,z),(0,D,z),(0,D,z-sh),(0,0,z-sh)],SHC,.2)+w.box(0,0,z,d,D,h,WD1,c[1],c[1])
        for a0,a1 in((0,585),(683,D)) if z<200 else ((0,D),):o+=pq([(a0,0,z),(a1,0,z),(a1,0,z-sh),(a0,0,z-sh)],SHC,.2)+w.box(a0,0,z,a1-a0,d,h,WD1,c[0],c[1])
        return o
    b+=rail(72,6,6,('#c9b79f',WD2),9)+rail(0,9,5,('#b9c1b0','#a3ad9e'),0)+rail(286,14,11,('#c9b79f',WD2),15)
    for u in(24,446,712): # stepped wooden brackets under the beam
        b+=pq([(0,u+4,240),(0,u+18,240),(0,u+18,286),(0,u+4,286)],SHC,.2)+w.box(0,u-4,256,8,9,12,WD1,WD2,WD3)+w.box(0,u-5,268,15,11,18,WD1,WD2,WD3)
    for u in(150,350,498,664):
        b+=pq([(u-20,0,240),(u-5,0,240),(u-5,0,286),(u-20,0,286)],SHC,.2)+w.box(u-4,0,256,9,8,12,WD1,'#c9b79f',WD3)+w.box(u-5,0,268,11,15,18,WD1,'#c9b79f',WD3)
    w.bg.append(b)
    # board
    _put,_add=w.put,w.add
    def put(x,y,g,h=140,rr=14,sc=1):
        a,b=w.p(x,y);FS.append(translate(fall(g),a,b));AO.append(w.fl(x,y,C(0,0,rr*2.1+8,'url(#soft)','none',0)));_put(x,y,g,h,rr,sc)
    w.put=put
    bd=P("M0 -205H350V-72H0Z",WD2)+P("M9 -196H341V-81H9Z",'#66736d')
    ch=''.join(C(30+i*30,-178,8.5,'#e8e6da','none',0)+(C(30+i*30+[-6,-3,99,3,6][i],-178,8,'#66736d','none',0) if i!=2 else '') for i in range(5))
    ch+=L("M24 -152H120M24 -140H104M24 -128H126M24 -116H90",W,1.8)
    ch+=G(C(0,0,30,'none',W,2.3,27)+C(-10,-4,7,'none',W,2)+C(10,-4,7,'none',W,2)+C(-8,-3,2,'#f3eee5','none',0)+C(12,-3,2,'#f3eee5','none',0)+L("M-12 14q6 -8 12 0t12 0M-3 -4h6M0 4l7 5l-7 2M-22 -20l-10 -14l16 5M22 -20l10 -14l-16 5M-30 6l-12 4M-30 12l-10 8M30 6l12 4M30 12l10 8",W,2.1),215,-138)
    ch+=heart(292,-164,1.2).replace('fill="#111"','fill="#c9b3c4"')+L("M272 -104h44M280 -92h30",W,1.8)+star(276,-134,8,'#e8dfb9')+star(312,-140,6,'#e8dfb9')
    frame=P("M9 -196H341V-190H15V-81H9Z",SHC,'none',0,'opacity=".3" data-f="1"')
    w.bg.append(w.fa(170,0,0,slab(0,-205,350,-72,9,WD2,P("M9 -196H341V-81H9Z",'#66736d',K,1.8,'data-f="1"')+frame+P("M40 -170Q120 -186 200 -160Q150 -120 60 -128Z",'#e8e6da','none',0,'opacity=".07" data-f="1"')+ch)))
    w.bg.append(pq([(230,0,68),(352,0,68),(352,0,54),(230,0,54)],SHC,.2)+w.box(232,9,66,120,13,5,WD1,WD2,WD3)+''.join(G(P(f"M-6 -2L5 3.5L6 0L-5 -5.5Z",cc,K,1.1),*w.p(xx,16,72)) for xx,cc in((246,'#f3eee5'),(272,'#c9b3c4'),(292,'#e8dfb9')))+w.box(312,11,71,20,9,7,'#8f86a3','#cbb8a0','#7a6f8c'))
    w.bg.append(w.fa(40,0,0,P("M-9 -193H80V-76Q60 -84 36 -76Q12 -70 -9 -79Z",SHC,'none',0,'opacity=".2"'))+w.fa(40,0,0,P("M0 -205H86V-93H0Z",'#efe4d2',K,2,'data-f="1"')+P("M0 -205H86V-196Q43 -190 0 -196ZM0 -93H86V-102Q43 -98 0 -102ZM0 -205H7V-93H0Z",SHC,'none',0,'opacity=".13" data-f="1"')+L("M-6 -205H92M-6 -93H92",WD3,6)+C(43,-149,32,'#c9cede')+C(43,-149,15,'#8f86a3')+C(49,-152,12,'#c9cede','none',0)+''.join(star(43+25*math.cos(i*.785),-149+25*math.sin(i*.785),5,'#6c6a78') for i in range(8))))
    w.bg.append(w.fa(590,0,0,P("M-14 10V-128Q30 -184 74 -128V10Z",SHC,'none',0,'opacity=".2" data-f="1"')+P("M0 0V-140Q42 -196 84 -140V0Z",WD3,K,2,'data-f="1"')+G(P("M0 0V-140Q42 -196 84 -140V0Z",WD2,K,2,'data-f="1"')+D_("M4 -20h5M75 -20h5M4 -60h5M75 -60h5M4 -100h5M75 -100h5M5 -136l6 3M79 -136l-6 3M20 -158l4 6M64 -158l-4 6M42 -168v7",1.3),-5,5)+recess("M4 5V-131Q37 -175 70 -131V5Z",'#8d7865',P("M-30 40V-200H110V40Z",'#4f4b5b','none',0,'data-f="1"')+P("M-30 20H110V-10Q60 -26 -30 -6Z",'#6d6677','none',0,'opacity=".6"')+G(D_("M-2 -40q8 -5 6 -12M52 -110l6 -9M56 -105l9 -3",1.1,'#8b8892'),0,0),11)+C(30,-70,5,'#f0dfa6',K,1)+C(48,-70,5,'#f0dfa6',K,1)+C(31,-70,1.8,K,K,0)+C(49,-70,1.8,K,K,0)+P("M24 -52h32l-5 8l-5 -8l-6 8l-5 -8l-6 8Z",'#efe8dc','none',0)))
    w.bg.append(w.fa(690,0,0,P("M-10 -166H54V-84H-10Z",SHC,'none',0,'opacity=".2" data-f="1"')+P("M0 -178H60V-110L48 -98H0Z",'#efe4d2',K,2,'data-f="1"')+P("M60 -110L46 -112L48 -98Z",'#cfc2ad',K,1.5)+D_("M24 -181l5 4M36 -181l-5 4",1.6)+tint(froggy(1),None,'#bccab0').replace('<path',f'<path',1).join(['<g transform="translate(30 -112) scale(.9)">','</g>'])+L("M14 -106H46",K,1.6)))
    ARCH="M0 -90V-190Q32 -245 64 -190V-90Z"
    def win(op=0,ins='',over='',seed=0):
        o=P("M8 -76V-180Q40 -238 74 -180V-76Z",SHC,'none',0,'opacity=".2" data-f="1"')+P("M-7 -88V-192Q32 -258 71 -192V-88Z",'#c9b79f',K,2,'data-f="1"')+D_("M-6 -110h6M-6 -135h6M-6 -160h6M-6 -186l7 2M64 -110h7M64 -135h7M64 -160h7M64 -186l6 -3M8 -211l5 6M22 -223l3 7M42 -223l-3 7M56 -211l-5 6",1.2)
        sky_=P("M-20 -80V-260H90V-80Z",'url(#night)','none',0,'data-f="1"')+[C(20,-168,12,'#efe3c4','none',0)+C(25,-171,10.5,'#676c8a','none',0),'',P("M-20 -100L4 -128L14 -118L30 -146L48 -120L60 -132L90 -96V-80H-20Z",'#565870','none',0)+P("M27 -138h6v-12l-3 -6l-3 6Z",'#4d4e64','none',0)+C(30,-146,1.2,'#f0dfa6','none',0)][seed]+star(18,-190,5,'#efe6cf')+star(50,-150,4,'#efe6cf')+star(40,-208,5,'#efe6cf')
        bars='' if op else L("M32 -80V-226M-10 -140H74M-10 -180H74",K,5.6)+L("M32 -80V-226M-10 -140H74M-10 -180H74",'#efe8dc',3)
        o+=recess(ARCH,'#a99f9f',sky_+ins+bars)+P("M64 -90V-190Q58 -200 52 -207L52 -90Z",'#efe6da','none',0,'opacity=".0"')
        return o+over
    def sill(u):return pq([(0,u-10,80),(0,u+86,80),(0,u+86,64),(0,u-10,64)],SHC,.2)+w.box(0,u-10,81,15,86,7,WD1,WD2,WD3)
    w.bg.append(w.fm(0,60,0,win(0,over=D_('M36 -196l-6 14l9 8l-8 16M39 -174l14 6',1.3,'#efe8dc')+P('M18 -170l12 -5l5 11l-12 5Z','#cbb8a0',K,1.2)+D_('M21 -166l3 1M27 -169l3 1',1)))+sill(60)+G(P("M-13 0Q-15 -9 -6 -9Q-2 -15 6 -10Q14 -8 12 0Z",'#8d95a9',K,1.6)+D_("M-6 -5q5 3 10 0",1),*w.p(8,120,88),.8))
    w.bg.append(w.fm(0,420,0,win(1,seed=1))+sill(420))
    w.bg.append(w.fm(0,660,0,win(0,seed=2,over=P('M-14 -196Q8 -246 32 -234Q10 -200 6 -84Q-4 -80 -16 -84Z','#a595ab',K,1.7)+P('M78 -196Q56 -246 32 -234Q54 -200 58 -84Q68 -80 80 -84Z','#a595ab',K,1.7)+D_('M-7 -196Q-2 -140 -8 -88M4 -206Q4 -150 -1 -86M71 -196Q66 -140 72 -88M60 -206Q60 -150 65 -86',1)+P("M-9 -140Q0 -133 6 -140L6 -134Q0 -127 -10 -134ZM73 -140Q64 -133 58 -140L58 -134Q64 -127 74 -134Z",'#c2a262',K,1.2)+O("M-18 -238H82V-233H-18Z",WD3,1.6)+dot(-20,-235.5,4,'#c2a262',K,1.4)+dot(84,-235.5,4,'#c2a262',K,1.4)))+sill(660)+G(bt3(14),*w.p(8,694,88),.9))
    MAPC=[{'#7e9181':'#c2a262','#7a88a3':'#a5707a','#8f7a9b':'#6f8f94','#a08a6c':'#8f7a9b','#a5707a':'#7e9181','#6f8f94':'#a08a6c','#c2a262':'#7a88a3','#e9cfd2':'#dde6da','#efe7da':'#d9d3c4','#5f6590':'#8a5f6c','#b08e6f':'#8b7868','#d9cdbb':'#b9c3b0','#cf9468':'#8fa3c4','#b98b9c':'#e0c98a','#7f8b78':'#a5606a','#6d7a66':'#8a4f58','#8b8892':'#b08e6f','#e6ebe2':'#efe6da','#8e9bb3':'#b58b92','#c9b3c4':'#d9b9a0'}]
    def U(k,s_=.86):
        g=bt3(k);m=MAPC[0];g=re.sub('|'.join(m),lambda q:m[q.group(0)],g)
        return G(g+(P("M4 -8l5 2l-1 5l-5 -2Z",'#f3ece0',K,.9) if k%3==0 else D_("M-4 -15h8",1.3,'#a5606a') if k%3==1 else ''),0,0,s_*[.94,1.06,1][k%3],-1)
    SH=[[U(3),U(16),mon(2),U(17),U(10,.75),U(5),G(bk(8),0,0,.8),U(14),U(9)],[U(0),G(skull3(),0,0),U(7),U(18),mon(1),U(1),U(13),G(cd(4),0,0,.9),U(12)],[U(4),U(8),U(15),G(fr(3),0,0,.75),U(2),U(6),G(pk(2),0,0,.75),mon(3),G(lantern(0,0),0,-3,1.1)]]
    Y0,Y1,ZB,ZT,SD=160,392,104,266,24
    face=lambda y0,y1,z0,z1,x=0:[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)]
    bc=pq([(0,Y0+16,ZB-18),(0,Y1+17,ZB-18),(0,Y1+17,ZT-14),(0,Y0+16,ZT-14)],SHC,.24)
    bc+=w.poly(face(Y0,Y1,ZB,ZT),'#8d7a6c')+''.join(w.poly([(0,Y0+i*19.3,ZB),(0,Y0+i*19.3,ZT)],'none',K,.7) for i in range(1,12))
    bc+=w.poly([(0,Y0,ZB),(SD,Y0,ZB),(SD,Y0,ZT),(0,Y0,ZT)],'#b39f88')+pq(face(Y0,Y0+30,ZB,ZT),SHC,.16)+pq(face(Y0,Y0+13,ZB,ZT),SHC,.18)
    for u in(Y0+26,Y1-34):bc+=w.box(0,u,ZB-20,16,8,20,WD1,WD2,WD3)
    for n_,zz in enumerate((104,157,210)):
        up=pq(face(Y0,Y1,zz+(53 if n_<2 else 56)-15,zz+(53 if n_<2 else 56)),SHC,.3)+pq(face(Y0,Y1,zz+(53 if n_<2 else 56)-7,zz+(53 if n_<2 else 56)),SHC,.2)
        its='';ss=[]
        for i in range(9):
            a_,c_=w.p(12,Y0+16+i*24.6,zz+6);g=G(SH[n_][i],a_,c_,.92);its+=g;ss.append(translate(sil(g),-8,3))
        clip_=Polygon([w.p(*q) for q in face(Y0,Y1,zz+6,zz+53)]).union(Polygon([w.p(*q) for q in((0,Y0,zz+6),(SD,Y0,zz+6),(SD,Y1,zz+6),(0,Y1,zz+6))]))
        bc+=up+w.box(0,Y0,zz,SD,Y1-Y0,6,WD1,WD2,WD3)+sh_path(unary_union(ss).intersection(clip_),.26)+its
    bc+=w.box(0,Y1-1,ZB-3,SD+2,7,ZT-ZB+3,WD1,'#b9a58e',WD2)
    globe=school_globe()
    hatbox=hat_box()
    bc+=w.box(0,Y0-4,ZT,SD+6,Y1-Y0+12,8,'#d3c2ab',WD2,WD3)
    for g_,yy in((globe,196),(G(P("M-20 -2L16 -9L18 -3L-18 5Z",'#efe4d2',K,1.5)+dot(-19,1.5,3.6,'#d9c39c',K,1.3)+D_("M-3 -7l1 8",2.4,'#a5606a'),0,0),250),(hatbox,318),(G(bk(1),0,0,.8),366)):
        a_,c_=w.p(14,yy,ZT+8);g_=G(g_,a_,c_,.95);bc+=sh_path(translate(sil(g_),-7,3).intersection(Polygon([w.p(*q) for q in((0,Y0-4,ZT+8),(SD+6,Y0-4,ZT+8),(SD+6,Y1+8,ZT+8),(0,Y1+8,ZT+8))])),.24)+g_
    w.bg.append(bc)
    WL=[]
    # wall clutter: clock, hooks with a cloak, cobwebs, a crack, bunting of herbs
    WL.append(w.fm(0,552,0,C(0,-176,20,WD3,K,2)+G('<g>'+C(0,-176,20,'#efe4d2',K,2)+C(0,-176,15.5,'none',K,1)+D_("M0 -176L-6 -184M0 -176L9 -170",2)+D_("M0 -189v3M0 -166v3M-13 -176h3M10 -176h3",1.4)+O("M-3 -156v14q3 6 6 0v-14Z",'#c2a262',1.3)+'</g>',-5,5)))
    WL.append(w.fm(0,560,0,P("M-26 -100H36V-94H-26Z",WD2,K,1.4)+O("M-16 -94Q-26 -60 -22 -34L-10 -38L0 -33L10 -38Q8 -70 -4 -94Z",'#7a6f8c',1.7)+D_("M-12 -88Q-16 -60 -14 -40M-4 -88Q0 -60 1 -38",1)+O("M20 -94Q14 -78 16 -66L28 -66Q32 -78 26 -94Z",'#a5606a',1.6)+D_("M17 -80h12M16.4 -74h12",1.6,'#efe8dc')))
    for g_ in WL:w.bg.append(sh_path(translate(sil(g_),-9,9),.22)+g_)
    w.bg.append(w.fa(12,12,Z-15,cobweb(1)));w.bg.append(w.fm(0,752,Z-27,G(cobweb(1),0,0,1,-1)))
    w.bg.append(w.fa(150,0,0,D_("M0 -270l-7 16l8 9l-9 18l6 10M1 -245l11 7",1.2,'#8b8892')))
    w.bg.append('')
    a,c=w.p(0,452,100);WK=(G(bg('argyle',('#a595ab','#c6c2bf','#7a6f8c'),'messy','#8b7868','#e6cdb6',view='b',tx=-.5,arm='up',lg='trouser',lc='#66708a',nosh=1),a+14,c+20,.95,1,-18));w.bg.append(sh_path(translate(sil(WK),-10,9),.24)+WK)
    # rug
    x,y=392,372;g=C(0,0,150,'#8f86a3',K,2)+C(0,0,137,'#d8d0de',K,1.6)+C(0,0,126,'#a7b0c2',K,1.6)
    for i in range(20):an=i*math.pi/10;g+=star(113*math.cos(an),113*math.sin(an),7 if i%2 else 4,'#f0e8d8')
    g+=C(0,0,98,'#e6dfe2',K,1.6);q=[(98*math.cos(i*2*math.pi/7*3-1.57),98*math.sin(i*2*math.pi/7*3-1.57)) for i in range(7)];g+=L("M"+"L".join("%.1f %.1f"%a for a in q)+"Z",'#8f86a3',1.8)
    w.bg.append(w.fl(x,y,C(0,0,151,'#5f5878',K,2),-5)+''.join('' for _ in())+w.fl(x,y,g)+P('M%.0f %.0fm-190 0a190 110 0 1 0 380 0a190 110 0 1 0 -380 0Z'%w.p(x,y),'url(#pool)','none',0,'opacity=".99"'))
    a,b_=w.p(410,378);w.add(370,446,340,414,C(a,b_+8,42,'#4b4760','none',0,15).replace('/>',' opacity=".2"/>')+G(cauld(),a,b_+6,.98),80,10)
    st=''.join(C(a+dx,b_-76-dy,q,['#dfe6d8','#e2dcea','#dfe3ec'][i%3],K,1.6).replace('/>',f' opacity="{.95-i*.08:.2f}"/>') for i,(dx,dy,q) in enumerate(((-14,8,9),(6,16,12),(-10,34,14),(14,50,11),(0,70,15),(20,88,9),(4,106,7))))
    w.fg.append(st+star(a-30,b_-120,7,'#d9c47e')+star(a+38,b_-140,6,'#d9c47e')+star(a+24,b_-190,5,'#d9c47e'))
    t=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='shock',mouth='o',arm='up',fx=['cateye'],tx=-.8,ty=-.55,lash=1,lg='stripe',lc='#efe6d8',lc2='#7a6f8c',shoe='#5b5560',ex=witchhat('#7a6f8c','#e8dfb9')))
    w.put(322,384,G(t,sc=1.32)+G(mon(3),34,-164,.7)+L("M34 -208v34",K,1),210,18)
    # tables
    H=76;TW,TD=156,56
    def table(x,y,top,tk=0):
        s='';leg=7;pt=lambda u,v,z:(w.p(u,v)[0]+LX*z,w.p(u,v)[1]+LY*z)
        FS.append(Polygon([pt(x,y,H),pt(x+TW,y,H),pt(x+TW,y+TD,H),pt(x,y+TD,H)]))
        for a,c in((x+3,y+3),(x+TW-leg-3,y+3),(x+3,y+TD-leg-3),(x+TW-leg-3,y+TD-leg-3)):FS.append(Polygon([pt(a,c+leg,0),pt(a+leg,c,0),pt(a+leg,c,H),pt(a,c+leg,H)]).buffer(1))
        AO.append(w.fl(x+TW/2,y+TD/2,C(0,0,TW*.62,'url(#soft)','none',0,TD*.95)))
        for a,c in((x+3,y+3),(x+TW-leg-3,y+3)):s+=w.box(a,c,0,leg,leg,H-7,WD1,WD2,WD3)
        f=''
        for a,c in((x+3,y+TD-leg-3),(x+TW-leg-3,y+TD-leg-3)):f+=w.box(a,c,0,leg,leg,H-7,WD1,WD2,WD3)
        f+=w.box(x,y,H-8,TW,TD,8,'#d3c2ab',WD2,WD3)
        for i in range(3):p,q=w.p(x+8+i*20,y+12+i*16,H),w.p(x+60+i*30,y+12+i*16,H);f+=L("M%.1f %.1fL%.1f %.1f"%(*p,*q),'#a3907b',.9)
        f+=wear(w,x,y,H,tk)
        its='';ss=[]
        for tx,ty,g in sorted(top,key=lambda t:t[0]+t[1]):a,c=w.p(x+tx,y+ty,H);its+=G(g,a,c);ss.append(translate(affine_transform(fall(g),[.8,0,0,.8,0,0]),a,c))
        quad=Polygon([w.p(*q) for q in((x,y,H),(x+TW,y,H),(x+TW,y+TD,H),(x,y+TD,H))]).buffer(-1)
        if ss:f+=sh_path(unary_union(ss).intersection(quad),.24)
        f+=L('M'+'L'.join('%.1f %.1f'%w.p(*q) for q in((x+1.5,y+TD-2.5,H),(x+TW-2,y+TD-2.5,H),(x+TW-2,y+2,H))),'#f3e8d4',1.3)+its
        zz=[(x,y+TD,H-8),(x+TW,y+TD,H-8),(x+TW,y,H-8)];f+=P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in zz+[(q[0],q[1],q[2]) for q in zz[::-1]])+"Z",'none')
        return s,f
    sk_=[0]
    def stool(x,y):
        q_=lambda z:[(w.p(u,v)[0]+LX*z,w.p(u,v)[1]+LY*z) for u,v in((x-14,y-14),(x+14,y-14),(x+14,y+14),(x-14,y+14))]
        FS.append(Polygon(q_(0)).union(Polygon(q_(28))).convex_hull);AO.append(w.fl(x,y,C(0,0,34,'url(#soft)','none',0)))
        sk_[0]+=1;return stool3(w,x,y,NO[(round(x),round(y))]) if (round(x),round(y)) in NO else stool3(w,x,y,sk_[0]%3*2)
        s=shad(w,[(x-14,y-12,0),(x+18,y-12,0),(x+18,y+20,0),(x-14,y+20,0)])
        for a,c in((x-13,y-13),(x+8,y-13),(x-13,y+8),(x+8,y+8)):s+=w.box(a,c,0,5,5,22,WD1,WD2,WD3)
        return s+w.box(x-15,y-15,22,30,30,6,'#b9a9b9' if r.random()<.4 else '#b8bfae' if r.random()<.5 else '#b4bccb',WD2,WD3)
    S=lambda *a,**q:G(bg(*a,seat=True,**q),0,-10)
    HS=lambda n,**q:G(her(n,seat=True,**q),0,-10)
    N[0]+=1 # the sleeper
    TEACH=(646,612);BOOM=(500,502);BOARD=(985,470);BARTY=(877,760);GUS=(372,560);SPID=(962,610);PAIR=(930,430);FROGK=(520,655);DOOR=(1240,640);SKEL=(560,790);BOOK=(None,)
    def lk(xx,yy,t):
        h=w.p(xx,yy);hx,hy=h[0],h[1]-98
        return t if isinstance(t,dict) else glance(hx,hy,*t)
    RD=dict(tx=.22,ty=1);RL=dict(tx=-.25,ty=1)
    NO={(round(20+i*188+42+q*70),round(108+j*166+TD+29+d)):k for k,(i,j,q,d) in enumerate([(0,3,0,0),(1,0,0,1),(0,3,1,0),(1,3,0,0),(2,2,0,0),(1,3,1,0),(2,3,0,0),(2,2,1,0),(2,3,1,0),(3,3,0,0)])}
    NO.update({(round(20+3*188+42+70),108+3*166+TD+29):3+10,(round(20+188+42+70),108+TD+30):2+10,(round(20+3*188+42),108+166+TD+30):6+10,(round(20+3*188+42+70),108+166+TD+30):4+10})
    seats={(0,0):[lambda q:S('pinafore',('#7c8b99','','#b98b9c'),'puffs','#6b5d57','#ab8a72',hc2='#b98b9c',mood='happy',mouth='grin',arm='up',**q(BOOM)),lambda q:HS('theo',arm='read',bookc='#7a88a3',**q(RL))],
     (1,0):[lambda q:S('ruffle',('#8fa088','','#a595ab'),'locs','#55525e','#8a6c5a',hc2='#d9c48e',view='b',arm='wave',**q(dict(tx=.6,ty=0))),lambda q:S('blazer',('#66708a','#8b8892','#a5606a'),'bob','#c9b99f','#f1e0cf',view='b',arm='desk',**q(dict(tx=-.75,ty=0)))],
     (2,0):[lambda q:HS('juniper',arm='pointl',mood='happy',mouth='grin',**q(dict(tx=-.45,ty=.8))),lambda q:S('argyle',('#98a791','#c9b48c','#7f8b78'),'messy','#5f6470','#e6cdb6',mood='shock',mouth='wobble',arm='up',bt='tall',**q(SPID))],
     (3,0):[lambda q:HS('otis',arm='wave',**q(PAIR)),lambda q:S('toggle',('#b39c84','#8d95a9',''),'curl','#6b5d57','#ab8a72',mood='sleep',mouth='o',arm='down',tx=-.35,ty=.9)],
     (0,1):[lambda q:HS('pippa',arm='up',fx=['freckles','round','soot'],mouth='o',tx=-.4,ty=.75),lambda q:S('blazer',('#7f8b78','#8b7868','#c9b48c'),'messy','#ddd7cd','#f1e0cf',mood='shock',mouth='o',arm='wave',**q(BOOM))],
     (3,1):[lambda q:S('smock',('#c6cad9','','#8fa088'),'bunhi','#8b7868','#e6cdb6',hc2='#a595ab',view='b',arm='desk',**q(dict(tx=.65,ty=0))),lambda q:S('turtle',('#a595ab','',''),'bowl','#ddd7cd','#f3e6da',view='b',arm='up',bt='small',**q(dict(tx=-.7,ty=0)))],
     (0,2):[lambda q:torso(),lambda q:G(her('ines',seat=True,arm='one',mouth='tongue',tx=-1,ty=.25),2,-10)],
     (3,2):[lambda q:HS('isolde',arm='read',ex='',bookc='#a7b2cc',**q(TEACH)),lambda q:S('argyle',('#c9b99f','#8b7868','#a08a6c'),'pony','#a5674f','#f1e0cf',hc2='#8fa088',mood='calm',mouth='smile',arm='read',fx=['round','freckles'],bt='wide',bookc='#8f7a9b',**q(RD))]}
    BKS=[(1,0),(3,1)]
    BB=lambda k,s_=1:G(bt3(k),0,0,s_)
    tops={(0,2):[(58,10,nap()),(112,44,G(bk(0),0,-13,.85)),(28,40,BB(12)),(140,24,G(pap(1),0,0,.8))],
     (0,1):[(66,36,G(cauld('#d8cfa8'),0,-4,.42)+G(boom(.92).replace('fill="#fff"','fill="#efe3c0"').replace('fill="#111"','fill="#b98f6c"'),0,-52)),(130,22,BB(8)),(24,30,pap(3)),(108,44,G(bits(6),0,0,.8))],
     (1,3):[(80,30,G(g_guitar_(r),0,0,.98)),(20,28,BB(10)),(138,40,pap(8)),(118,18,G(bits(8),0,0,.85))],
     (2,3):[(24,28,cd(10)),(80,32,G(book2('#7e9181'),0,-14,.9)+G(mon(0),0,-10,.8)),(134,26,BB(5)),(116,44,G(bits(2),0,0,.8))],
     (0,3):[(28,30,fr(0)),(66,40,BB(2)),(120,30,ow(0)),(92,20,G(pap(2),0,0,.85))],
     (3,3):[(34,32,pk(1)),(80,22,BB(17)),(122,38,pap(9)+G(D_("M0 0Q4 -16 18 -24",1.6)+O("M4 -8Q8 -24 24 -28Q20 -14 4 -8Z",'#c9b3c4',1.3),2,-2)),(100,44,G(bits(4),0,0,.8))],
     (2,2):[(34,30,G(cauld('#c9bfd3'),0,-4,.42)+C(6,-34,5,'#ded5e6',K,1.4)+C(-4,-44,7,'#ded5e6',K,1.4)),(84,40,pap(5)),(130,24,BB(6)),(108,20,G(bits(11),0,0,.9))],
     (3,0):[(28,34,cd(9)),(118,34,mon(2)),(76,40,G(pap(12),0,0,.8))],
     (3,1):[(36,38,BB(13)),(80,40,pap(10)),(134,28,BB(14)),(108,24,G(bits(13),0,0,.8))],
     (2,0):[(46,38,mon(3)),(104,40,BB(1)),(138,30,cd(11))],
     (1,0):[(34,38,pap(7)),(80,36,BB(15)),(126,38,G(bk(6),0,0,.95))],
     (0,0):[(34,38,BB(7)),(70,40,BB(11)),(126,38,cd(0)),(100,30,G(pap(6),0,0,.7))],
     (3,2):[(34,38,ow(1)),(78,40,BB(9)),(106,38,BB(18)),(134,42,G(pap(4),0,0,.8))]}
    near=[(0,3),(1,3),(2,3),(3,3),(2,2)];ns=0;tn=0
    for i in range(4):
        for j in range(4):
            if (i,j) in((1,1),(2,1),(1,2)):continue
            x,y=20+i*188,108+j*166;lo,hi=table(x,y,tops.get((i,j),[]),tn);mid='';tn+=1
            if (i,j)==(0,1):
                a,c=w.p(x+92,y+55);mid='<g id="willow">'+dye(willow('crouch'),dict(k='#66636f',w='#f7eee3',z='#55525e')).join([f'<g transform="translate({a:.1f} {c:.1f}) scale(.8)">','</g>'])+'</g>';pos=(a,c)
            elif (i,j)==(3,2):mid=G(cat_loaf(),*w.p(x+80,y+44))
            elif (i,j)==(3,0):mid=G(mon(1),*w.p(x+90,y+44),1.4)
            elif (i,j)==(1,3):mid=G(pk(0),*w.p(x+90,y+40))
            w.add(x,x+TW,y,y+TD,lo+mid+hi,130,3)
            for q in(0,1):
                xx=x+42+q*70;ns+=1
                if (i,j) in BKS:
                    yn=y+TD+30;g=seats[(i,j)][q](lambda t:lk(xx,yn,t));w.add(xx-15,xx+15,yn-15,yn+15,stool(xx,yn)+G(g,*w.p(xx,yn),1),165,1)
                elif (i,j) in near:w.add(xx-15,xx+15,y+TD+14,y+TD+44,stool(xx,y+TD+29),40,2)
                else:
                    yy=y-20;g=seats[(i,j)][q](lambda t:lk(xx,yy,t));w.add(xx-15,xx+15,yy-15,yy+15,stool(xx,yy)+(G(g,*w.p(xx,yy)) if g else ''),165,1)
    # free kids: 2 at the board, 1 window, 1 guitar, legs, upside down, frog, skeleton dancer, book rider
    base=bg('hoodie',('#8d95a9','',''),'bob','#6b5d57','#e6cdb6',mood='calm',mouth='wobble',arm='carry',tx=.2,ty=-.8,lg='trouser',lc='#66636f',shoe='#efe8dc')
    top_=bg('pinafore',('#98a791','','#a595ab'),'curl','#ddd7cd','#ab8a72',view='b',tx=.6,arm='point',bt='small',lg='stripe',lc2='#98a791',nosh=1)+L("M31 -52l7 -5",'#f3eee5',3)
    w.put(296,34,base+G(top_,0,-105),260,14)
    N[0]+=1;leg=C(0,4,34,'#4b4760','none',0,11).replace('/>',' opacity=".2"/>')+G(cauld(),0,-4,.78)+G(dye(limb("M-6 0L-16 -34",'s',10)+limb("M6 0L20 -30",'s',10),dict(w='#f3eee5',z='#8a7a92'))+tint(B("M-20 -34h-6l-8 -10h16Z")+B("M18 -30h8l6 -11l-15 1Z"),'#6a5a50'),0,-39)
    w.put(300,738,leg,110,20)
    ups=tag('barty',her('barty',arm='shush',mouth='fang',tx=.35,ty=.3,ex=dot(20,-103,4.1,'#e4e0e6',K,1.8)+G(carrot(0,0,115),20,-109,1.7),nosh=1))
    w.put(500,296,C(0,2,20,'#4b4760','none',0,7).replace('/>',' opacity=".18"/>')+G(ups,0,-168,.92,1,180)+L("M-46 -170L46 -176",K,7)+L("M-46 -170L46 -176",'#b08e6f',3.4)+O("M-42 -175L-78 -182L-74 -170L-80 -158L-42 -165Z",'#c9b48c')+D_("M-46 -173L-72 -175M-46 -168L-72 -164",1.1)+D_("M-52 -192q6 -5 12 0M40 -194q6 -5 12 0",1.4),190,14)
    w.put(240,474,her('moss',tx=1,ty=.15,mood='kiss',mouth='kiss',arm='present',bt='n',ex=snail(-19,-70,.9))+G(froggy(1).replace('fill="#bccab0"','fill="#aebf9f"'),32,-54,.95)+''.join(tint(heart(x,y,s_),'#b58a9c') for x,y,s_ in((38,-104,1),(52,-116,.7),(30,-120,.6))),150,14)
    dn=bg('ruffle',('#8f7a9b','','#c9b48c'),'longwave','#c9b99f','#cfae92',mood='joy',mouth='grin',arm='none',lg='stripe',lc2='#8f7a9b',tx=.95,ty=.05)
    def ar(d,c='#efe8dc',s_='#cfae92'):x,y_=end(d);return tube(d,c)+dot(x,y_,4,s_,K,1.8)
    w.put(336,540,ar("M-41 -61Q-56 -62 -60 -80")+G(dn,-31,0)+G(skel2("M-8 -61Q-20 -54 -28 -44","M8 -61Q24 -60 28 -78"),30,0)+ar("M-23 -60Q-12 -52 0 -44")+G(note(0,0),72,-92)+D_("M-52 4q-8 3 -14 0M50 4q8 3 14 0",1.3),150,26)
    N[0]+=0
    nb='#8f7356';rider=G(book2('#8f7a9b'),0,-2,1.75)+G(her('nova',seat=True,arm='point',mood='happy',mouth='grin',tx=.85,ty=-.8),0,20)+tube("M-7 -9Q-11 4 -10 17",'#474a66')+tube("M7 -9Q11 4 11 17",'#474a66')+boot2(-10,28,nb,-1)+boot2(11,28,nb,1)+L("M-62 -6h-24M-60 3h-34M-60 12h-20",'#efe8dc',2)
    w.fg.append(G(rider,170,300,1.05,1,-6))
    # small life on the floor (no kids)
    def drop(x,y,g,rr=10):w.put(x,y,g,60,rr)
    lb=lambda k,**q:G(bt3(k),0,0,.95,1,q.get('rot',0))
    for x,y,g in((196,745,cat_arch()),(745,300,fr(1)),(40,735,G(bk(4),0,-4,1)),(740,745,mon(4)+dot(-6,0,4.6,'#5f6590',K,1.3,2.6)+dot(6,0,4.6,'#5f6590',K,1.3,2.6)+dot(9,-13,2.2,'#5f6590')+dot(12,-9,1.2,'#5f6590')),(420,570,mon(1)),(590,520,cat_yarn()),(200,420,G(bk(2),0,-4,.9)),(560,205,mon(0)),(745,480,cd(6)),(215,250,pk(2)),(395,748,bits(5)),(520,740,cat_walk()),(480,450,pap(11)),(195,600,bits(12)),(230,340,lb(19)),(745,560,G(bk(3),0,0,.95)),(585,600,G(bk(7),0,-12,.8)),(205,680,fr(2)),(470,520,bits(0)),(745,150,bits(10)),(590,440,bits(3)),(745,620,pk(3)),(250,600,bits(1)),(300,455,bits(7)),(650,745,pap(0)),(410,590,bits(14)),(395,600,G(mon(2),0,0,.8)),(30,560,G(bk(8),0,0,.95))):
        if w.free(x,y,7):drop(x,y,g,7)
    f=''
    def plane(x,y,q):return G(P("M-18 6L20 -6L-8 -14ZM-18 6L-8 -14L-4 -1Z",'#f6efe2',K,1.7)+L("M-30 12q-10 6 -20 2t-20 4",K,1.2,'stroke-dasharray="4 5"'),x,y,1,1,q)
    for k_,(x,y,q) in enumerate(((590,330,-10),(985,745,8),(330,700,0),(1100,640,8),(760,250,0))):f+=G(fly(k_),x,y,1,1,q)
    for k_,(x,y) in enumerate(((470,470),(655,300),(835,385),(300,610),(1010,480),(1150,600))):f+=G(fl_cd(k_),x,y)
    w.fg.append(f)
    bt_=lambda s:tint(bat(s),'#484659')
    for x,y,s_,g in((330,110,1.2,bt_(1)),(1010,70,1,tint(bat2(),'#484659')),(950,150,1,ow(2)+P("M-16 4h32v20h-32Z",'#f3ece0',K,1.8)+L("M-16 4L0 15L16 4",K,1.6)),(110,1180,1,cloud('#8c8ba1')),(1290,1130,1.1,cloud('#8c8ba1')),(270,1290,.9,cloud2('#7b7a92',0)),(1190,1260,.8,cloud2('#7b7a92',1)),(1290,1100,1,cat_curl()+zzz(22,-30).replace('stroke="#111"','stroke="#efe6cf"')),(60,90,.8,cloud2('#74748c',2))):w.fg.append(G(g,x,y,s_))
    print('kids',N[0]+1,'seats',ns)
    fc="M"+"L".join("%.1f %.1f"%w.p(*q) for q in((0,0),(D,0),(D,D),(0,D)))+"Z"
    floor=Polygon([w.p(*q) for q in((5,5),(D,5),(D,D),(5,D))])
    w.bg.append(''.join(AO)+sh_path(unary_union([g.buffer(0) for g in FS]).intersection(floor),.25)+TRAIL(w))
    return save('classroom',w.svg())
