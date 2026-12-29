from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Stage(D,71,58);w,r=S.w,S.r
    b=S.sky(n=300)+C(700,120,240,'url(#glow)','none',0).replace('/>',' opacity=".55"/>')+dot(700,120,74,'#efe3c4',K,1.8)+dot(676,98,12,'#e2d3ae')+dot(722,144,16,'#e2d3ae')+dot(732,96,7,'#e2d3ae')+dot(690,150,6,'#e2d3ae')
    b+=S.rock('#9c938f',[(3,D_('M0 -6Q-8 10 0 24T-2 52',2.4,'#7d6a5e')+D_("M4 -6Q10 6 6 20",1.8,'#7d6a5e')),(7,D_("M0 -6Q-6 14 2 30",2.4,'#7d6a5e')),(12,lantern(0,44)+D_("M0 -8V28",1.4)),(10,D_('M0 -6Q8 12 0 26T3 46',2.2,'#7d6a5e'))])
    # the ground, cut open: earth, roots, bones, a lost boot and one very surprised mole
    E=58
    for a in((0,D,D,D,'#8d7a6e'),(D,D,D,0,'#776760')):
        b+=w.poly([(a[0],a[1],0),(a[2],a[3],0),(a[2],a[3],-E),(a[0],a[1],-E)],a[4])
        F=w.fa if a[1]==a[3] else w.fb;X0=(0,D) if a[1]==a[3] else (D,D)
        for i in range(34):b+=F(*X0,0,G(dot(0,0,r.uniform(1.6,4.4),r.choice(['#a5968a','#6d5c54','#b3a596']),K if i%3==0 else 'none',1),r.uniform(10,760),r.uniform(14,52)))
        b+=F(*X0,0,P("M0 0H770V7"+''.join(f"Q{770-i*20-10} {r.uniform(9,16):.0f} {770-i*20-20} {r.uniform(5,9):.0f}" for i in range(38))+"L0 7Z",'#7f8b72',K,1.3,'data-f="1"'))
    bone=lambda:O("M-10 -2Q-15 -7 -11 -9Q-7 -10 -7 -5L7 -5Q7 -10 11 -9Q15 -7 11 -2Q15 3 11 5Q7 6 7 1L-7 1Q-7 6 -11 5Q-15 3 -10 -2Z",'#efe6d6',1.4)
    for x,g in((70,G(bone(),0,34,1,1,20)),(190,G(skull3(),0,46,1.05,1,-14)),(300,D_("M0 8Q-6 20 2 30T-2 50M2 24q8 4 10 12M-1 16q-8 2 -10 10",2.2,'#5f5049')),(410,tag('x1','')+G(O("M-22 12V-8L-14 -14H14L22 -8V12Z",'#8b6f5e',1.6)+D_("M-22 -2H22M-6 -14V12M8 -14V12",1.1),0,38)),(520,tag('mole',G(P("M-20 14Q-22 -14 0 -14Q22 -14 20 14Z",'#4f434a',K,1.6)+dot(0,2,10,'#8a7f8c',K,1.6,11)+dot(0,5,3,'#c98f86',K,1)+dot(-3.6,-1,1.2,K)+dot(3.6,-1,1.2,K)+D_("M-9 5h-6M9 5h6M-8 8l-6 2M8 8l6 2",1)+O("M-14 14q-1 -6 4 -6q4 1 3 6ZM14 14q1 -6 -4 -6q-4 1 -3 6Z",'#c9a3ac',1.2),0,36))),(640,G(bits(10),0,38))):b+=w.fa(x,D,0,g)
    for u,g in((90,G(bone(),0,40,.9,1,-30)),(210,tag('chest',G(O("M-14 8V-6H14V8Z",'#a5707a',1.5)+O("M-15 -6Q0 -18 15 -6Z",'#8f5e68',1.5)+dot(0,0,3,'#c2a262',K,1),0,38))),(330,D_("M0 8Q8 18 0 30T4 52M4 26q-8 4 -10 14",2.2,'#5f5049')),(450,G(D_("M-16 6Q-8 -8 0 2T16 -4",5)+D_("M-16 6Q-8 -8 0 2T16 -4",2.6,'#c9a3ac'),0,36)),(580,G(bt3(16),0,44)),(690,G(bone(),0,30,.8,1,50))):b+=w.fb(D,D-u,0,g)
    b+=w.poly([(0,0,0),(D,0,0),(D,D,0),(0,D,0)],'#a9b09a')
    for _ in range(46):x,y=r.uniform(20,D-60),r.uniform(20,D-60);b+=w.fl(x,y,P("M0 0Q20 -14 44 -4Q62 4 48 22Q22 34 4 22Q-14 12 0 0Z",r.choice(['#8f9a84','#bcbfa6','#98a08f','#b3a994']),'none',0,f'data-f="1" opacity="{r.uniform(.3,.6):.2f}"'))
    # winding path of pale stones, marigold petals along it
    way=[(560,770),(548,690),(470,610),(402,520),(380,430),(400,330),(470,250),(520,150),(520,20)];way2=[(400,470),(300,500),(200,470),(110,420),(30,410)];way3=[(400,470),(520,450),(640,480),(770,470)]
    pl=LineString(way).buffer(33).union(LineString(way2).buffer(26)).union(LineString(way3).buffer(26)).buffer(20).buffer(-20).intersection(Polygon([(2,2),(768,2),(768,768),(2,768)]))
    pp=affine_transform(pl,[c30,-c30,.5,.5,700,400]).simplify(1.6);b+=P(geo(pp),'#d3c8b8',K,1.4,'data-f="1"');cob='';cob2=''
    for i in range(520):
        x,y=r.uniform(6,764),r.uniform(6,764);
        from shapely.geometry import Point
        if pl.contains(Point(x,y).buffer(8)):
            e=w.fl(x,y,'').split('matrix(')[1].split(')')[0];q_=r.uniform(5,9);X,Y=w.p(x,y);st=f"M{X-q_:.1f} {Y:.1f}q{q_*.3:.1f} {-q_*.62:.1f} {q_:.1f} {-q_*.58:.1f}t{q_*.95:.1f} {q_*.6:.1f}q{-q_*.3:.1f} {q_*.6:.1f} {-q_:.1f} {q_*.56:.1f}t{-q_*.95:.1f} {-q_*.58:.1f}Z"
            if i%2:cob+=st
            else:cob2+=st
    b+=P(cob,'#e3dacb','#8b838a',.8,'data-f="1"')+P(cob2,'#c2b6ab','#8b838a',.8,'data-f="1"')
    pet='';
    for i in range(150):
        P0=pl.exterior.interpolate(r.uniform(0,pl.exterior.length));X,Y=w.p(P0.x+r.uniform(-9,9),P0.y+r.uniform(-9,9));pet+=f"M{X:.1f} {Y:.1f}q2 -3 4 -1q0 3 -4 1Z"
    b+=P(pet,ORG,K,.6,'data-f="1"')
    gr=''
    for _ in range(170):
        x,y=r.uniform(10,D-10),r.uniform(10,D-10)
        if not pl.contains(Point(x,y)):X,Y=w.p(x,y);gr+=f"M{X-3:.0f} {Y:.0f}l-2 -6M{X:.0f} {Y:.0f}v-8M{X+3:.0f} {Y:.0f}l2 -6"
    b+=D_(gr,1.1,'#6f7a64')
    w.bg.append(b)
    TR=lambda n,g:tag(n,g)
    # ================= back edges: iron fence and gate
    def fence(u0,u1,side):
        o='';n=int((u1-u0)/11);q=(lambda u,z:w.p(u,8,z)) if side=='a' else (lambda u,z:w.p(8,u,z))
        for z in(16,58):o+=L("M%.1f %.1fL%.1f %.1f"%(*q(u0,z),*q(u1,z)),'#55525e',3)
        d=''.join("M%.1f %.1fL%.1f %.1f"%(*q(u0+i*11+5,0),*q(u0+i*11+5,66+(i%4==0)*8)) for i in range(n));o+=L(d,'#55525e',2.2)+''.join(P("M%.1f %.1fl3 6l-3 5l-3 -5Z"%(q(u0+i*11+5,72+(i%4==0)*8)),'#55525e','none',0) for i in range(n))
        return o
    def pillar(x,y,g,h=92):
        S.cbox(x,y,26,26,h);w.add(x,x+26,y,y+26,w.box(x,y,0,26,26,h,'#c3bcb8','#a69da3','#8d8590')+D_(''.join("M%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*w.p(x,y+26,z),*w.p(x+26,y+26,z),*w.p(x+26,y,z)) for z in(24,48,70)),1)+w.box(x-4,y-4,h,34,34,8,'#cfc8c4','#a69da3','#8d8590')+S.top([w.p(*q) for q in((x-4,y-4,h+8),(x+30,y-4,h+8),(x+30,y+30,h+8),(x-4,y+30,h+8))],[(*w.p(x+13,y+13,h+8),g)]),h+60,1)
    w.bg.append(fence(236,466,'a')+fence(566,744,'a')+fence(600,744,'b'))
    pillar(466,0,G(pk(0),0,2));pillar(540,0,G(ow(1),0,2));pillar(744,0,G(cat_arch(),0,2,.86));pillar(0,744,G(pk(1),0,2))
    a,c=w.p(492,13);a2,c2=w.p(540,13)
    # ================= chapel in the back corner
    x,y,W2,D2,h=30,30,150,120,128;S.cbox(x,y,W2,D2,h+50)
    col=('#cfc6bf','#c6bcb8','#a79ca4');ch=w.box(x,y,0,W2,D2,h,*col)
    A_="M0 4V-62Q0 -92 26 -98Q52 -92 52 -62V4Z"
    inn=P("M-20 20V-120H80V20Z",'#f0d9a4','none',0,'data-f="1"')+C(26,-30,60,'url(#glow)','none',0)+P("M-20 20V-4H80V20Z",'#c9a97c','none',0)+O("M10 -4V-26H42V-4Z",'#efe4cf',1.4)+D_("M26 -26V-56M16 -46H36",3)+''.join(P(f"M{q} -26h4v-9h-4Z",CRE,K,1) for q in(12,36))
    ch+=w.fa(x,y+D2,0,P("M-10 0H34V-4H-10Z",SHC,'none',0,'opacity="0"')+D_("M0 -12H150M6 -104l12 4M118 -52l14 3l-5 9M20 -40h12M124 -22h14",1.1,'#9d9290')+G(P("M-6 4V-64Q-6 -98 26 -106Q58 -98 58 -64V4Z",'#a79ca4',K,1.8,'data-f="1"')+recess(A_,'#8d8590',inn,10),49,0))
    ch+=w.fb(x+W2,y+D2,0,''.join(G(recess("M0 -40V-72Q0 -88 10 -92Q20 -88 20 -72V-40Z",'#7f7684',P("M-20 -20V-120H50V-20Z",c_,'none',0,'data-f="1"')+D_("M10 -20V-110M-10 -58H40",1.6),0).replace('rc','rq'),q,0) for q,c_ in((20,'#8f7a9b'),(74,'#7e9181'))))
    # gable roof, ridge along y
    e=9;rd=x+W2/2;top=h+66
    ch+=w.poly([(x,y+D2,h),(x+W2,y+D2,h),(rd,y+D2,top-6)],'#c6bcb8')+w.fa(rd,y+D2,h+26,dot(0,0,13,'#a79ca4',K,1.8)+dot(0,0,9,'#8f7a9b',K,1.2)+D_("M0 -9V9M-9 0H9M-6 -6L6 6M6 -6L-6 6",1.2))
    ch+=w.poly([(x+W2+e,y+D2+e,h-7),(x+W2+e,y-4,h-7),(rd,y-4,top),(rd,y+D2+e,top)],'#77708a')+w.poly([(x-e,y+D2+e,h-7),(rd,y+D2+e,top),(rd,y+D2+e,top-9),(x-e+8,y+D2+e,h-10)],'#5f5a70')+w.poly([(x+W2+e,y+D2+e,h-7),(rd,y+D2+e,top),(rd,y+D2+e,top-9),(x+W2+e-8,y+D2+e,h-10)],'#5f5a70')
    ti=''
    for i in range(1,8):
        t=i/8;u=rd+(x+W2+e-rd)*t;z=top+(h-7-top)*t;ti+="M%.1f %.1fL%.1f %.1f"%(*w.p(u,y+D2+e,z),*w.p(u,y-4,z));u2=rd+(x+W2+e-rd)*(t-.125);z2=top+(h-7-top)*(t-.125)
        for j in range(11):yy=y+j*12+(i%2)*6;ti+="M%.1f %.1fL%.1f %.1f"%(*w.p(u2,yy,z2),*w.p(u,yy,z))
    ch+=D_(ti,1,'#5b566c')
    a,c=w.p(rd,y+D2+2,top);ch+=L(f"M{a} {c}v-34M{a-10} {c-24}h20",K,6)+L(f"M{a} {c}v-34M{a-10} {c-24}h20",'#c2a262',2.6)
    # Nova found the best seat
    a,c=w.p(rd,y+44,top);ch+=G(kid('nova',seat=True,mood='happy',mouth='o',tx=.55,ty=-.85),a,c+20)+tube(f"M{a-6} {c+1}L{a-2} {c+22}",'#474a66')+tube(f"M{a+7} {c+1}L{a+14} {c+24}",'#474a66')+boot2(a-2,c+31,'#8f7356',1)+boot2(a+14,c+33,'#8f7356',1)
    w.add(x,x+W2+4,y,y+D2+4,ch,330,2)
    # ================= wall of niches, no two alike
    nx,ny,nl,nh=8,214,300,150;S.cbox(nx,ny,30,nl,nh)
    nw=w.box(nx,ny,0,30,nl,nh,'#d3cbc4','#a69da3','#c3b9b6')+PQ(w,[(38,ny,0),(38,ny+nl,0),(38,ny+nl,8),(38,ny,8)],SHC,.2)
    G0=[lambda:lines(3,-24,9)+posy(r,3,.7),lambda:cd(1),lambda:photo(0),lambda:G(mon(1),0,0,.8),lambda:mot(0),lambda:posy(r,5,.85),lambda:photo(1),lambda:G(cd(4),-6,0,.8)+G(calaca(PUR,ORG),7,0,.8),lambda:G(bread(),0,0,.9),lambda:G(fr(1),0,0,.72),lambda:photo(2),lambda:G(bt3(16),0,0,.9),lambda:tag('nichecat',G(cat_curl('#8b8892'),0,-2,.62)),lambda:G(cd(9),0,0,.85),lambda:G(calaca(ROS,CRE),0,0,1.2),lambda:G(mon(3),0,-3,.9),lambda:photo(3),lambda:posy(r,4,.9)+G(cd(0),0,0,.7)]
    k=0
    for row in range(3):
        for cl in range(6):
            u=ny+8+cl*48.5;z=8+row*46;shp="M0 0V-28Q0 -39 20 -39Q40 -39 40 -28V0Z"
            open_=(k*7)%5!=0;body=G(G0[k](),20,-1,1,-1)
            if open_:nw+=w.fm(38,u,z,recess(shp,'#94899a',P("M-20 20V-70H70V20Z",'#6a5f70','none',0,'data-f="1"'),9).replace('rc','rn')+P("M0 0L9 -9H49V0Z",'#b3a8ac','none',0,'data-f="1" opacity="0"'))+G(G0[k](),*w.p(32,u+20,z+1))
            else:nw+=w.fm(38,u,z,P(shp,'#cfc6bf',K,1.8,'data-f="1"')+P("M4 -3V-27Q4 -35 20 -35Q36 -35 36 -27V-3Z",'none',K,1)+G(mot(k+3)+lines(2,-20,9),20,8,.72,-1))
            k+=1
    nw+=w.box(nx-3,ny-4,nh,40,nl+8,9,'#dcd5ce','#a69da3','#b3a9a9')+S.top([w.p(*q) for q in((5,ny-4,159),(45,ny-4,159),(45,ny+nl+4,159),(5,ny+nl+4,159))],[(*w.p(24,ny+24,159),G(cd(5),0,0)),(*w.p(24,ny+84,159),G(posy(r,6),0,0)),(*w.p(24,ny+150,159),G(raven(0,-4,1.15),0,0)),(*w.p(24,ny+214,159),G(pk(3),0,0,.9)),(*w.p(24,ny+272,159),G(calaca(BLU,ROS),0,0,1.3))])
    w.add(nx,nx+30,ny,ny+nl,nw,240,2)
    # ================= the flower altar
    x,y=268,64;tiers=[(0,0,176,104,26),(12,0,152,72,52),(24,0,128,40,78)];S.cbox(x,y,176,104,30);S.cbox(x+24,y,128,40,84)
    al='';cl=[('#efe4d8','#b98b9c','#9c7484'),('#e6dcea','#8f7a9b','#786585'),('#f0e2c8','#cf9468','#b07a52')]
    T_=[[(16,92,cd(8)),(44,90,G(bread(),0,0)),(74,92,G(calaca(PUR,ORG),0,0,1.1)),(102,90,G(bt3(10),0,0,.95)),(132,92,G(posy(r,5),0,0)),(160,92,cd(1))],[(24,60,G(photo(3),0,0)),(52,60,cd(9)),(80,58,G(photo(1),0,0,1.1)),(110,60,G(calaca(ROS,CRE),0,0,1.1)),(136,60,G(cd(11),0,0)),(154,60,G(photo(4),0,0))],[(38,28,cd(2)),(68,26,G(photo(2),0,0,1.15)),(98,24,G(photo(0),0,0,1.45)),(126,26,cd(7))]]
    for i,(dx,dy,ww,dd,z) in enumerate(tiers):
        t,a_,b2=cl[i];zz=z-26;al+=w.box(x+dx,y,zz,ww,dd,26,t,a_,b2)
        lace="M0 0H%d"%ww+''.join(f"L{ww-q*11-5.5:.1f} 9L{ww-q*11-11:.1f} 0" for q in range(ww//11))+"Z";al+=w.fa(x+dx,y+dd,z,P(lace,'#f3ece0',K,1.2,'data-f="1"')+''.join(dot(q*22+11,16,2.4,t) for q in range(ww//22)))
        its=[(*w.p(x+u,y+v,z),g) for u,v,g in T_[i]];al+=S.top([w.p(*q) for q in((x+dx,y,z),(x+dx+ww,y,z),(x+dx+ww,y+dd,z),(x+dx,y+dd,z))],its)
    # marigold arch behind it
    p0,p1=w.p(x+6,y+6,30),w.p(x+170,y+6,30);n=34;ar_='';ap=[]
    for i in range(n+1):
        t=i/n;an=math.pi*t;X=(p0[0]+p1[0])/2+(p0[0]-p1[0])/2*math.cos(an);Y=p0[1]+(p1[1]-p0[1])*(.5-.5*math.cos(an))-132*math.sin(an)**.8;ap.append((X,Y))
    ar_=L("M"+"L".join("%.1f %.1f"%q for q in ap),K,9)+L("M"+"L".join("%.1f %.1f"%q for q in ap),GRN,5)+''.join(leaf(X,Y,i*77%360,GRN,.8) for i,(X,Y) in enumerate(ap) if i%3==0)+''.join(flw(X+r.uniform(-3,3),Y+r.uniform(-3,3),r.uniform(6,8.6),[ORG,'#d9a878','#c97f5e',ORG,'#b98b9c'][i%5]) for i,(X,Y) in enumerate(ap))
    w.add(x,x+176,y,y+104,ar_+al,250,2)
    # ================= trees
    tr,tips=tree(r,300);bx=w.p(664,120)
    hangs='';hk=[lambda:lantern(0,26)+D_("M0 0V8",1.2),lambda:G(calaca(PUR,ORG),0,28,.9)+D_("M0 0V10",1.2),lambda:G(star(0,16,8,'#d9c48e'),0,0)+D_("M0 0V8",1.2),lambda:G(cd(6),0,26,.8)+D_("M-5 12L0 0L5 12",1.2),lambda:G(flw(0,16,7,ROS),0,0)+D_("M0 0V10",1.2)]
    low_=sorted(tips,key=lambda q:-q[1])[:14:2]
    for i,(X,Y) in enumerate(low_):hangs+=G(hk[i%5](),X,Y)
    S.put(664,120,tr+hangs,320,16)
    tr2,tips2=tree(r,190,'#7d7078');S.put(84,664,tr2+''.join(G(hk[(i*2+1)%5](),X,Y,.9) for i,(X,Y) in enumerate(sorted(tips2,key=lambda q:-q[1])[:9:2]))+G(tint(bat(1),'#484659'),10,-150,.7,1,180),210,13)
    # ================= gravestones: fourteen ideas
    def grave(x,y,sh,m,si,side='a',extra='',z=9,t=11,lean=0,n=3,name='',front=''):
        fc,sd=STN[si%6];shp=SH.get(sh,sh)
        if side=='a':
            base=w.box(x-26,y-4,0,52,t+10,z,shade_(fc,.1),shade_(fc,-.12),sd);o,f,bd=ext3(w,x,y,z,shp,t,fc,sd,(mot(m) if m is not None else '')+lines(n)+front);box=(x-26,x+26,y-4,y+t+6)
        else:
            base=w.box(x-4,y-26,0,t+10,52,z,shade_(fc,.1),sd,shade_(fc,-.12));o,f,bd=ext3(w,x,y,z,shp,t,fc,sd,G((mot(m) if m is not None else '')+lines(n)+front,0,0,1,-1),'b');box=(x-4,x+t+6,y-26,y+26)
        hh=95;S.FS.append(Polygon([S.pt(u,v,q) for u,v,q in((box[0]+7,box[3]-2,0),(box[1]-7,box[2]+2,0),(box[1]-7,box[2]+2,58),(box[0]+7,box[3]-2,58))]).convex_hull);S.AO.append(w.fl((box[0]+box[1])/2,(box[2]+box[3])/2,C(0,0,46,'url(#soft)','none',0,40)))
        cr=P(geo(bd.buffer(-1).difference(translate(bd,5,-5))),SHC,'none',0,'opacity=".14"')
        g=base+o+f+cr+extra
        w.add(*box,tag(name,g) if name else g,120,1)
    fl=lambda x,y,n=5,s=1:G(posy(r,n,s),*w.p(x,y))
    moss=lambda x,y,z:''.join(G(P("M-7 0Q-8 -6 -2 -6Q4 -9 8 -3Q9 2 0 2Q-6 3 -7 0Z",'#8fa088',K,1),*w.p(x+q,y,z+v)) for q,v in((-14,3),(12,9)))
    grave(300,236,'round',0,0,extra=fl(300,262,6))
    grave(110,196,'gothic',3,2,extra=G(cd(8),*w.p(96,222)))
    grave(606,196,'shoulder',1,1,extra=moss(606,208,10))
    grave(736,56,'cat',None,4,front=D_("M-9 -42q3 -4 6 0M3 -42q3 -4 6 0M-2 -36l2 2l2 -2M-15 -37h-7M-15 -34l-6 2M15 -37h7M15 -34l6 2",1.7,ik),extra=G(bits(2),*w.p(716,82)))
    grave(130,320,'heart',None,3,front=D_("M-2 -42l5 8l-7 6l5 8",1.7,ik),extra=fl(146,342,4))
    grave(246,390,'square',12,5,extra=G(bt3(10),*w.p(262,416),.8))
    grave(150,560,'coffin',10,1,extra=G(cd(6),*w.p(170,584)))
    grave(300,596,cross(1),None,0,n=0,front=dot(0,-40,5,'none',ik,1.6)+D_("M0 -8V-24M-3 -18h6",1.3,ik),extra=fl(284,620,5))
    grave(236,694,'cloudy',7,4,extra=moss(236,706,10))
    grave(386,700,'broken',5,2,extra=G(P("M-10 0L-6 -9L2 -7L9 -10L11 0Z",'#b9aeb4',K,1.5),*w.p(414,722)))
    grave(636,330,'moon',None,3,n=0,front=star(8,-46,6,ik)+star(16,-54,3,ik),extra=fl(616,352,4))
    grave(728,404,'pot',None,5,front=D_("M-9 -22Q0 -28 9 -22M-8 -16H8",1.4,ik)+heart(0,-30,.5).replace('#111',ik),n=0,extra=G(bt3(17),*w.p(708,428),.8))
    grave(258,540,'fish',None,4,front=dot(-3,-52,3,ik)+D_("M-12 -40q6 6 12 0t12 0M-12 -30q6 6 12 0t10 0M4 -58l6 4",1.5,ik),n=0,extra=G(bt3(13),*w.p(282,566),.8))
    grave(742,690,'tiny',13,0,n=0,z=6,front='',extra=fl(724,712,3,.8)+G(cd(3),*w.p(746,716),.75))
    grave(150,440,'house',6,3,extra='')
    # the stone nobody lit a candle for
    bw=G(O("M0 0Q-10 -11 -19 -8Q-20 2 -17 8Q-9 8 0 0Z",'#8b8290',1.6)+O("M0 0Q10 -11 19 -8Q20 2 17 8Q9 8 0 0Z",'#8b8290',1.6)+D_("M-14 -7q-2 7 0 13M-9 -6q-2 5 0 9M14 -7q2 7 0 13M9 -6q2 5 0 9",2,'#d9d3da')+O("M-2 2L-9 18L-4 16L-1 19ZM2 2L9 17L5 16L1 19Z",'#8b8290',1.4)+dot(0,0,3.6,'#8b8290',K,1.3),0,-60)
    grave(728,548,'round',2,1,n=0,name='stone',front=D_("M-12 -20H-4M0 -20H12M-10 -13H10",1.2,ik)+bw,extra=''.join(leaf(*w.p(728+q,570+v),an,'#8fa088',.8) for q,v,an in((-18,2,70),(-6,8,-50),(14,-2,120))))
    # ================= monuments
    # Death kisses a lady's hand (a stone one)
    x,y=296,300;S.cbox(x,y,96,60,26);k_=w.box(x-6,y-6,0,108,72,8,'#cfc6bf','#aca19f','#8d8590')+w.box(x,y,8,96,60,22,'#c3bcb8','#aea4a4','#8d8590')+w.fa(x,y+60,8,mot(0) and G(mot(0),48,32,.62)+D_("M12 -11H30M66 -11H84",1.4,ik))
    a,c=w.p(x+48,y+30,30);st='#cdc6c2'
    death=O("M10 0Q6 -34 16 -58Q18 -84 38 -84Q58 -82 56 -54Q66 -26 62 0Q36 6 10 0Z",'#a9a2ab')+D_("M22 -46Q18 -22 20 -2M46 -44Q52 -22 50 -2",1.2)+O("M22 -60Q18 -78 34 -80Q48 -78 46 -62Q42 -52 32 -52Q24 -52 22 -60Z",'#66606c',1.6)+O("M20 -64Q18 -76 30 -77Q41 -76 40 -65Q38 -60 34 -60V-55H25V-59Q20 -60 20 -64Z",'#ddd6d0',1.5)+dot(25,-67,2.8,'#66606c')+dot(33,-67,2.8,'#66606c')+D_("M27 -58v3M30 -58v3",1)+tube("M26 -44Q16 -38 4 -46",'#a9a2ab',9)
    lady=O("M-46 0Q-44 -36 -32 -52Q-34 -66 -22 -66Q-12 -66 -14 -52Q-4 -34 -2 0Q-24 6 -46 0Z",st)+D_("M-32 -40Q-38 -20 -36 -2M-18 -42Q-14 -20 -14 -2M-25 -44V0",1.1)+dot(-22,-80,14,st,K,1.8,15)+O("M-36 -76Q-40 -98 -21 -97Q-6 -96 -9 -78Q-14 -88 -22 -90Q-32 -86 -36 -76Z",'#b5adae',1.6)+dot(-33,-92,7,'#b5adae',K,1.6)+D_("M-20 -80q2 2 5 0M-12 -80q1 2 3 0M-15 -73q2 1 4 0",1.4)+tube("M-16 -56Q-6 -58 6 -50",st,8)+dot(8,-49,3.8,st,K,1.5)
    pig=G(O("M-10 -2Q-12 -10 -4 -11L0 -15Q6 -17 7 -11L11 -10L6 -8Q6 0 -4 0L-14 2Z",'#a7b0c2',1.4)+dot(3,-13,.9,K)+D_("M-2 0v4M2 0v4",1.2),38,-86)
    w.add(x-6,x+102,y-6,y+66,k_+PQ(w,[(x+20,y+8,30),(x+88,y+8,30),(x+80,y+54,30),(x+10,y+54,30)],SHC,.2)+G(death+lady+pig,a+2,c+6)+G(posy(r,7,.9),*w.p(x+52,y+58,30))+G(cd(0),*w.p(x+86,y+50,30),.8),200,2)
    # Barty tests a bed for the afterlife
    x,y=560,372;S.cbox(x,y,60,118,46);sar=w.box(x-5,y-5,0,70,128,8,'#cfc6bf','#aca19f','#8d8590')+w.box(x,y,8,60,118,38,'#b9b0b8','#a69da3','#8d8590')+w.poly([(x+7,y+7,46),(x+53,y+7,46),(x+53,y+111,46),(x+7,y+111,46)],'#6a5f70')+w.poly([(x+7,y+7,46),(x+7,y+111,46),(x+7,y+111,34),(x+7,y+7,34)],'#8d8590','none',0)
    sar+=w.fa(x,y+118,8,P("M8 -6H52V-32H8Z",'none',K,1.1)+G(mot(4),30,24,.85))+w.fb(x+60,y+118,8,''.join(P(f"M{6+q*37} -5V-28Q{6+q*37+15} -40 {6+q*37+30} -28V-5Z",'none',K,1.1)+G(mot([13,6,1][q]),6+q*37+15,16,.72) for q in range(3)))
    a,c=w.p(x+30,y+34,46);sar+=G(kid('barty',seat=True,arm='up',mood='sleep',mouth='o',tx=-.45,ty=-.5,bt='n',ex=''),a,c+20)
    sar+=w.box(x+6,y+42,40,48,68,9,'#a5707a','#8f5e68','#7c505a')+''.join(L("M%.1f %.1fL%.1f %.1f"%(*w.p(x+6,y+42+q,49),*w.p(x+54,y+42+q,49)),'#efe4d8',2) for q in(10,24,38,52))+G(carrot(0,0,60),*w.p(x+30,y+88,56))
    w.add(x-5,x+65,y-5,y+123,sar,170,2)
    a,c=w.p(x+60,y+60,0);w.add(x+68,x+82,y+10,y+110,w.poly([(x+66,y+14,54),(x+66,y+112,54),(x+90,y+112,0),(x+90,y+14,0)],'#c3bcb8')+w.poly([(x+66,y+112,54),(x+90,y+112,0),(x+97,y+112,0),(x+73,y+112,54)],'#a69da3')+w.poly([(x+72,y+24,41),(x+72,y+102,41),(x+86,y+102,9),(x+86,y+24,9)],'none',K,1.1),70,1);S.cbox(x+66,y+14,24,98,30)
    # Edinburgh: a grave with a cage against thieves
    x,y=62,500 
    x,y=414,716
    S.cbox(x,y,60,34,30);cg=w.box(x,y,0,66,40,10,'#b3a994','#968c7a','#857b6c');ir=''
    for u in range(4,66,10):ir+="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*w.p(x+u,y+2,10),*w.p(x+u,y+2,34),*w.p(x+u,y+38,34),*w.p(x+u,y+38,10))
    for v in(2,14,26,38):ir+="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1f"%(*w.p(x+2,y+v,10),*w.p(x+2,y+v,34),*w.p(x+64,y+v,34),*w.p(x+64,y+v,10))
    cg+=G(posy(r,4,.8),*w.p(x+30,y+22,10))+L(ir,'#55525e',2.2)+G(O("M-5 0h10v9h-10Z",'#c2a262',1.3)+D_("M-3 0v-3q3 -4 6 0v3",1.4),*w.p(x+34,y+38,28));w.add(x,x+66,y,y+40,cg,60,2)
    # the faithful stone dog, nose rubbed shiny, sticks at his feet
    x,y=704,108;S.cbox(x,y,40,34,34);dg='#b5adae';dog=O("M-14 0V-12Q-16 -34 -2 -38L8 -36Q14 -18 14 0Z",dg)+O("M-4 -30Q-8 -44 4 -50L2 -58L12 -52Q22 -50 24 -40L20 -34Q10 -28 -4 -30Z",dg)+dot(24,-41,3.4,'#d9c48e',K,1.3)+dot(13,-44,1.6,K)+O("M2 -52Q-6 -50 -5 -38Q1 -36 4 -46Z",'#a0979c',1.5)+D_("M-8 -26q2 4 -1 8M-2 -22q2 4 -1 8M4 -26q2 4 0 8M8 0v-14M-14 -8Q-22 -8 -22 -18",1.6)+tube("M-14 -4Q-24 -4 -24 -16",dg,7)
    w.add(x,x+40,y,y+34,w.box(x,y,0,40,34,30,'#c3bcb8','#aea4a4','#8d8590')+w.fa(x,y+34,0,G(D_("M-10 -4L8 -9M-8 -10L10 -3",2),20,-10)+heart(20,-20,.45).replace('#111',ik))+tag('dog',G(dog,*w.p(x+20,y+18,30)))+D_("M%.0f %.0fl18 5M%.0f %.0fl16 -4"%(*w.p(x+4,y+44),*w.p(x+16,y+46)),3.4,K)+D_("M%.0f %.0fl18 5M%.0f %.0fl16 -4"%(*w.p(x+4,y+44),*w.p(x+16,y+46)),1.5,'#b08e6f'),110,2)
    # obelisk
    x,y=196,276
    # ================= long table: supper with the ancestors
    TX,TY=96,634
    TX,TY=560,212
    S.table(560,236,[(22,22,G(bread(),0,0,1.05)),(52,40,G(O("M-10 0Q-14 -12 -8 -13H8Q14 -12 10 0Z",ROS,1.6)+dot(0,-13,8.6,'#cf9468',K,1.4,3)+D_("M-3 -19q3 -4 0 -8M3 -18q3 -4 0 -8",1.2,'#c9c3cc'),0,0)),(84,18,cd(10)),(100,42,G(calaca(BLU,ORG),0,0,1.05)),(132,28,G(P("M-16 0L2 -10L18 -3L0 7Z",'#efe4cf',K,1.5)+O("M-8 -1Q-6 -8 0 -5Q6 -9 9 -2Q2 4 -8 -1Z",'#c97f5e',1.3)+leaf(4,-3,40,GRN,.5),0,0))],TW=156,TD=56,H=64,tk=None,cloth=''.join(w.fa(560,292,64,P("M0 0H156"+''.join(f"L{156-q*13-6.5:.1f} 12L{156-q*13-13} 0" for q in range(12))+"Z",'#e6dcea',K,1.2,'data-f="1"')+''.join(dot(q*26+13,17,2,ROS) for q in range(6))) for _ in(1,)))
    S.seat(598,212,4,G(skel('cardigan',('#8fa088','#efe4d8',ROS),crown([ROS,CRE,ORG]),hs='bunhi',hc='#cfcac6',hc2=ROS,seat=True,arm='desk',gx=2.4,gy=1.6,pc='#6f8f94',shut=0),0,-10))
    S.seat(672,212,1,G(kid('puffs',seat=True,arm='desk',mood='joy',mouth='grin',tx=-.7,ty=.2,fx=['petals'],pc=ORG),0,-10))
    # ================= the living, the dead and what they are up to
    MUS=(392,520)
    # band
    S.put(404,392,G(guitarist(sombrero('#b59a6e',ROS),mood='joy',mouth='grin',tx=.35,ty=.1),0,0));s2=skel('waistcoat',('#5f5c69',ROS,CRE),sombrero('#8b7868',ORG),arm='sit',lg='trouser',lc='#5b5965',gx=-2.4,gy=1.4,pc=BLU,laugh=1,bt='n')+acc()
    S.put(462,378,s2);s3=skel('blazer',('#7a6f8c','#5b5965',ORG),tophat(),arm='nose',lg='trouser',lc='#5b5965',gx=-2,gy=-1.6,shut=1,pc=PUR,bt='tall');S.put(502,338,s3+G(trumpet(),2,-30),170,12)
    # dancers
    dn=kid('dance',mood='joy',mouth='grin',arm='none',tx=.9,ty=.05,fx=['petals'],pc=PUR)
    def ar(d,c='#efe8dc',s_='#cfae92'):x_,y_=end(d);return tube(d,c)+dot(x_,y_,4,s_,K,1.8)
    S.put(372,478,ar("M-41 -61Q-56 -62 -60 -80")+G(dn,-31,0)+G(skel2("M-8 -61Q-20 -54 -28 -44","M8 -61Q24 -60 28 -78")+flw(-9,-104,4,ORG),30,0)+ar("M-23 -60Q-12 -52 0 -44")+D_("M-54 6q-8 3 -14 0M52 6q8 3 14 0",1.4),150,26)
    # Pippa lights the candles with one sneeze
    S.put(232,214,kid('pippa',arm='nose',mood='sleep',mouth='o',tx=.8,ty=.2)+''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((34,-78,6),(46,-70,4),(48,-86,4),(60,-78,3),(40,-92,3))) +C(44,-78,26,'url(#glow)','none',0),150,13)
    # Moss plants marigolds, Pebble supervises
    S.put(196,392,kid('moss',arm='low',tx=.35,ty=1,mood='calm',mouth='smile',ex='')+L("M14 -50L22 -4",K,5)+L("M14 -50L22 -4",'#b08e6f',2.4)+O("M16 -6L28 -8L27 8L21 13L16 6Z",'#a9a6ad',1.5),150,15)
    a,c=w.p(150,450,71);w.fg.append(tag('snail',G(snail(0,0,1.05),a+2,c+2)))
    S.put(236,452,O("M-22 4Q-18 -8 0 -9Q18 -8 22 4Q0 11 -22 4Z",'#7d6a5e',1.5)+G(posy(r,7,1.1),0,0),30,9)
    # Juniper sews the next flag
    S.put(496,704,kid('juniper',arm='low',tx=-.3,ty=.9,mood='happy',mouth='smirk')+G(flag(9),0,-40,1.25)+D_("M8 -36Q26 -44 24 -62",1.2,ROS)+L("M22 -66l5 7",'#8b8892',1.8))
    # Gus has a bone. Its owner wants it back
    S.put(300,742,tag('gus','')+kid('gus',arm='up',walk=1,mood='happy',mouth='none',tx=.75,ty=.1,bt='small')+tag('bone',G(bone(),9,-46,1.0,1,0)),130,12)
    S.put(214,752,G(skel2("M-8 -61q-3 0 -5 1","M8 -61Q26 -60 40 -70").replace('#a5606a','#7a88a3'),0,0)+D_("M-26 -30h-16M-28 -18h-22M-25 -6h-14",1.7),140,12)
    # Isolde found her grandmother
    gm=G(stu(dict(of='gown',c=('#cfd6e4','#a7b2cc','#8d9dc0'),hs='bunhi',hc='#eef1f6',hc2='#a7b2cc',hl='#a3afc6',sk='#e9eef4',mood='kiss',mouth='smile',arm='both',ghost=1,nosh=1,lg='plain',lc='#dfe6f0',shoe='#9aa6c0',tx=.8,ty=.2,lash=1)),-26,0)
    S.put(180,640,gm+G(kid('isolde',arm='reachl',tx=-.8,ty=.05,mood='sleep',mouth='smile',ex=''),26,0)+heart(2,-128,1).replace('#111','#b58a9c')+heart(14,-142,.6).replace('#111','#b58a9c'),150,24)
    # Otis takes the family portrait
    OT=(560,560)
    S.put(640,566,kid('otis',arm='cam',tx=-.7,ty=-.2)+G(P("M0 -14L4 -4L14 0L4 4L0 14L-4 4L-14 0L-4 -4Z",'#f6efe2','none',0),-24,-58,.9),150,14)
    fam=G(skel('ruffle',(PUR,'','#c9b48c'),veil()+crown([CRE,'#b98b9c']),arm='down',gx=2.4,gy=.4,pc=PUR,lg='plain'),0,0)
    S.put(500,540,fam,150,11);S.put(524,500,skel('blazer',('#6f8f94','#5b5965','#c2a262'),tophat('#6f5a72','#c2a262'),arm='hip',gx=2.2,gy=1,pc='#6f8f94',lg='trouser',lc='#5b5965',bt='n'),170,11) ;S.put(546,560,skel('pinafore',(ORG,'',ROS),G(bow3(ROS),14,-108),arm='wave',gx=2.4,gy=-1,pc=ORG,laugh=1,bt='small'),110,9)
    # Theo keeps somebody company, Poe takes care of the bread
    a,c=w.p(692,640,0)
    S.put(712,612,kid('theo',arm='chin',tx=.6,ty=.6,mood='calm',mouth='flat',ex=''),150,12)
    S.put(694,664,tag('poe',G(raven(0,-4,1.15),0,0)+G(bread(),21,-9,.62)),40,8)
    # Ines paints faces
    S.put(430,628,kid('ines',arm='none',tx=.85,ty=0,mood='sly',mouth='tongue')+tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -60 30 -74",'#e6dcc8')+L("M27 -72L40 -84",K,4)+L("M27 -72L40 -84",'#c9a86f',1.8)+L("M40 -84l3 -3",PUR,4)+dot(30,-74,4.1,'#cfa184',K,1.8))
    S.put(470,612,kid('bob',arm='down',tx=-.6,ty=0,mood='sleep',mouth='smile',fx=['petals'],pc=PUR))
    # the rest of the class
    S.put(262,148,kid('locs',view='b',tx=.7,arm='wave'));S.put(462,96,kid('hood',view='b',tx=-.7,arm='down'))
    None
    S.put(206,312,kid('yawn',arm='read',bookc='#a5606a',mood='sleep',mouth='o',tx=.3,ty=.3))
    S.put(104,470,kid('spike',arm='present',walk=1,mood='shock',mouth='wobble',tx=-.75,ty=.1)+G(calaca(ORG,PUR),30,-52,1.05))
    S.put(58,486,G(ghost_(1),0,0,.95)+D_('M-30 -40h-13M-28 -28h-18M-30 -16h-11',1.6),110,10)
    None
    # two of them against one lantern hook
    a_=w.p(640,160);S.put(584,140,kid('snow',arm='rail',tx=.3,ty=-.8,mood='bored',mouth='wobble')+G(kid('cloud',arm='reach',tx=.5,ty=-.8,mouth='o',mood='happy',nosh=1)+G(lantern(0,0),39,-68),0,-104),250,13)
    S.put(752,470,kid('bun',arm='read',bookc='#6f8f94',mouth='o',mood='calm',tx=-.3,ty=.8))
    None
    S.put(714,734,kid('bowl',arm='present',tx=.6,ty=.7,mood='calm',mouth='smile')+G(cd(8),32,-34,.9),110,10)
    S.put(40,706,kid('pony',arm='reach',tx=.7,ty=-.7,mood='happy',mouth='o')+G(flw(0,0,6,ORG),40,-92))
    a,c=w.p(44,452,34);cl=G(kid('climb',view='b',tx=.4,arm='up',nosh=1),a,c,1,1,5);w.add(39,50,440,462,sh_path(translate(sil(cl),-7,9),.24)+cl,200,0)
    # the hole is deeper than it looks
    hx,hy=620,700;USED.append('legs');S.FS.append(Polygon([w.p(hx-34,hy+26),w.p(hx+34,hy+26),w.p(hx+34,hy-26),w.p(hx-34,hy-26)]).buffer(6))
    w.bg_hole=w.poly([(hx-32,hy-24,0),(hx+32,hy-24,0),(hx+32,hy+24,0),(hx-32,hy+24,0)],'#5f5049')+w.poly([(hx-32,hy-24,0),(hx+32,hy-24,0),(hx+32,hy-24,-20),(hx-14,hy-24,-20)],'#7d6a5e','none',0)
    a,c=w.p(hx,hy);w.add(hx-34,hx+34,hy-26,hy+26,w.bg_hole+G(tag('legs',TIGHTS()),a,c+4,1.05),60,1)
    S.put(566,730,O("M-30 4Q-26 -20 0 -24Q26 -20 32 4Q0 14 -30 4Z",'#8d7a6e')+''.join(dot(x_,y_,2.2,'#a5968a',K,.8) for x_,y_ in((-12,-8),(6,-14),(14,-3)))+L("M-4 -20L-14 -66",K,5)+L("M-4 -20L-14 -66",'#b08e6f',2.4)+O("M-22 -66L-6 -70",'none',1)+L("M-21 -65L-7 -69",K,5)+L("M-21 -65L-7 -69",'#b08e6f',2.2),80,14)
    # Willow, behind a stone where everybody walks past
    WX,WY=52,700
    WX,WY=350,128
    None
    wx,wy=470,196
    grave(wx+8,wy+26,'shoulder',8,2,extra=fl(wx-8,wy+52,6)+G(cd(7),*w.p(wx+30,wy+50),.8))
    a,c=w.p(wx,wy);w.add(wx-12,wx+12,wy-12,wy+12,tag('willow',G(WIL('walk'),a-3,c,.88)),140,2);S.cast(WIL('walk'),a,c)
    # teacher with flowers in her hat
    None
    t=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='present',fx=['cateye'],tx=.6,ty=.5,lash=1,lg='stripe',lc='#efe6d8',lc2='#7a6f8c',shoe='#5b5560',ex=witchhat('#7a6f8c','#e8dfb9')+flw(-12,-110,6,ORG)+flw(-2,-107,6,ROS)+flw(9,-109,6,CRE)))
    S.put(356,636,t+G(O("M-14 -2H14L12 5H-12Z",'#b08e6f',1.5)+G(calaca(PUR,ORG),-6,-1,.8)+G(calaca(ROS,CRE),7,-1,.8),36,-60),180,14,1.18)
    # ================= small life
    for x_,y_,g in((248,330,cat_loaf('#66636f','#55515f')),(420,300,G(mon(2),0,0)),(664,408,G(fr(0),0,0)),(330,560,G(pk(2),0,0)),(700,330,G(mon(4),0,0)),(214,250,1),(440,452,G(bits(7),0,0)),(590,640,G(mon(1),0,0)),(700,520,1),(540,414,1),(170,700,cat_walk()),(410,560,G(bits(4),0,0)),(620,560,G(V(cat_curl(),0,-.12),0,-3)),(752,612,G(tint(frog(1),None,'#aebf9f')+flw(16,-4,5,ROS),0,0)),(80,740,G(mon(3),0,-3)),(40,560,G(bits(13),0,0)),(560,664,cd(6)),(350,390,1),(30,590,G(mon(0),0,0)),(660,540,G(bk(5),0,-14,.85)),(300,460,G(fr(3),0,0,.9)),(240,520,G(posy(r,5),0,0)),(752,748,1),(690,232,1),(620,60,G(bits(0),0,0)),(752,150,G(cd(5),0,0)),(560,60,G(posy(r,6),0,0)),(440,470,G(bits(6),0,0)),(330,680,G(cd(3),0,0)),(500,640,1),(590,470,1),(436,250,G(cd(0),0,0)),(700,700,G(V(cd(9),120),0,0))):
        if g==1:continue
        if w.free(x_,y_,5):S.put(x_,y_,tag('bandaid','')*0+g,60,6)
        else:print('no room',x_,y_)
    # ================= strings of paper flags and air
    def pole(x_,y_,h_):S.w.add(x_-3,x_+3,y_-3,y_+3,L("M%.0f %.0fV%.0f"%(*w.p(x_,y_),w.p(x_,y_)[1]-h_),K,6)+L("M%.0f %.0fV%.0f"%(*w.p(x_,y_),w.p(x_,y_)[1]-h_),'#b08e6f',3)+dot(w.p(x_,y_)[0],w.p(x_,y_)[1]-h_-4,5,ORG,K,1.4),h_+10,0);return w.p(x_,y_,h_-4)
    q1=pole(24,560,178)
    f=bunting(w.p(24,500,160),q1,2,0,4)+bunting(q1,w.p(13,757,108),7,3,12)+bunting(w.p(479,13,122),w.p(553,13,136),3,12,5)+bunting(w.p(105,159,186),w.p(302,66,150),6,24,14)
    f+=''.join(G(fl_cd(k_) if k_<1 else V(fl_cd(k_),[0,120,60,-100,40][k_]),x_,y_,.95) for k_,(x_,y_) in enumerate(((560,470),(860,330),(1010,540),(440,600),(980,700))) if 0)
    f+=G(cloud('#8c8ba1'),130,1190,.9)+G(cloud2('#7b7a92',1),1270,1230,1.1)+G(cloud2('#7b7a92',2),320,1310,.9)+G(cloud2('#74748c',0),110,300,.9)+G(cloud2('#74748c',1),1300,230,1)+G(tint(bat2(),'#484659'),400,150)+G(tint(bat(1.1),'#484659'),960,70)+G(tint(bat(.8),'#5a5870'),1110,180,1,1,14)
    # a family of ghosts drifting home
    for i,(x_,y_,q_) in enumerate(((190,520,1),(130,560,.8),(88,610,.62))):f+=G(G(ghost_(i),0,0,q_),x_,y_).join(['<g opacity=".8">','</g>'])
    w.fg.append(f);crew();return S.finish('cemetery')
