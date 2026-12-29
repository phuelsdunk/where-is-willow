from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,107);w,r=S.w,S.r;KK=S.K;WS=['#b49c85','#9c8570','#86705e']
    X0,X1,Y0,Y1=-40,800,150,610;YM=(Y0+Y1)/2
    deck=[(X0,Y0),(600,Y0),(712,Y0+62),(790,Y0+150),(836,YM),(790,Y1-150),(712,Y1-62),(600,Y1),(X0,Y1)]
    b=S.sky(n=300)+C(1180,150,200,'url(#glow)','none',0).replace('/>',' opacity=".6"/>')+dot(1180,150,60,'#efe3c4',K,1.8)+dot(1160,134,10,'#e2d3ae')+dot(1198,172,13,'#e2d3ae')+dot(1206,128,6,'#e2d3ae')
    cl=lambda n,y0,y1,c,q0,q1:P(geo(unary_union([Point(r.uniform(-60,1460),r.uniform(y0,y1)).buffer(1) for _ in range(1)]+[translate(affine_transform(Point(0,0).buffer(1,10),[q,0,0,q*.42,0,0]),x_,y_) for x_,y_,q in[(-80+i*1560/n,r.uniform(y0,y1),r.uniform(q0,q1)) for i in range(n+1)]]).buffer(4).buffer(-4)),c,K,1.8,'data-f="1"')
    b+=cl(12,740,800,'#74738e',110,170)
    # kraken arms rise behind the ship
    def arm(d,wd,c='#7a6f8c'):return L(d,K,wd+4.4)+L(d,c,wd)+L(d,shade_(c,.16),wd*.42,'transform="translate(3 -3)"')
    back=arm("M210 900Q120 760 190 640Q250 540 170 470Q110 430 100 490Q104 520 132 508",30)+arm("M1300 960Q1370 820 1290 700Q1230 610 1300 540Q1352 500 1364 556Q1358 584 1332 570",30)+''.join(dot(x,y,5,'#c9b3c4',K,1.1) for x,y in((158,700),(172,656),(206,606),(214,562),(200,514),(1338,790),(1318,740),(1284,690),(1262,640),(1274,590)))
    b+=back+cl(14,870,930,'#807f98',120,170)
    # ----- hull
    H1=104;vis=[deck[i] for i in(8,7,6,5,4)];bot=[(X0+10,Y1-34),(590,Y1-40),(690,Y1-92),(752,Y1-164),(784,YM)]
    fc=['#8d7466','#7f685c','#745f54','#695649']
    for i in range(4):b+=w.poly([(*vis[i],0),(*vis[i+1],0),(*bot[i+1],-H1),(*bot[i],-H1)],fc[i])
    b+=w.poly([(X0,Y1,0),(X0,Y1,0),(X0+10,Y1-34,-H1),(X0+10,Y1-34,-H1)],fc[0])
    lp=lambda a,b_,t:(a[0]+(b_[0]-a[0])*t,a[1]+(b_[1]-a[1])*t)
    for t in(.16,.36,.56,.76):
        pts=[w.p(*lp(vis[i],bot[i],t),-H1*t) for i in range(5)];d_="M"+"L".join("%.1f %.1f"%q for q in pts);b+=(L(d_,K,7)+L(d_,'#c2a262',4) if t==.16 else D_(d_,1.3))
    for i in range(7):
        x=60+i*82;t=.45;X,Y=w.p(x,Y1-34*t,-H1*t-14)
        if i!=4:b+=P(f"M{X-15} {Y-22}L{X+13} {Y-7}V{Y+17}L{X-15} {Y+2}Z",'#4a434f',K,2,'data-f="1"')+P(f"M{X-15} {Y-22}L{X+13} {Y-7}L{X+22} {Y-17}L{X-6} {Y-32}Z",'#8a4f5c',K,1.7,'data-f="1"')+[dot(X-1,Y-2,8,'#5b5965',K,2)+dot(X-3,Y-1,4.4,'#3f3a48',K,1),G(''.join(dot(q,0,3.4,'#f0dfa6',K,1)+dot(q+.7,0,1.4,K) for q in(-5,4)),X-1,Y-3),dot(X-1,Y-2,8,'#5b5965',K,2)+G(duck('#d9bf6a',.62),X-5,Y+6)][0 if i not in(2,5) else 1]
        else:b+=tag('duck',P(f"M{X-15} {Y-22}L{X+13} {Y-7}V{Y+17}L{X-15} {Y+2}Z",'#4a434f',K,2,'data-f="1"')+P(f"M{X-15} {Y-22}L{X+13} {Y-7}L{X+22} {Y-17}L{X-6} {Y-32}Z",'#8a4f5c',K,1.7,'data-f="1"')+dot(X-2,Y-1,10,'#5b5965',K,2)+dot(X-5,Y,7,'#3f3a48',K,1.2)+G(duck('#d9bf6a',.72),X-7,Y+7,1,-1))
    X,Y=w.p(300,Y1-16,-52);b+=G(D_("M-40 -8l16 8l-6 10M20 8l12 14",1.6)+P("M-20 4L16 22L12 36L-22 18Z",'#a08672',K,1.6)+dot(-15,12,1.6,K)+dot(9,25,1.6,K),X-120,Y-44)
    an=w.p(560,Y1,-10);b+=D_("M%.0f %.0fv40"%an,4)+D_("M%.0f %.0fv40"%an,1.6,'#b9bcc4')+G(O("M-3 0V46H3V0Z",'#8f94a5',1.7)+C(0,-5,6,'none',K,4.6)+C(0,-5,6,'none','#8f94a5',2)+O("M-26 26Q-24 52 0 54Q24 52 26 26L18 32Q14 44 0 46Q-14 44 -18 32Z",'#8f94a5',1.7)+L("M-13 10H13",K,6)+L("M-13 10H13",'#8f94a5',3),an[0],an[1]+46)
    # name board and figurehead
    b+=w.fa(60,Y1-2,-6,'')
    bx,by=w.p(836,YM,-20);fg_=mermaid()
    front_fig=tag('figure',G(fg_,bx-6,by+6))
    # ----- deck
    dk=Polygon(deck);dp=S.proj(dk);b+=P(geo(dp.buffer(7)),WS[1],K,2.2,'data-f="1"')+P(geo(dp),'#c3ab91',K,1.8,'data-f="1"');ln=mo=''
    for i in range(1,24):
        y=Y0+i*20;g=LineString([(X0-20,y),(900,y)]).intersection(dk)
        if not g.is_empty:(x0,_),(x1,_)=g.coords[0],g.coords[-1];ln+="M%.1f %.1fL%.1f %.1f"%(*w.p(x0,y),*w.p(x1,y))
        u=X0+r.uniform(30,160)
        while u<830:
            v=u+r.uniform(90,220);q=Polygon([(u,y-20),(v,y-20),(v,y),(u,y)]).intersection(dk)
            if not q.is_empty and q.geom_type=='Polygon':
                ln+="M%.1f %.1fL%.1f %.1f"%(*w.p(u,y-20),*w.p(u,y))
                if r.random()<.4:mo+=geo(S.proj(q))
            u=v
    b+=P(mo,'#a98f78','none',0,'data-f="1" opacity=".5"')+D_(ln,1.1)
    # hatch
    b+=w.poly([(196,330,0),(276,330,0),(276,420,0),(196,420,0)],WS[1])+w.poly([(204,338,0),(268,338,0),(268,412,0),(204,412,0)],'#5a4c4d')+''.join(w.poly([(204,338+i*15,0),(268,338+i*15,0),(268,343+i*15,0),(204,343+i*15,0)],W1,K,1.2) for i in range(5))+''.join(dot(x_,y_,3.6,'#f0dfa6',K,1)+dot(x_+.7,y_,1.4,K) for x_,y_ in(w.p(230,376),w.p(240,366)))
    w.bg.append(b);S.water=Polygon()
    # ----- railings
    def rail(p,q,z=30,n=None):
        L_=math.dist(p,q);n=n or max(2,int(L_/34));g='';lo=min(p[0],q[0]),max(p[0],q[0]),min(p[1],q[1]),max(p[1],q[1])
        for i in range(n+1):x,y=lp(p,q,i/n);a,c=w.p(x,y);g+=L(f"M{a:.1f} {c:.1f}v-{z}",K,7)+L(f"M{a:.1f} {c:.1f}v-{z}",WS[0],3.6)
        a,c=w.p(*p,z),w.p(*q,z);d_="M%.1f %.1fL%.1f %.1f"%(*a,*c);g+=L(d_,K,10)+L(d_,'#c2a98c',6);return g,lo
    for i,(p,q) in enumerate(zip(deck,deck[1:]+deck[:1])):
        if i==8:continue
        g,lo=rail(p,q)
        if i<4:w.bg.append(g)
        elif i==7:pass
        else:w.add(lo[0]-2,lo[1]+2,lo[2]-2,lo[3]+2,g,40,0)
    for a_,b_ in((180,400),(470,600)):
        g,lo=rail((a_,Y1),(b_,Y1));w.add(a_,b_,Y1-3,Y1+3,g,40,0)
    # ----- captain's cabin with the wheel on top
    cx0,cx1,HZ=X0,120,96;S.cbox(cx0,Y0,cx1-cx0,Y1-Y0,HZ)
    ca=w.box(cx0,Y0,0,cx1-cx0,Y1-Y0,HZ,'#bda58b','#8d7466','#a38a76')
    frn=''.join(D_(f"M0 -{q*16}H{Y1-Y0}",1) for q in range(1,6))
    A_="M0 0V-58Q22 -84 44 -58V0Z"
    frn+=G(recess(A_,'#7f685c',P("M-20 20V-100H80V20Z",'#5b4a52','none',0,'data-f="1"')+G(ghost_(0),24,8,.7),8),206,0)
    for u in(30,110,300,380):frn+=G(P("M-5 5V-42H49V5Z",'#c2a262',K,1.7,'data-f="1"')+P("M0 0V-37H44V0Z",'#f0dfae',K,1.5,'data-f="1"')+D_("M22 0V-37M0 -18H44",1.7)+[P("M8 0Q8 -22 18 -24Q30 -22 30 0Z",'#a99c8a','none',0),'',G(cat_loaf('#7f7b88'),22,0,.6),G(bt3(3),26,0)][[30,110,300,380].index(u)],u,-24)
    ca+=w.fm(cx1,Y0,0,frn)+w.box(cx0,Y0,HZ,cx1-cx0+8,Y1-Y0,6,'#cbb397',WS[0],WS[1])
    zt=HZ+6;top=''
    for i in range(1,8):top+="M%.1f %.1fL%.1f %.1f"%(*w.p(cx0+i*20,Y0,zt),*w.p(cx0+i*20,Y1,zt))
    ca+=D_(top,1)
    def rz(p,q):
        n=max(2,int(math.dist(p,q)/30));g=''
        for i in range(n+1):x,y=lp(p,q,i/n);a,c=w.p(x,y,zt);g+=L(f"M{a:.1f} {c:.1f}v-28",K,6.6)+L(f"M{a:.1f} {c:.1f}v-28",WS[0],3.2)
        a,c=w.p(*p,zt+28),w.p(*q,zt+28);d_="M%.1f %.1fL%.1f %.1f"%(*a,*c);return g+L(d_,K,9.6)+L(d_,'#c2a98c',5.6)
    tp=rz((cx0+4,Y0+4),(cx1,Y0+4))
    wh=L("M0 0V-40",K,13)+L("M0 0V-40",WS[1],8.4)+G(''.join(L(f"M0 0L{34*math.cos(q*math.pi/4):.1f} {34*math.sin(q*math.pi/4):.1f}",K,6)+L(f"M0 0L{34*math.cos(q*math.pi/4):.1f} {34*math.sin(q*math.pi/4):.1f}",'#a5707a',3) for q in range(8))+C(0,0,23,'none',K,8.4)+C(0,0,23,'none','#c2a262',4.6)+dot(0,0,6.4,'#c2a262',K,1.8),0,-52)
    CAP=stu(dict(of='gown',c=('#6f8f94','#8fa8a8','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smirk',arm='up',tx=.7,ty=.1,lash=1,patch=0,ex=O("M-34 -98Q-30 -124 0 -118Q30 -124 34 -98Q18 -108 0 -104Q-18 -108 -34 -98Z",'#5b5965',2)+D_("M-31 -101Q-16 -110 0 -107Q16 -110 31 -101",1.8,'#c2a262')+G(skull3(),0,-108,.42)))
    st=[(60,236,G(kid('nova',arm='show',mouth='o',tx=.5,ty=-.8,mood='happy',nosh=1),0,0)),(78,392,CAP),(108,392,wh),(66,330,G(kid('gus',arm='wave',mood='joy',mouth='o',tx=-.4,ty=-.9,nosh=1),0,0)),(70,500,G(kid('barty',arm='hip',mood='sad',mouth='wobble',tx=.4,ty=.6,nosh=1,ex=''),0,0)+D_("M24 -104q6 -6 2 -12",1.6,'#9fb08d')),(76,566,G(kid('locs',view='b',tx=-.4,arm='wave',nosh=1),0,0)),(10,600,G(lantern(0,0),0,-40,1.5)+L("M0 0V-40",K,5)+C(0,-36,50,'url(#glow)','none',0)),(20,180,G(kid('theo',seat=True,arm='chin',ex='',tx=.4,ty=.6,nosh=1),0,-4)+tube("M-8 -20L-12 -8",'#7c8b99',11)+tube("M8 -20L14 -8",'#7c8b99',11))]
    for u,v,g in sorted(st,key=lambda t:t[0]+t[1]):a,c=w.p(u,v,zt);tp+=PQ(w,[(u-20,v-8,zt),(u+10,v-8,zt),(u+10,v+10,zt),(u-20,v+10,zt)],SHC,.16)+G(g,a,c)
    tp+=rz((cx1+4,Y0+4),(cx1+4,Y0+130))+rz((cx1+4,Y0+200),(cx1+4,Y1-6))+rz((cx0+4,Y1-4),(cx1+4,Y1-4))
    # stairs
    ss=''
    for i in range(5):ss+=w.box(cx1+8+(0),Y0+140,0,(5-i)*17,56,(i+1)*19-1,'#cbb397',WS[0],WS[1])
    w.add(cx0,cx1+6,Y0,Y1,ca+tp,300,1);w.add(cx1+8,cx1+93,Y0+140,Y0+196,ss,110,1);S.cbox(cx1+8,Y0+140,60,56,50)
    # ----- masts and ragged sails
    def mast(x,y,h,z0,z1,wd,c,nest=0,holes=()):
        a,c_=w.p(x,y);m=O(f"M{a-9} {c_+3}L{a-6} {c_-h}H{a+6}L{a+9} {c_+3}Q{a} {c_+9} {a-9} {c_+3}Z",WS[0],2.1)+D_(f"M{a-7} {c_-60}q7 5 15 0M{a-7} {c_-66}q7 5 15 0M{a-7} {c_-72}q7 5 15 0",1.6)
        A,B_=w.p(x+6,y-wd/2,z1),w.p(x+6,y+wd/2,z1);E,F_=w.p(x+34,y-wd/2-8,z0),w.p(x+34,y+wd/2+8,z0)
        n=7;ed="".join("L%.1f %.1f"%(E[0]+(F_[0]-E[0])*i/n+(4 if i%2 else -3),E[1]+(F_[1]-E[1])*i/n+(20 if i%2 else -8)) for i in range(n+1))
        sl=P(f"M{A[0]:.1f} {A[1]:.1f}Q{A[0]+22:.1f} {(A[1]+E[1])/2:.1f} {E[0]:.1f} {E[1]:.1f}"+ed+f"Q{F_[0]+20:.1f} {(B_[1]+F_[1])/2:.1f} {B_[0]:.1f} {B_[1]:.1f}Z",c,K,2.2)
        for t in(.25,.5,.75):sl+=D_("M%.1f %.1fQ%.1f %.1f %.1f %.1f"%(A[0]+(B_[0]-A[0])*t,A[1]+(B_[1]-A[1])*t,(A[0]+(B_[0]-A[0])*t+E[0]+(F_[0]-E[0])*t)/2+16,(A[1]+(B_[1]-A[1])*t+E[1]+(F_[1]-E[1])*t)/2,E[0]+(F_[0]-E[0])*t,E[1]+(F_[1]-E[1])*t),1.1,'#a59c94')
        mx,my=(A[0]+F_[0])/2+8,(A[1]+F_[1])/2
        for dx,dy,k in holes:sl+=(O(f"M{mx+dx-12} {my+dy}q4 -12 14 -8q12 4 6 14q-8 10 -16 4Z",'#6f6d88',1.6) if k==0 else G(P("M-12 -12H12V12H-12Z",k,K,1.5)+D_("M-15 -8h6M-15 4h6M9 -8h6M9 4h6M-6 -15v6M6 9v6",1.4),mx+dx,my+dy,1,1,12))
        yd="M%.1f %.1fL%.1f %.1f"%(*w.p(x+4,y-wd/2-16,z1+3),*w.p(x+4,y+wd/2+16,z1+3));yd2=L(yd,K,11)+L(yd,WS[0],6.6)
        g=m+sl+yd2
        if nest:
            nx,ny=a,c_-h+66;g+=O(f"M{nx-30} {ny-34}L{nx-24} {ny}Q{nx} {ny+10} {nx+24} {ny}L{nx+30} {ny-34}Q{nx} {ny-22} {nx-30} {ny-34}Z",WS[1],2.1)+D_(f"M{nx-27} {ny-18}Q{nx} {ny-6} {nx+27} {ny-18}",1.6)
        S.FS.append(LineString([S.pt(x,y,0),S.pt(x,y,h*.8)]).buffer(8));return g,a,c_
    g,a,c=mast(400,YM,466,296,430,250,'#d9d1c4',0,((-50,10,0),(46,-26,'#a5707a')));kd=G(kid('climb',view='b',arm='up',tx=.3,nosh=1),a-2,c-158)
    ne=G(kid('otis',arm='cam',tx=.6,ty=.7,nosh=1),a,c-468)+O(f"M{a-34} {c-504}L{a-27} {c-460}Q{a} {c-448} {a+27} {c-460}L{a+34} {c-504}Q{a} {c-488} {a-34} {c-504}Z",WS[1],2.1)+D_(f"M{a-31} {c-484}Q{a} {c-470} {a+31} {c-484}",1.6)
    w.add(390,410,YM-10,YM+10,g+kd+ne,460,2)
    g,a2,c2=mast(610,YM,372,264,352,200,'#cfc6bd',0,((30,14,0),(-34,-10,'#7a88a3')));fl_=D_(f"M{a2} {c2-372}v-26",3)+O(f"M{a2} {c2-396}Q{a2+18} {c2-408} {a2+34} {c2-396}T{a2+66} {c2-398}V{c2-364}Q{a2+50} {c2-360} {a2+34} {c2-366}T{a2} {c2-364}Z",'#5b5965',1.9)+G(skull3(),a2+32,c2-370,.72)
    w.add(600,620,YM-10,YM+10,g+fl_,380,2)
    # ropes and lanterns
    f=''.join(D_("M%.1f %.1fL%.1f %.1f"%(*p,*q),1.5) for p,q in(((a,c-436),(a2,c2-362)),((a,c-436),w.p(60,YM,zt+90)),((a2,c2-362),w.p(832,YM,44))))
    # ----- the crew
    KK('hood',300,238,arm='carry',tx=.4,ty=.2,mood='happy',mouth='grin',add=G(C(0,-9,9,'#5b5965',K,1.8)+dot(-3,-12,2,'#8b8998'),0,-112))
    KK('spike',172,392,arm='up',mood='shock',mouth='wobble',tx=-.6,ty=-.2)
    x,y=360,176;cn=lambda ex='':L("M-24 -4H20",K,12)+L("M-24 -4H20",WS[1],7.6)+dot(-14,2,7,WS[0],K,1.8)+dot(12,2,7,WS[0],K,1.8)+O("M-32 -26Q-36 -14 -28 -8L34 -14L36 -34L-26 -30Z",'#6a6876',2)+dot(36,-24,10,'#6a6876',K,1.9)+dot(37,-24,6,'#4a434f',K,1.2)+D_("M-20 -29L-18 -10M10 -32L12 -12",2)+dot(-34,-18,4,'#6a6876',K,1.5)+ex
    S.put(420,200,cn(),50,24);S.put(560,196,G(cn(),0,0),50,24);S.bits_([(478,206,dot(-8,-6,7,'#6a6876',K,1.6)+dot(7,-6,7,'#5b5965',K,1.6)+dot(0,-15,7,'#6a6876',K,1.6))])
    KK('dance',282,318,arm='cheer',walk=1,mood='joy',mouth='grin',tx=.5,ty=0);KK('puffs',378,268,arm='up',mood='joy',mouth='grin',tx=-.4,ty=.1)
    S.solid(300,400,34,34,28,W1,W2,W3,[(18,18,guitarist(tx=.3,ty=.1,nosh=1))],hh=140)
    KK('bob',560,260,view='b',tx=.5,arm='down')
    KK('pippa',690,300,arm='nose',mood='sleep',mouth='o',tx=.7,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((32,-78,6),(44,-70,4),(46,-86,4))))
    KK('isolde',770,YM-30,arm='up',mood='joy',mouth='smile',tx=.7,ty=-.2,ex='')
    # swab the deck, sew the sail, sleep in a hammock
    KK('snow',250,480,arm='none',mood='bored',mouth='flat',tx=.4,ty=.7,add=L("M30 0L16 -100",K,5)+L("M30 0L16 -100",W1,2.5)+O("M18 -4Q26 -14 34 -12Q46 -8 48 4Q32 12 14 6Z",'#d9d3c8',1.7)+D_("M22 2l4 -10M32 6v-14M42 2l-4 -10",1.1)+tube("M-11 -62Q2 -50 18 -60",'#7f9079')+tube("M11 -62Q26 -66 20 -80",'#7f9079')+dot(20,-60,4,'#efe0d0',K,1.8)+dot(19,-82,4,'#efe0d0',K,1.8))
    S.bits_([(300,494,P("M-26 0Q-14 -9 2 -7Q24 -8 28 0Q14 9 -4 7Q-22 9 -26 0Z",'#a9c0c9',K,1.4,'opacity=".8"')),(330,520,O("M-10 0L-13 -18H13L10 0Q0 5 -10 0Z",'#8f94a5',1.7)+dot(0,-18,13,'#cfe0ea',K,1.5,4.6)+D_("M-13 -18Q0 -36 13 -18",1.4))])
    S.put(462,440,G(kid('juniper',seat=True,arm='present',tx=.4,ty=.8,mood='happy',mouth='smirk'),0,18)+tube("M-8 -6Q-20 2 4 4",'#efe6d8',9.4)+tube("M8 -6Q22 2 -2 6",'#efe6d8',9.4)+O("M20 -40Q50 -44 62 -20Q74 0 54 6L20 8Q6 -10 20 -40Z",'#cfc6bd',1.8)+D_("M28 -34q10 14 4 38M44 -32q10 14 6 34",1.1,'#a59c94')+D_("M30 -44l12 10",1.8)+D_("M42 -34q10 6 4 14",1,'#a5606a'),120,14)
    p,q=w.p(400,YM,58),w.p(610,YM,58);hm=D_("M%.0f %.0fL%.0f %.0fM%.0f %.0fL%.0f %.0f"%(p[0]+6,p[1],p[0]+44,p[1]+36,q[0]-6,q[1],q[0]-40,q[1]-4),2.4)
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2;hk=G(kid('yawn',mood='sleep',mouth='o',arm='sit',nosh=1),mx+44,my+38,.94,1,-62)+O(f"M{p[0]+44:.0f} {p[1]+36:.0f}Q{mx-20:.0f} {my+66:.0f} {q[0]-40:.0f} {q[1]-4:.0f}Q{q[0]-60:.0f} {q[1]+36:.0f} {mx+6:.0f} {my+64:.0f}Q{p[0]+50:.0f} {p[1]+68:.0f} {p[0]+44:.0f} {p[1]+36:.0f}Z",'#a9b08c',2)+zzz(mx-54,my-46)
    w.add(420,590,YM-8,YM+16,hm+hk,130,3)
    # treasure
    x,y=640,470;S.cbox(x,y,60,44,34);co=''.join(dot(x_,y_,4.4,'#d9b85c',K,1,3) for x_,y_ in[(*w.p(x+r.uniform(8,52),y+r.uniform(8,36),30+r.uniform(0,9)),) for _ in range(26)])
    ch=w.poly([(x,y,28),(x+60,y,28),(x+60,y-10,64),(x,y-10,64)],'#8a5f48')+w.poly([(x+6,y,30),(x+54,y,30),(x+54,y-8,58),(x+6,y-8,58)],'#6a4a3c')+G(''.join(dot(d,-10,6,W,K,1.4)+dot(d+1.5,-9,2.6,K) for d in(-11,11)),*w.p(x+30,y-6,40))+w.box(x,y,0,60,44,28,'#5b4038','#a5735a','#8a5f48')+co+w.fa(x,y+44,0,D_("M10 0V-28M50 0V-28",4)+D_("M10 0V-28M50 0V-28",1.8,'#c2a262')+O("M24 -22h12v12h-12Z",'#c2a262',1.4))
    te=''.join(P("M%.1f %.1fl4 -9l5 11Z"%w.p(x+4+i*9.5,y+44,28),'#fbf6ea',K,1.2) for i in range(6))+''.join(P("M%.1f %.1fl4 11l5 -8Z"%w.p(x+4+i*9.5,y-10,64),'#fbf6ea',K,1.1) for i in range(6))
    tg=P("M%.0f %.0fq10 6 6 18q-4 8 -12 2q-6 -8 -8 -14Z"%w.p(x+36,y+44,27),'#c97f86',K,1.6)
    w.add(x,x+60,y-10,y+44,tag('chest',ch+te+tg),80,2)
    KK('bowl',186,470,arm='reach',walk=1,mood='happy',mouth='o',tx=.6,ty=.1);KK('ines',352,484,arm='none',tx=-.5,ty=.6,mood='sly',mouth='tongue',add=G(pap(9),0,-44,1.4)+tube("M-11 -62Q-22 -52 -14 -44",'#e6dcc8')+tube("M11 -62Q24 -52 16 -46",'#e6dcc8')+dot(-15,-43,4,'#cfa184',K,1.8)+dot(17,-45,4,'#cfa184',K,1.8))
    # parrot and its new friend
    pr=parrot()
    KK('moss',462,556,arm='wave',mood='happy',mouth='smile',tx=.5,ty=-.4,ex='',add=tag('parrot',G(pr,31,-92,1.05)))
    KK('bun',360,560,arm='read',bookc='#7a88a3',tx=.3,ty=.8,mood='calm',mouth='o');KK('pony',700,390,arm='hip',tx=.6,ty=-.4,mood='bored',mouth='flat',add=O("M-10 -89h9l-1 7q-4 3 -8 -1Z",'#4a4753',1.2)*0)
    KK('cloud',736,476,arm='up',mood='shock',mouth='o',tx=-.6,ty=.2)
    # baby kraken in a bucket
    kr=baby_kraken()
    S.put(524,556,tag('kraken',kr),60,14)
    # wooden leg takes a walk; the rat has found a map
    S.put(262,570,tag('leg',G(O("M-9 -40Q0 -46 9 -40L7 -22L4 -20L3 0H-3L-4 -20L-7 -22Z",'#b08e6f',1.8)+D_("M-8 -34Q0 -30 8 -34M-7 -26Q0 -22 7 -26",1.5)+D_("M-9 -40Q0 -34 9 -40",1.4)+dot(0,-1,3,'#8b6f5e',K,1.2),0,0,1.05,1,12)+D_("M-18 -24l-8 -3M-18 -14l-10 1",1.5)),50,8)
    S.put(552,508,tag('rat',G(bits(2),0,0,1.25)+G(O("M-9 0Q0 -8 9 0L6 -8Q0 -13 -6 -8Z",'#5b5965',1.4)+G(skull3(),0,-3,.2),4,-13)+L("M20 -2V-32",K,3)+L("M20 -2V-32",W1,1.3)+O("M20 -32L38 -26L20 -19Z",'#a5606a',1.4)+dot(26,-26,2.2,'#efe8dc')),44,12)
    # barrels, one of them inhabited
    wi='<clipPath id="barr1"><path d="M-60 -220H60V-54Q0 -40 -60 -54Z"/></clipPath><g clip-path="url(#barr1)">'+tag('willow',G(WIL('walk'),0,61))+'</g>'
    S.put(660,556,barrel('#a98a6e',1,wi),170,18);S.put(612,590,barrel('#9c8570'),90,18);S.put(706,534,barrel('#b59a7c'),90,18)
    USED.append('legs');S.put(520,240,barrel('#a08a72',1,G(TIGHTS(),0,-52,1.05)),110,18)
    S.put(640,214,barrel('#a98f78'),90,18);S.put(684,240,G(sack('#cfc0a8'),0,0),60,16)
    S.bits_([(580,350,G(cat_walk(),0,0)),(300,560,G(bt3(3),0,0)),(560,400,G(bits(4),0,0)),(400,440,G(bits(1),0,0)),(700,440,G(bits(6),0,0)),(620,280,G(pap(9),0,0)),(160,590,G(pk(0),0,0)),(420,590,G(mon(2),0,0)),(170,200,G(mon(0),0,0)),(440,356,G(ow(1),0,0)),(560,590,G(fr(0),0,0)),(150,540,G(cat_curl('#c9b79f'),0,-2))])
    # clouds for a sea, in front
    f+=front_fig+cl(13,1190,1230,'#8b8aa2',110,160)+arm("M640 1330Q560 1220 620 1150Q664 1108 680 1150Q676 1176 654 1168",26)+''.join(dot(x_,y_,4.6,'#c9b3c4',K,1.1) for x_,y_ in((604,1230),(602,1192),(624,1158)))+cl(12,1290,1330,'#9998ae',130,180)
    f+=G(cloud('#8c8ba1'),110,180)+G(cloud2('#7b7a92',2),330,110,.9)+G(tint(bat2(),'#484659'),250,300)+G(tint(bat(1.1),'#484659'),960,110)+G(ow(2)+G(O("M-14 -36Q-12 -48 0 -46Q12 -48 14 -36Q0 -42 -14 -36Z",'#5b5965',1.3),0,0),1230,340)
    w.fg.append(f);crew();return S.finish('ship')
