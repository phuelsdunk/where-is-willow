from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,41,58);w,r=S.w,S.r;KK=S.K
    way=LineString([(770,520),(640,500),(520,470),(400,470),(300,520),(250,640),(240,770)]).buffer(27).union(Point(400,410).buffer(112)).buffer(12).buffer(-12)
    bone=O("M-10 -2Q-15 -7 -11 -9Q-7 -10 -7 -5L7 -5Q7 -10 11 -9Q15 -7 11 -2Q15 3 11 5Q7 6 7 1L-7 1Q-7 6 -11 5Q-15 3 -10 -2Z",'#efe6d6',1.4)
    burrow=rabbit_burrow()
    S.land('#98a589',('#857266','#6f5f58'),blobs=['#84926f','#aab394','#8f9a84','#a59f84'],tuft='#667257',lip='#76846a',moon=(300,130,56),path=way,pc=('#c4b69f','#d6c9b3','#b3a48f'),ntuft=230,
        side=[(90,G(bone,0,34,1,1,14)),(230,tag('rabbit',G(burrow,0,36))),(420,D_("M0 8Q-6 20 2 30T-2 50M2 24q8 4 10 12",2.4,'#5f5049')),(560,G(bt3(3),0,46)),(680,G(bone,0,30,.8,1,-40))],side2=[(80,D_("M0 8Q8 18 0 30T4 52",2.4,'#5f5049')),(240,G(skull3(),0,46,1.1,1,12)),(430,G(bits(4),0,40)),(600,G(D_("M-16 6Q-8 -8 0 2T16 -4",5)+D_("M-16 6Q-8 -8 0 2T16 -4",2.6,'#c9a3ac'),0,34))],
        hang=[(4,D_('M0 -6Q-8 10 0 24T-2 52',2.4,'#7d6a5e')),(8,D_("M0 -6Q-6 14 2 30",2.4,'#7d6a5e')),(11,lantern(0,44)+D_("M0 -8V28",1.4))])
    # ---- pond
    pond=Polygon([(70,470),(110,430),(180,426),(214,470),(206,560),(170,640),(100,668),(52,620),(48,530)]).buffer(18).buffer(-8);pp=S.proj(pond).simplify(1);W0=w.p(130,545)
    w.bg.append(P(geo(pp.buffer(7)),'#7d6f5e',K,2,'data-f="1"')+P(geo(pp),'#6f8794',K,1.8,'data-f="1"')+P(geo(pp.difference(translate(pp,0,9))),SHC,'none',0,'data-f="1" opacity=".3"')+''.join(D_(f"M{W0[0]+a} {W0[1]+b}h{c}",1.6,'#a9c0c9') for a,b,c in((-60,-20,24),(10,-40,30),(30,20,22),(-30,40,26),(-80,10,14),(60,-14,16)))+C(W0[0]-34,W0[1]+14,17,'#efe3c4','none',0,8).replace('/>',' opacity=".7"/>'))
    S.water=pond
    # ---- treehouse in the far corner
    TX,TY=112,112;tk=O("M-40 10Q-24 -40 -28 -120L-70 -190L-56 -200L-18 -160L-8 -250H16L20 -160L64 -206L78 -196L32 -120Q26 -40 48 8Q26 2 12 12Q-2 2 -18 12Q-28 4 -40 10Z",'#7d6a5e',2.2)+D_("M-14 -20q6 -40 0 -80M12 -30q-6 -40 0 -90M-20 -140l-20 -30M24 -140l22 -30",1.5)+dot(4,-64,8,'#5b4d4c',K,1.6,11)
    q=unary_union([Point(x,y).buffer(z,7) for x,y,z in((-92,-226,44),(96,-230,46),(-56,-292,48),(58,-296,50),(0,-326,52),(-118,-190,28),(122,-196,30))]).buffer(-4).buffer(4)
    crown_=P(geo(q.simplify(1)),'#76886b',K,2.2)+D_(''.join(f"M{x} {y}q8 -10 17 0t15 0" for x,y in((-110,-230),(-70,-300),(-20,-340),(40,-310),(80,-250),(-96,-196),(70,-210),(10,-350),(-50,-262),(104,-214))),1.6,'#5c6d54')+D_(''.join(f"M{x} {y}q5 -7 11 0" for x,y in((-84,-250),(-40,-318),(20,-330),(62,-280),(100,-240),(-110,-208))),1.6,'#9aab8c')
    wl=tag('willow',G(WIL('walk'),0,0,.86));_i='<clipPath id="wd1"><path d="M-23 -262H23V-208H-23Z"/></clipPath>'
    hs=O("M-74 -160H74L66 -148H-66Z",W2,2)+L("M-60 -150L-24 -112M60 -150L26 -112",K,8)+L("M-60 -150L-24 -112M60 -150L26 -112",W2,4.4)+O("M-60 -160V-238H60V-160Z",'#a08672',2.2)+D_("M-60 -220H60M-60 -200H60M-60 -180H60M-34 -238v18M8 -220v20M-20 -200v20M36 -200v20M-44 -180v20M14 -180v20",1.1)+O("M-28 -270H28V-204H-28Z",'#8b7868',2)+O("M-23 -262H23V-208H-23Z",'#4f4653',1.7)
    hs=O("M-60 -160V-262L0 -304L60 -262V-160Z",'#a08672',2.2)+D_("M-60 -240H-28M28 -240H60M-60 -220H-28M28 -220H60M-60 -200H60M-60 -180H60M-44 -262v22M46 -240v20M-50 -220v20M-20 -200v20M36 -200v20M-44 -180v20M14 -180v20",1.1)+O("M-74 -160H74L66 -148H-66Z",W2,2)+O("M-28 -258H28V-196H-28Z",'#8b7868',2)+O("M-23 -253H23V-201H-23Z",'#4f4653',1.7)
    hs+='<clipPath id="wd1"><path d="M-23 -275H23V-201H-23Z"/></clipPath><g clip-path="url(#wd1)">'+G(ow(1),0,-202,1.05)+'</g>'+O("M-32 -202H32V-194H-32Z",W1,1.7)+O("M-78 -256L-4 -312L4 -312L78 -256L70 -246L0 -298L-70 -246Z",'#a5606a',2.2)+D_("M-60 -258L-2 -303M60 -258L2 -303",1.3,'#d9a0a0')+G(lantern(0,0),48,-226)+D_("M48 -240v-12",1.3)
    lad=L("M-46 6L-40 -156M-20 10L-16 -156",K,6.4)+L("M-46 6L-40 -156M-20 10L-16 -156",'#b08e6f',3)+''.join(L(f"M{-45+i*.75:.0f} {-8-i*20}h{26-i*.3:.0f}",K,5)+L(f"M{-45+i*.75:.0f} {-8-i*20}h{26-i*.3:.0f}",'#c9a884',2.2) for i in range(8))
    S.put(TX,TY,crown_+tk+hs+lad,380,24)
    S.put(134,150,G(kid('climb',view='b',tx=.4,arm='up',nosh=1),-24,-58),260,8,shadow=0)
    # ---- the other trees, every one grown differently
    S.put(262,66,leafy(r,230,c='#7f9073'),270,14);t1,tp=tree(r,240,'#75685f');S.put(60,300,t1+G(ow(0),20,-108,.9),260,13)
    S.put(404,58,fir(210,'#6b7f72'),240,13);S.put(560,60,leafy(r,205,'#857266','#8f9a70'),250,13);S.put(724,60,fir(180,'#74866c'),220,12);S.put(686,92,G(wl,0,0,1.04),150,12);S.put(712,126,fir(112,'#7d8f78'),130,10)
    t2,tp2=tree(r,200,'#867368');S.put(44,726,t2,220,12);S.put(330,40,fir(140,'#7d8f78'),180,10);S.put(486,36,fir(160,'#728570'),190,10);S.put(640,34,fir(130,'#6b7f72'),170,10)
    # ---- campfire
    S.put(404,404,fire(1.12),110,20);S.w.bg.append(P('M%.0f %.0fm-170 0a170 98 0 1 0 340 0a170 98 0 1 0 -340 0Z'%w.p(404,404),'url(#pool)','none',0,'opacity=".99"'))
    F=w.p(404,404);look=lambda x,y:glance(w.p(x,y)[0],w.p(x,y)[1]-98,F[0],F[1]-20)
    S.put(454,300,logseat(74),50,12)
    S.put(350,340,logseat(88,-1)+G(sitk('isolde',ln=18,arm='low',mood='calm',mouth='o',**{**look(334,330),'ex':''})+G(lantern(0,0),6,-46,1.05)+C(0,-62,30,'url(#glow)','none',0),2,-19),170,12)
    S.put(306,372,sitk('hood',ln=16,arm='chin',mood='shock',mouth='wobble',**glance(0,0,60,-6)),140,10)
    S.put(452,300,sitk('snow',ln=16,arm='point',mood='happy',mouth='tongue',**look(452,300)),140,10)
    KK('pippa',360,484,arm='nose',mood='sleep',mouth='o',tx=.55,ty=.1,add=''.join(star(x,y,q,'#e3b96a') for x,y,q in((32,-76,6),(44,-68,4),(46,-84,4),(57,-76,3))))
    S.put(476,372,guitarist(tx=-.4,ty=.2),150,13)
    KK('cloud',498,430,arm='present',tx=-.6,ty=.2,mouth='tongue',mood='happy',pre='',add=L("M28 -34L-20 -40",K,3.6)*0)
    st=lambda x0,y0,x1,y1,b=0:L(f"M{x0} {y0}L{x1} {y1}",K,3.8)+L(f"M{x0} {y0}L{x1} {y1}",'#b08e6f',1.7)+O(f"M{x1-6} {y1-4}q6 -5 11 0v8q-6 4 -11 0Z",'#f3ece0' if not b else '#7d5f52',1.4)
    a,c=w.p(476,342)
    # ---- ghost story audience
    KK('spike',292,436,arm='up',mood='shock',mouth='wobble',tx=.4,ty=-.35)
    # ---- tents
    S.put(610,208,tent2('#a5707a','#c9a3a0'),110,34);S.put(206,300,tent2('#7a88a3','#a9b3c8',-1,G(P("M-14 -34l8 -3l2 8l-8 3Z",'#c2a262',K,1.2),30,-10)),110,32)
    KK('yawn',552,250,arm='cheer',mood='sleep',mouth='o',tx=.3,ty=-.4)
    S.put(596,268,G(O("M-46 4Q-52 -14 -34 -16H26Q42 -14 40 0Q30 12 -30 12Z",'#8fa088')+D_("M-20 -16l-4 27M4 -16l-2 28M24 -15l0 26",1.4,'#c9d0b0')+G(cat_curl('#cbbfae'),-18,-14,.75),0,0),40,20) 
    # ---- hollow log with the usual legs
    x,y=300,650;USED.append('legs');S.cbox(x-50,y-18,100,36,30)
    lg=O("M-56 -40Q-66 -22 -56 -4L42 22Q58 6 46 -20Z",'#8f7868',2.2)+dot(46,1,19,'#6a5a50',K,2,22)+dot(48,2,13,'#4a4148','none',0,16)+D_("M-46 -28l30 8M-50 -14l40 11M-20 -6l34 9M-10 -24l36 9",1.3)+G(shroom(0,0,1.2,'#b98b78'),-34,-38)+G(shroom(0,0,.9,'#c9b48c'),-20,-32)+leaf(-52,-34,-50,'#8fa088',.9)
    S.put(x,y,lg+G(tag('legs',TIGHTS()),50,8,1,1,78),70,30)
    # ---- mushroom street
    S.put(650,392,bigshroom(112,'#b0675c',1.1,1),150,18);S.put(700,440,bigshroom(74,'#c2a262'),110,12);S.put(708,352,bigshroom(60,'#8f7a9b',1),90,12);S.put(628,446,bigshroom(40,'#a5707a',.8),60,10)
    S.put(604,416,kid('moss',arm='hug',mood='sleep',mouth='smile',tx=.7,ty=.1,ex='')+heart(28,-112,1).replace('#111','#b58a9c'),150,13)
    a,c=w.p(700,440,74);S.put(700,441,G(snail(0,0,1.0),0,-82),120,8,shadow=0)
    # ---- pond life
    S.put(150,486,cutw(mon(1),9,20,'#a9c0c9'),60,10,1.7,shadow=0);S.put(96,570,lily('#8fa088',1)+G(tint(frog(1),None,'#aebf9f'),0,-3,.9),50,8,shadow=0);S.put(160,602,lily('#9fb08d'),20,8,shadow=0);S.put(112,640,lily('#7f9470',1),20,8,shadow=0)
    KK('bowl',226,574,arm='both',tx=-.7,ty=.3,mood='bored',mouth='flat');a,c=w.p(226,574);X,Y=w.p(160,560);
    w.fg.append(L(f"M{a+14} {c-32}L{a-34} {c-92}",K,4)+L(f"M{a+14} {c-32}L{a-34} {c-92}",'#b08e6f',1.8)+D_(f"M{a-34} {c-92}Q{X-16} {Y-70} {X} {Y-38}",1)+tag('boot',G(bits(10),X,Y-20,1.15))+D_(f"M{X-4} {Y-10}l-1 5M{X+3} {Y-11}l1 6",1.4,'#a9c0c9'))
    # ---- lost hikers
    None
    mp=O("M-22 -58L-8 -62L8 -57L22 -61V-37L8 -33L-8 -38L-22 -34Z",'#e6d8b8',1.7)+D_("M-8 -62V-38M8 -57V-33M-18 -50q8 4 12 -2t12 2t10 -2",1.1)+P("M12 -44l5 5M17 -44l-5 5",'none','#a5606a',2)+P("M-17 -39l3 -6l3 6Z",'#8fa088',K,1)
    S.put(560,566,tag('map',kid('bob',arm='read',mood='sad',mouth='wobble',tx=.15,ty=.9)+mp+dot(-14,-46,4,'#f1e0cf',K,1.7)+dot(14,-46,4,'#f1e0cf',K,1.7)),150,13)
    sg=O("M-3 0V-104H3V0Z",'#8f7356',1.7)+O("M-34 -98H20L30 -90L20 -82H-34Z",'#c9a884',1.6)+O("M34 -78H-18L-28 -70L-18 -62H34Z",'#b59a78',1.6)+O("M-22 -58H26L34 -51L26 -44H-22Z",'#c9a884',1.6)+star(-22,-90,5,'#8b6f5e')+D_("M-10 -90h22M-8 -70h30M-14 -51h26",1.8,'#6a5a50')+G(raven(0,0,.9),0,-108)
    S.put(746,548,sg,140,8)
    T=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='grin',arm='point',fx=['cateye'],tx=.6,ty=-.2,lash=1,walk=1,lg='stripe',lc='#efe6d8',lc2='#7a6f8c',shoe='#5b5560',ex=witchhat('#7a6f8c','#e8dfb9')))
    pack=backpack()
    S.put(500,560,pack+T,190,15,1.12)
    KK('locs',440,560,view='b',tx=.4,arm='wave');KK('puffs',500,734,arm='present',mood='happy',mouth='smile',tx=.4,ty=.7,add=O("M14 -46H46L42 -26H18Z",'#c9a86f',1.7)+D_("M16 -40h28M17 -33h26",1.1)+D_("M16 -46Q30 -70 44 -46",2)+shroom(22,-46,1,'#b98b78')+shroom(32,-47,1.2,'#a5707a')+shroom(40,-45,.8,'#c9b48c'))
    # ---- Bigfoot waves, Otis photographs the wrong side
    S.put(716,216,tag('bigfoot',bigfoot()),160,20);KK('otis',700,292,arm='cam',tx=-.7,ty=.2)
    # ---- Barty sleeps, Gus sings, Nova looks up
    br=w.p(560,60);S.put(520,120,G(kid('barty',arm='cross',mood='sleep',mouth='fang',nosh=1,ex=''),0,-190,1,1,180)+L("M-30 -190Q0 -198 60 -176",K,11)+L("M-30 -190Q0 -198 60 -176",'#857266',7)+zzz(30,-44),215,10,shadow=1)
    rock_=O("M-40 6Q-48 -18 -24 -30L6 -36L34 -20Q48 -4 38 8Q0 18 -40 6Z",'#a59ca0')+D_("M-20 -28l8 14l-6 10M10 -34l6 16l14 4",1.3)
    S.put(400,190,rock_+tag('gus',G(kid('gus',arm='up',mood='joy',mouth='o',tx=-.45,ty=-.95,nosh=1),-2,-26))+D_("M-34 -118q-8 -4 -6 -12M-42 -108q-12 -4 -12 -16",1.7),170,22)
    None
    KK('nova',284,176,tx=.75,ty=-.85,mouth='o')
    # ---- Juniper and Ines decorate a trunk, Theo reads to Poe, Dance chases lights
    x,y=690,618;tkf=O("M-30 8Q-22 -40 -26 -150L-10 -166L4 -154L20 -170L28 -150Q22 -40 36 6Q16 0 4 10Q-10 0 -30 8Z",'#8b7868',2.2)+D_("M-16 -10q6 -30 0 -50M18 -20q-5 -30 1 -60",1.4)+dot(-9,-96,7,'#f3ece0','#5f6590',1.8)+dot(12,-96,7,'#f3ece0','#5f6590',1.8)+dot(-11,-95,2.6,K)+dot(10,-95,2.6,K)+D_("M-12 -74Q2 -64 16 -76",2.6,'#a5606a')+P("M0 -88l-4 8h7Z",'#c2a262','#5f6590',1.4)+D_("M-18 -108l12 -3M6 -111l12 4",2.4,'#5f6590')
    S.put(x,y,tkf+G(leaf(0,0,20,'#8fa088',1.4),-20,-158)+leaf(26,-156,40,'#8fa088',1.2),190,14)
    KK('ines',650,640,arm='none',tx=.85,ty=-.1,mood='sly',mouth='tongue',add=tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -60 28 -76",'#e6dcc8')+L("M25 -74L42 -90",K,4)+L("M25 -74L42 -90",'#c9a86f',1.8)+L("M42 -90l4 -4",'#a5606a',4)+dot(28,-76,4.1,'#cfa184',K,1.8))
    KK('juniper',632,704,arm='hip',tx=.8,ty=-.55,mood='happy',mouth='grin')
    KK('theo',352,752,arm='chin',tx=.45,ty=.8,ex='',mood='calm',mouth='smile');S.put(396,764,G(raven(0,-4,1.15),0,0),40,8)
    net=L("M22 -66L52 -112",K,4)+L("M22 -66L52 -112",'#b08e6f',1.8)+dot(60,-124,14,'none',K,3.4,12)+dot(60,-124,14,'none','#c2a262',1.4,12)+P("M47 -121Q52 -96 76 -100Q72 -112 73 -120Z",'#efe6d8',K,1.4,'opacity=".85"')
    KK('dance',356,540,arm='point',walk=1,tx=.6,ty=-.7,mood='joy',mouth='grin',add=net)
    KK('pony',130,730,arm='wave',tx=.6,ty=-.5,mouth='o',add=O("M22 -96h16v18h-16Z",'#dfe6da',1.6)+O("M20 -100h20v5h-20Z",'#8b7868',1.4)+''.join(dot(x,y,1.8,'#efd98a') for x,y in((27,-90),(33,-85),(29,-82)))+C(30,-88,18,'url(#glow)','none',0))
    KK('bun',262,742,arm='read',bookc='#7e9181',tx=-.4,ty=.75,mood='calm',mouth='o')
    # ---- small wood people
    S.put(176,238,tag('fox',fox(ex=D_("M22 -8Q32 -16 40 -8Q46 0 54 -6",7)+D_("M22 -8Q32 -16 40 -8Q46 0 54 -6",4,'#a5606a'))+D_("M-44 -8h-14M-46 -16h-18",1.6)),60,12,1.1)
    S.put(750,440,tag('hedgehog',hedgehog(L("M14 -8L26 -26",K,3.4)+L("M14 -8L26 -26",'#b08e6f',1.5)+O("M22 -34q5 -4 10 0v8q-5 4 -10 0Z",'#f3ece0',1.4))),50,9,1.12)
    S.bits_([(238,382,G(mon(0),0,0)),(180,390,G(mon(4),0,0)),(740,560,G(bits(12),0,0)),(520,520,G(bits(13),0,0)),(440,752,G(fr(3),0,0)),(620,750,G(V(mon(2),60),0,0)),(600,560,G(bits(7),0,0)),(560,160,G(pk(0),0,0)),(740,740,G(cat_walk(),0,0)),(560,752,G(shroom(0,0,1.6,'#b98b78')+shroom(12,3,1.1,'#c9b48c'),0,-4)),(24,470,G(shroom(0,0,1.5,'#8f7a9b')+shroom(-12,2,1,'#a5707a'),0,-4)),(200,720,G(shroom(0,0,1.7,'#c2a262')+shroom(13,2,1.2,'#7a88a3'),0,-4)),(540,630,G(bits(3),0,0)),(280,570,G(posy(r,5),0,0)),(740,470,G(posy(r,5),0,0)),(640,300,G(posy(r,4),0,0)),(440,240,G(posy(r,5),0,0)),(390,620,G(pap(9),0,0)),(20,540,G(posy(r,4),0,0)),(660,150,G(mon(3),0,-3)),(360,130,G(bigshroom(34,'#7f8b78',.9),0,0)),(740,130,G(bigshroom(44,'#b98b78',.9),0,0)),(530,752,G(bits(9),0,0)),(752,680,G(cd(5),0,0)),(30,620,G(bigshroom(36,'#a5606a',.9),0,0))])
    f=''
    for i,(x,y) in enumerate(((250,700),(330,560),(560,470),(800,520),(930,560),(1040,700),(640,820),(900,760),(420,760),(760,640),(1120,640),(520,600),(700,960),(880,980),(600,1010))):f+=C(x,y,13,'url(#glow)','none',0)+dot(x,y,1.9,'#efd98a')
    f+=G(cloud('#8c8ba1'),120,1190,.9)+G(cloud2('#7b7a92',1),1270,1230,1.1)+G(cloud2('#7b7a92',2),320,1310,.9)+G(cloud2('#74748c',0),90,330,.9)+G(cloud2('#74748c',1),1290,250,1)+G(tint(bat2(),'#484659'),520,130)+G(tint(bat(1.1),'#484659'),1010,90)+G(tint(bat(.8),'#5a5870'),1130,190,1,1,14)+G(ow(2),1000,240,1)
    w.fg.append(f);crew();return S.finish('woods')
