from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,57,58);w,r=S.w,S.r
    j_=[0]
    def KK(n,x,y,add='',pre='',**k):j_[0]+=1;S.put(x,y,pre+cold(n,j_[0],**k)+add,150,13)
    way=LineString([(770,600),(640,590),(520,540),(420,470),(330,470),(300,360),(262,300)]).buffer(24).union(Point(400,500).buffer(96)).buffer(12).buffer(-12)
    S.land('#a3a58e',('#7f7672','#6b6464'),blobs=['#979a84','#b3b29b','#a59f92','#8f957d'],tuft='#6f7a64',lip='#7b866f',rock='#8f8b98',moon=(1120,130,56),path=way,pc=('#bdb4a6','#cdc5b8','#aba296'),ntuft=210,
        side=[(140,G(D_("M-22 0Q-22 -14 -8 -14T8 -4T-4 6T-12 -2",3,'#d9cfbe'),0,36)),(430,G(skull3(),0,46,1,1,-8)),(650,G(bits(4),0,36))],side2=[(180,G(bt3(18),0,46)),(520,D_("M0 8Q8 18 0 30T4 52",2.4,'#5f5049'))],hang=[(3,O("M-6 -8H6L1 26Z",'#cfe0ea',1.6)),(8,lantern(0,44)+D_("M0 -8V28",1.4)),(12,O("M-7 -8H7L1 30Z",'#cfe0ea',1.6))])
    # ----- a lake made of melted snow, fed by a waterfall
    pond=Polygon([(60,330),(120,240),(175,215),(215,270),(222,350),(236,430),(180,500),(90,500),(44,430)]).buffer(16).buffer(-8);pp=S.proj(pond).simplify(1);W0=w.p(140,410)
    w.bg.append(P(geo(pp.buffer(7)),'#8d8590',K,2,'data-f="1"')+P(geo(pp),'#86aab8',K,1.8,'data-f="1"')+P(geo(pp.difference(translate(pp,0,9))),SHC,'none',0,'data-f="1" opacity=".3"')+''.join(D_(f"M{W0[0]+a} {W0[1]+b}q{c/2} -5 {c} 0",1.6,'#c9dde4') for a,b,c in((-60,-20,24),(20,-30,30),(30,20,22),(-30,30,26),(-80,10,14),(60,-8,16))));S.water=pond
    # ----- the mountains, with a lot going on up there
    S.put(330,30,peak(120,210,'#a09aaa'),230,20);S.put(40,250,peak(120,220,'#9a94a6'),240,20)
    fl=D_("M0 0V-44",3)+O("M0 -44L34 -36L0 -26Z",'#a5606a',1.7)+star(12,-36,4.6,'#efe4c8')
    fall_=O("M-88 -116Q-74 -124 -60 -114L-64 -20L-52 34L-96 40L-92 -30Z",'#a9ccd8',1.8)+D_("M-80 -108V-20L-82 30M-70 -108L-73 -20L-66 28",1.6,'#e6f2f4')
    S.put(150,150,peak(190,330,'#8f8a9c',fall_+O("M10 -70Q12 -112 44 -112Q78 -110 78 -66Q44 -52 10 -70Z",'#4a4458',2)+C(44,-74,34,'url(#glow)','none',0)+''.join(dot(x,-86,4.6,'#f0dfa6',K,1)+dot(x+1,-86,1.8,K) for x in(36,52))),360,60)
    X,Y=w.p(150,150);w.fg.append(G(fl,X-14,Y-326)+G(tag('top',G(snail(0,0,1.25),0,0)),X+6,Y-321,1,1,10))
    yt=bigfoot().replace('#8d7668','#e3e6ee').replace('#6c584d','#aab0c0').replace('#cbb39c','#b9bfd0');S.put(262,70,tag('yeti',yt),165,14)
    S.put(306,92,boulder(62,66,'#9a94a2'),70,30)
    # two climbers on one rope
    a,c=X+118,Y-86;w.fg.append(D_(f"M{X+46} {Y-218}Q{X+84} {Y-150} {X+96} {Y-122}",2.6,'#c2a262')+G(cold('climb',3,view='b',arm='up',tx=-.3,nosh=1),X+66,Y-128,.8)+G(cold('spike',2,arm='up',mood='shock',mouth='wobble',tx=-.3,ty=.6,nosh=1),X+112,Y-22,.8))
    # ----- trees
    for x,y,h,c_ in((470,50,170,'#6b7f72'),(520,34,130,'#7d8f78'),(700,50,190,'#6b7f72'),(740,110,140,'#7d8f78'),(650,36,140,'#74866c'),(36,560,170,'#728570'),(40,640,130,'#7d8f78')):S.put(x,y,fir(h,c_),h+20,12)
    # ----- tents, one of them snores
    S.put(560,170,tent2('#7a88a3','#a9b3c8'),110,34);S.put(120,610,tent2('#c2a262','#d9c48e',-1),110,34)
    paw=lambda x_:O(f"M{x_-13} 14Q{x_-15} -4 {x_} -5Q{x_+15} -4 {x_+13} 14Q{x_} 20 {x_-13} 14Z",'#7d6555',1.7)+dot(x_,6,5,'#c9a894',K,1.2)+''.join(dot(x_+q,-1+abs(q)*.2,2.2,'#c9a894',K,.9) for q in(-7,0,7))
    S.put(676,236,tag('snore',G(tent2('#7f9470','#aab894'),0,0,1.25)+G(paw(-34)+paw(-4),0,16)+dot(-22,-8,1,K))+zzz(-40,-104)+D_("M30 -96l5 -7M44 -88l8 -4",1.6),140,42)
    # ----- fire, stew, songs
    S.put(400,500,fire(1.05),110,20);X0,Y0=w.p(400,500);w.bg.append(P(f"M{X0:.0f} {Y0:.0f}m-160 0a160 92 0 1 0 320 0a160 92 0 1 0 -320 0Z",'url(#pool)','none',0,'opacity=".99"'))
    lk=lambda x,y:glance(w.p(x,y)[0],w.p(x,y)[1]-98,X0,Y0-20)
    S.put(452,404,logseat(88),50,12);S.put(446,410,sitk('hood',ln=16,arm='hug',mood='shock',mouth='o',**lk(446,410)),140,10)
    S.put(330,436,logseat(80,-1)+G(sitk('snow',ln=16,arm='point',mood='happy',mouth='grin',**lk(330,436)),0,-18),160,12)
    S.put(492,456,guitarist(tx=-.4,ty=.2,hat=headfit('locs',bobble('#7a88a3','#efe6d8'),dict(tx=-.4))),150,13)
    st=lambda b:L("M26 -52L66 -30",K,3.8)+L("M26 -52L66 -30",'#b08e6f',1.7)+(O("M60 -38q8 -5 14 2l-3 10q-9 4 -14 -3Z",'#4f4653',1.5)+O("M62 -40Q56 -52 66 -60Q66 -52 74 -50Q76 -42 72 -38Z",'#cf9468',1.4) if b else O("M60 -38q8 -5 14 2l-3 10q-9 4 -14 -3Z",'#f3ece0',1.4))
    S.put(322,520,cold('pippa',1,arm='present',mood='shock',mouth='o',tx=.6,ty=.4)+tag('burnt',G(st(1),0,0)),150,13)
    KK('cloud',418,590,arm='present',view=None,mood='happy',mouth='tongue',tx=-.3,ty=-.3) if 0 else S.put(436,590,cold('cloud',4,arm='present',mood='happy',mouth='tongue',tx=-.4,ty=-.2),130,13)
    # ----- washing line: socks, socks, socks
    p1,p2=w.p(560,330),w.p(720,420);pol=lambda p:L(f"M{p[0]} {p[1]}v-112",K,6)+L(f"M{p[0]} {p[1]}v-112",W1,3)
    ln=lambda t:(p1[0]+(p2[0]-p1[0])*t,p1[1]+(p2[1]-p1[1])*t-108+22*4*t*(1-t))
    sk=lambda c,c2,f=1:G(O("M-6 0H6V20Q8 26 15 27Q17 36 6 36Q-6 36 -6 26Z",c2,1.6)+(''.join(P(f"M-6 {q}H6V{q+4}H-6Z",c,'none',0) for q in(4,12,20)) if c else '')+D_("M-6 0H6V20Q8 26 15 27Q17 36 6 36Q-6 36 -6 26Z",1.6),0,0,1.1,f)
    its=[sk('#5b5965','#f3eee5'),sk('#5b5965','#f3eee5'),O("M-15 0L-22 12L-14 16V40H14V16L22 12L15 0Q0 7 -15 0Z",'#a5707a',1.7),sk('','#8fa088'),sk('#a5606a','#f3eee5'),O("M-14 0H14L18 34H3L0 16L-3 34H-18Z",'#7a88a3',1.7),sk('#5b5965','#f3eee5',-1),sk('#5b5965','#f3eee5'),G(tint(bat2(),'#5b5965'),0,20,.9,1,180)]
    wl="M"+"L".join("%.0f %.0f"%ln(i/20) for i in range(21));g=pol(p1)+pol(p2)+L(wl,K,2.4)
    for i,q in enumerate(its):
        t=(i+.8)/(len(its)+.6);a,c=ln(t);bt_=G(q,a,c,1,1,r.uniform(-4,4))+D_(f"M{a-5:.0f} {c-3:.0f}v6M{a+5:.0f} {c-3:.0f}v6",2.6,'#c2a262');g+=tag('batsock',bt_) if i==8 else bt_
    w.add(560,720,372,378,g,130,0)
    # ----- a heap of rucksacks, and somebody between them
    rs=lambda c,c2,h=74:O(f"M-26 4Q-32 {-h*.5:.0f} -24 {-h*.86:.0f}Q0 {-h*1.08:.0f} 24 {-h*.86:.0f}Q32 {-h*.5:.0f} 26 4Q0 13 -26 4Z",c,2)+O(f"M-26 {-h*.6:.0f}Q-28 {-h*.95:.0f} 0 {-h:.0f}Q28 {-h*.95:.0f} 26 {-h*.6:.0f}Q0 {-h*.46:.0f} -26 {-h*.6:.0f}Z",c2,1.8)+O("M-17 -4V-26H17V-4Q0 2 -17 -4Z",shade_(c,-.1),1.6)+D_(f"M-10 {-h*.66:.0f}V-22M10 {-h*.66:.0f}V-22",3)+D_(f"M-10 {-h*.66:.0f}V-22M10 {-h*.66:.0f}V-22",1.3,'#d9c48e')
    rl=lambda c:G(O("M-30 -8Q-36 -8 -36 0Q-36 8 -30 8H30Q36 8 36 0Q36 -8 30 -8Z",c,1.8)+dot(31,0,7,shade_(c,.25),K,1.4,8)+crl(31,0,6,K)+D_("M-16 -8V8M8 -8V8",2),0,0)
    x,y=664,540;S.put(x-16,y-22,G(only_top(tag('willow',WIL('crouch')),-66),0,24),90,8,shadow=0)
    S.put(x-52,y+4,rs('#8f7a9b','#b9a5c0',70)+G(rl('#7a88a3'),0,-76),100,16);S.put(x-6,y-2,rs('#8b9a78','#b98b78',80),90,16);S.put(x+34,y-30,rs('#a5707a','#c9a3a0',86)+G(rl('#c2a262'),0,-92),110,16);S.put(x+18,y+26,rs('#7a88a3','#c2a262',52),60,14)
    # ----- the goat, and what is left of the map
    mp=O("M-2 -8L14 -14L28 -8L44 -12V12L28 16L20 10L14 14L8 6L0 10Z",'#e6d8b8',1.6)+D_("M14 -12V10M28 -8V14M20 0h8v6h8",1.2,'#8f6a72')
    S.put(715,655,tag('goat',G(goat(G(mp,38,-50,.8)),0,0,1.1)),110,20)
    KK('bob',470,680,arm='up',mood='sad',mouth='wobble',tx=.7,ty=.2);KK('otis',500,380,arm='cam',tx=-.6,ty=.2)
    # ----- everybody else
    KK('nova',420,130,mouth='o',tx=.4,ty=-.9,mood='happy',arm='point');KK('theo',620,740,arm='read',bookc='#a5606a',tx=-.3,ty=.8,ex='',mood='calm',mouth='smile')
    KK('locs',250,570,view='b',arm='wave',tx=-.4);KK('puffs',230,640,arm='present',mood='happy',mouth='smile',tx=.5,ty=.4,add=O("M14 -46H46L42 -26H18Z",'#c9a86f',1.7)+D_("M16 -40h28M17 -33h26",1.1)+D_("M16 -46Q30 -70 44 -46",2)+dot(24,-48,4,'#7a6f9b',K,1.2)+dot(32,-49,4,'#7a6f9b',K,1.2)+dot(38,-47,3.6,'#a5606a',K,1.2))
    KK('moss',330,680,arm='hug',mood='happy',mouth='smile',tx=.5,ty=.6,ex='');KK('juniper',280,250,arm='chin',tx=-.6,ty=-.6,mood='sly',mouth='smirk')
    KK('isolde',500,250,arm='rail',tx=-.4,ty=.2,mood='calm',mouth='o',ex='');KK('ines',400,300,arm='hip',tx=.5,ty=.1,mood='sly',mouth='tongue')
    S.put(150,470,cutw(cold('bowl',3,arm='up',mood='shock',mouth='o',tx=.3,ty=-.1,nosh=1),30,20,'#d9ebf0'),110,12,shadow=0)
    KK('dance',390,390,arm='up',walk=1,mood='joy',mouth='grin',tx=.4,ty=0);KK('pony',580,240,arm='hip',tx=-.6,ty=-.2,mood='bored',mouth='flat')
    KK('bun',180,730,arm='read',bookc='#7e9181',tx=.4,ty=.8,mood='calm',mouth='smile')
    # hammock with Gus, Barty asleep upside down in a fir
    p1,p2=w.p(590,60),w.p(690,110);S.put(590,66,L("M0 0V-96",K,11)+L("M0 0V-96",'#857266',7),110,8);S.put(692,112,L("M0 0V-96",K,11)+L("M0 0V-96",'#857266',7),110,8)
    a,c=(p1[0]+p2[0])/2,(p1[1]+p2[1])/2;w.add(600,690,92,104,O(f"M{p1[0]} {p1[1]-78}Q{a} {c+10} {p2[0]} {p2[1]-78}Q{a+4} {c-30} {p1[0]} {p1[1]-78}Z",'#c9a3a0',1.8)+G(kid('gus',mood='sleep',mouth='o',arm='sit',nosh=1),a+34,c-16,.86,1,-74)+O(f"M{p1[0]+14} {p1[1]-62}Q{a} {c+16} {p2[0]-8} {p2[1]-68}Q{a} {c-6} {p1[0]+14} {p1[1]-62}Z",'#b98b8d',1.8)+zzz(a-30,c-62),130,0)
    KK('barty',740,200,arm='show',mood='bored',mouth='fang',tx=.5,ty=0)
    S.put(76,712,G(cold('yawn',2,mood='sleep',mouth='o',arm='sit',nosh=1),46,0,.95,1,-84)+O("M-8 14Q-14 -22 20 -24L62 -20Q72 -4 60 14Q20 22 -8 14Z",'#7f9470',1.9)+D_("M8 -20L4 16M26 -22L24 18M44 -20V16",1.4,'#c9d0b0')+zzz(-52,-40),60,26)
    # teacher with binoculars on a rock
    te=stu(dict(of='coat',c=('#7a6f8c','#c2a262',''),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='o',arm='up',tx=-.3,ty=-.7,lash=1,lg='trouser',lc='#5b5965',nosh=1,ex=witchhat('#7a6f8c','#e8dfb9')))
    S.put(600,680,boulder(46,40)+G(te,0,-34)+G(backpack(),-2,-34,.0001),200,18)
    # legs in a marmot's hole, and the marmot is not amused
    USED.append('legs');S.put(520,740,O("M-34 6Q-28 -14 0 -18Q28 -14 34 6Q0 18 -34 6Z",'#8f7d6c',1.8)+G(TIGHTS(),0,-10,1.05)+O("M-20 2Q0 -14 20 2Q0 10 -20 2Z",'#a08d7a',1.4),80,20)
    mm=O("M-13 2Q-18 -30 0 -40Q18 -30 13 2Q0 8 -13 2Z",'#a9876a',1.8)+dot(-9,-42,3.6,'#a9876a',K,1.3)+dot(9,-42,3.6,'#a9876a',K,1.3)+dot(0,-36,11,'#a9876a',K,1.7,10)+dot(-4,-38,1.6,K)+dot(4,-38,1.6,K)+dot(0,-33,2,'#5f4d45')+O("M-2.500 -31h5v5h-5Z".replace('.500','.5'),W,1)+dot(0,-12,8,'#d3bda2','none',0,11)+D_("M-12 -20Q-4 -12 4 -20M12 -20Q8 -14 2 -16",3)+D_("M-7 -43l5 2M7 -43l-5 2",1.6)
    S.put(580,560,tag('marmot',mm),50,10)
    S.put(640,440-190,D_("M0 0",.1),5,3,shadow=0)
    # kettle on a stone, signs, small life
    S.put(500,560,boulder(20,14)+G(teapot('#6f8f94',1),0,-12,.9),40,14)
    sg=O("M-3 0V-100H3V0Z",'#8f7356',1.7)+O("M-34 -96H20L30 -88L20 -80H-34Z",'#c9a884',1.6)+O("M34 -74H-18L-28 -66L-18 -58H34Z",'#b59a78',1.6)+P("M-20 -84l7 -9l5 5l4 -5l8 9Z",'#8d8590',K,1)+D_("M-6 -66h28",1.8,'#6a5a50')+G(raven(0,0,.9),0,-102);S.put(750,380,sg,130,8)
    S.put(270,740,boulder(34,28),40,20);S.put(330,300,boulder(26,22),30,16);S.put(470,330,boulder(30,24,'#aaa3ad'),30,18)
    S.bits_([(740,740,G(ow(1),0,0)),(380,744,G(hedgehog(),0,0)),(440,744,G(bits(9),0,0)),(690,300,G(bits(1),0,0)),(560,440,G(bits(10),0,0)),(610,420,G(mon(4),0,0)),(300,600,G(mon(2),0,0)),(420,240,G(fox(),0,0)),(360,220,G(posy(r,5),0,0)),(540,300,G(posy(r,5),0,0)),(380,640,G(pap(9),0,0)),(240,700,G(posy(r,5),0,0)),(690,650,G(bt3(14),0,0)),(30,740,G(shroom(0,0,1.5,'#b98b78'),0,-4)),(740,260,G(posy(r,4),0,0)),(500,610,G(bits(7),0,0)),(120,560,G(fr(3),0,0)),(400,720,G(bits(3),0,0)),(560,230,G(bits(0),0,0)),(690,740,G(bk(6),0,0)),(300,560,G(bits(11),0,0)),(740,400,G(cat_curl(),0,0)),(620,640,G(posy(r,4),0,0)),(440,200,G(mon(3),0,0))])
    f=G(cloud('#8c8ba1'),110,1190,.9)+G(cloud2('#7b7a92',1),1270,1220,1.1)+G(cloud2('#7b7a92',2),330,1310,.9)+G(cloud2('#8d8ca3',0),500,330,1.1)+G(cloud2('#8d8ca3',1),840,250,.8)+G(cloud2('#74748c',1),1290,300,1)+G(tint(bat2(),'#484659'),260,170)+G(ow(2),1000,330,1)
    w.fg.append(f);crew();return S.finish('camp')
