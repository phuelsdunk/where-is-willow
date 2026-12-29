from willow import *
SN='#eef0f6'
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,95,58);w,r=S.w,S.r
    def KK(n,x,y,j,add='',pre='',view=None,**k):
        if view:k['view']=view
        S.put(x,y,pre+cold(n,j,**k)+add,150,13)
    S.land('#dfe3ee',('#8b8597','#777285'),blobs=['#cfd5e4','#eef0f6','#d3d3e4','#c9d0e0'],tuft='#9aa0b8',lip='#f3f4f8',rock='#8f93a8',moon=(360,116,60),ntuft=90,
        side=[(130,G(bt3(4),0,42)),(330,G(D_("M-16 6Q-8 -8 0 2T16 -4",5)+D_("M-16 6Q-8 -8 0 2T16 -4",2.6,'#b9c9e0'),0,34)),(560,G(skull3(),0,46,1,1,-10))],side2=[(200,G(bits(4),0,40)),(460,G(bk(1),0,40,.9))],
        hang=[(3,O("M-6 -8H6L1 26Z",'#cfe0ea',1.6)),(5,O("M-5 -8H5L0 18Z",'#cfe0ea',1.5)),(8,O("M-7 -8H7L1 34Z",'#cfe0ea',1.6)),(11,lantern(0,44)+D_("M0 -8V28",1.4)),(13,O("M-5 -8H5L0 20Z",'#cfe0ea',1.5))])
    # ----- the lake
    lake=Polygon([(190,300),(300,214),(470,206),(610,260),(650,380),(620,520),(520,620),(360,640),(230,580),(170,450)]).buffer(50).buffer(-26);lp=S.proj(lake).simplify(1);IC='#b3cedb'
    b=P(geo(lp.buffer(9)),'#f6f7fa',K,2,'data-f="1"')+P(geo(lp),IC,K,1.8,'data-f="1"')+P(geo(lp.difference(translate(lp,0,10))),'#7f9db2','none',0,'data-f="1" opacity=".55"')
    for _ in range(30):
        x,y=r.uniform(190,630),r.uniform(220,620)
        if lake.contains(Point(x,y).buffer(40)):X,Y=w.p(x,y);q=r.uniform(20,60);b+=D_(f"M{X-q:.0f} {Y+q*.28:.0f}L{X+q*.4:.0f} {Y-q*.3:.0f}",r.choice([1.6,2.6,5]),r.choice(['#d9e8ef','#c6dce6','#e6f0f4']))
    for x,y in((300,400),(520,330),(430,560)):X,Y=w.p(x,y);b+=D_(f"M{X} {Y}l22 6l12 -5l20 9M{X+22} {Y+6}l4 10l12 6M{X} {Y}l-18 4l-10 -4",1.2,'#7f9db2')
    # what sleeps under the ice
    X,Y=w.p(410,470);b+=P(f"M{X-150} {Y+10}Q{X-80} {Y-40} {X+30} {Y-30}Q{X+120} {Y-20} {X+170} {Y+14}Q{X+200} {Y-14} {X+218} {Y+2}Q{X+196} {Y+24} {X+168} {Y+28}Q{X+70} {Y+56} {X-30} {Y+46}Q{X-120} {Y+44} {X-150} {Y+10}Z",'#8fb0c2','none',0,'opacity=".5"')
    fz=''
    X,Y=w.p(500,316);b+=P(f"M{X-44} {Y}Q{X-40} {Y-24} {X} {Y-25}Q{X+42} {Y-23} {X+44} {Y}Q{X+38} {Y+23} {X} {Y+24}Q{X-40} {Y+22} {X-44} {Y}Z",'#9dbdcc','#7f9db2',1.6)+tag('fish',G(O("M-24 0Q-18 -13 0 -13Q14 -12 20 -3L32 -11V11L20 3Q14 12 0 13Q-18 12 -24 0Z",'#8fa7a0',1.6)+dot(-12,-3,4.4,W,K,1.2)+dot(-12,-3,1.7,K)+D_("M-22 4q5 3 9 0M-3 -9q5 9 0 18M5 -9q5 9 0 18",1.2)+D_("M-9 -10l-7 -3",1.6),X-2,Y))+D_(f"M{X-30} {Y+10}l22 -22M{X+8} {Y+16}l20 -20",3,'#dbe9ef')
    # curls that the skaters left behind
    X,Y=w.p(330,330);b+=D_(f"M{X-60} {Y+6}q30 -26 62 -4q20 18 -10 24q-26 2 -14 -14q20 -18 60 2",1.5,'#f3f7fa')
    w.bg.append(b);S.water=lake
    # ----- hole with a lodger
    hx,hy=300,520;X,Y=w.p(hx,hy);w.bg.append(dot(X,Y,54,'#e6f0f4',K,2,28)+dot(X,Y+3,45,'#5f7f95',K,1.8,22))
    mo=lake_monster()
    S.put(hx,hy,mo,80,30,shadow=0)
    # ----- igloo
    ix,iy=616,92;ig=O("M-104 0Q-108 -98 0 -108Q108 -98 104 0Q92 44 0 46Q-92 44 -104 0Z",SN,2.3)+D_("M-101 -26Q0 18 101 -26M-90 -56Q0 -22 90 -56M-64 -86Q0 -66 64 -86",1.5,'#8e96b0')+D_(''.join(f"M{x} {y}l{dx} {dy}" for x,y,dx,dy in((-70,-14,-4,30),(-30,-4,-1,32),(20,-4,1,34),(70,-14,5,30),(-60,-42,-6,28),(-14,-32,-1,30),(34,-34,3,30),(-34,-72,-6,30),(8,-68,1,34),(46,-76,8,28),(-10,-107,-2,34),(26,-104,6,30))),1.5,'#8e96b0')
    dr=O("M-84 50V8Q-82 -34 -46 -36Q-8 -34 -6 10V56Q-44 72 -84 50Z",'#e3e7f0',2.2)+O("M-72 48V12Q-70 -20 -46 -22Q-20 -20 -18 12V52Q-44 62 -72 48Z",'#565c78',1.9)+C(-44,18,42,'url(#glow)','none',0)+''.join(dot(x,y,4.4,'#f0dfa6',K,1)+dot(x+.8,y,1.8,K) for x,y in((-54,6),(-41,6)))+D_("M-82 8L-72 12M-78 -20L-66 -8M-46 -36V-22M-13 -18L-24 -8M-6 10L-18 14",1.3,'#8e96b0')
    S.put(ix,iy,ig+dr+D_("M60 -90V-122",2.4)+O("M60 -122L92 -114L60 -104Z",'#a5606a',1.7)+D_("M66 -114l5 3l-3 4",1.1),150,86)
    # ----- three snowmen
    hatt=O("M-19 -95H19V-100H-19ZM-12 -100V-120H12V-100Z",'#5b5965',1.7)+D_("M-12 -103H12",3,'#a5606a')
    scf=lambda c:O("M-15 -74Q0 -66 15 -74L16 -68Q0 -59 -16 -68Z",c,1.6)+O("M8 -68l4 20l8 -2l-4 -20Z",c,1.5)
    S.put(120,520,G(snowman(hatt+scf('#7a88a3')),0,0,1.55),215,34)
    S.put(76,600,snowman(scf('#a5707a')+G(muffs('#c2a262'),0,10,.86),1),140,24)
    S.put(180,602,snowman(scf('#8fa088')+O("M-14 -96Q0 -104 14 -96L20 -92Q0 -100 -20 -92Z",'#8f7a9b',1.6)+G(raven(0,0,.8),0,-96)+D_("M-6 -77q6 -4 12 0",1.6),0),140,24)
    S.put(119,499,'<clipPath id="duck1"><path d="M-80 -220H80V-6H-80Z"/></clipPath><g clip-path="url(#duck1)">'+tag('willow',G(WIL('walk'),0,28))+'</g>',150,12)
    # a small thief has the nose
    S.put(296,752,tag('nose',O("M-10 0Q-14 -14 0 -16Q14 -14 10 0Q0 4 -10 0Z",'#d9d3dc',1.6)+dot(-13,-3,3,SN,K,1.2)+O("M-5 -20Q-9 -38 -3 -38Q1 -36 -1 -22ZM4 -20Q8 -38 2 -38Q-1 -36 1 -22Z",'#d9d3dc',1.4)+dot(2,-18,8,'#d9d3dc',K,1.6)+dot(0,-20,1.4,K)+dot(6,-20,1.4,K)+O("M8 -17L30 -13L9 -11Z",'#cf9468',1.5)+D_("M-20 -6h-10M-20 -13h-13",1.5)),50,10,1.12)
    # ----- old willow tree with a small light in its hollow
    X,Y=118,150;tw=old_willow()
    dn=''
    for x,y,l in((-82,-136,70),(-66,-140,96),(-48,-146,60),(-38,-208,70),(-26,-196,44),(54,-204,74),(40,-198,50),(84,-132,66),(68,-134,92),(50,-136,56),(4,-168,40)):dn+=D_(f"M{x} {y}Q{x-7} {y+l*.5:.0f} {x} {y+l}",1.7,'#7a7180')+''.join(dot(x-3+(q%2)*5,y+l*(.25+.25*q),2.6,'#e6eaf2',K,.8) for q in range(4))
    ho=tag('light',O("M-14 -40Q-18 -78 3 -80Q24 -78 20 -40Q3 -30 -14 -40Z",'#4a4458',2)+C(3,-52,40,'url(#glow)','none',0)+G(cd(1),3,-42)+D_("M-9 -44q4 4 6 1M12 -44q3 3 6 0",1.2,'#8d8390'))
    S.put(X,Y,tw+dn+ho+O("M-60 -146Q-40 -160 -16 -150Q-30 -146 -58 -140ZM28 -152Q50 -160 72 -144Q50 -146 30 -146Z",SN,1.3),250,24)
    # ----- winter trees
    for x,y,h,c in((290,56,200,'#6b7f82'),(370,40,160,'#74888a'),(450,62,220,'#6b7a80'),(40,300,190,'#74868a'),(56,382,150,'#7d8f92'),(520,44,150,'#7d9092'),(734,330,130,'#748a8c')):S.put(x,y,fir(h,c,1),h+20,13)
    X,Y=720,420;lt=O("M-5 2V-150H5V2Q0 6 -5 2Z",'#6f7480',1.9)+C(0,-168,60,'url(#glow)','none',0)+O("M-12 -152L-15 -178H15L12 -152Z",'#f3e3b4',1.9)+O("M-18 -178Q0 -198 18 -178Z",SN,1.8);S.put(X,Y,lt+G(cold('climb',0,view='b',arm='up',tx=.3,nosh=1),0,-34),220,11)
    # ----- on the ice
    sk=lambda g:g
    KK('dance',400,268,1,arm='up',walk=1,mood='joy',mouth='grin',tx=.5,ty=-.3);KK('puffs',510,420,2,arm='up',mood='joy',mouth='grin',tx=-.5,ty=0)
    S.put(404,430,G(cold('spike',0,arm='up',mood='shock',mouth='o',tx=.2,ty=-.6,nosh=1),0,-6,1,1,-62)+D_("M-70 6l-10 5M-76 -8h-12M20 10l8 6",1.7),110,18)
    KK('isolde',250,330,4,arm='cheer',mood='joy',mouth='smile',tx=.3,ty=.1,ex='',of='gown',c=('#c3cde0','#a7b2cc','#8d9dc0'))
    KK('barty',586,318,5,arm='up',mood='shock',mouth='fang',tx=-.4,ty=.7,ex='')
    None
    x,y=420,520;sl=sledge()
    S.put(x,y,sl+G(cold('yawn',2,mood='sleep',mouth='o',arm='sit',nosh=1),34,-8,.95,1,-80)+zzz(-52,-46),80,34);KK('bun',306,410,4,arm='point',walk=1,mood='happy',mouth='grin',tx=.6,ty=0,add='')
    w.fg.append('')
    a0=w.p(356,470);a1=w.p(392,498)
    # fishing: Theo on a bucket
    S.seat(236,540,1,G(cold('theo',5,seat=True,arm='present',tx=.6,ty=.7,ex='',mood='bored',mouth='flat',nosh=1)+L("M20 -30L64 -78",K,4)+L("M20 -30L64 -78",W1,2)+D_("M64 -78Q72 -40 70 6",1.2),0,-10))
    S.bits_([(250,586,O("M-10 0L-12 -18H12L10 0Q0 5 -10 0Z",'#b9bcc4',1.6)+dot(0,-18,12,'#7f94a5',K,1.5,4.500)+D_("M-12 -18Q0 -36 12 -18",1.4)+O("M-6 -18Q-2 -28 4 -20L8 -26L9 -16Z",'#8fa7a0',1.2))])
    S.put(562,476,tag('penguin',penguin(P("M-9 -27Q2 -22 13 -27L12 -22Q2 -17 -9 -22Z",'#c2a262',K,1.3)+O("M9 -23l8 13l-7 2Z",'#c2a262',1.2)+G(bobble('#a5606a','#efe6d8'),2,17,.52)))+D_("M-24 2Q0 12 26 2",1.4,'#f3f7fa'),56,12,1.12)
    # ----- legs in the snow, snowball war
    USED.append('legs');S.put(92,352,O("M-40 6Q-34 -16 -8 -20Q26 -20 40 4Q10 16 -40 6Z",SN,1.9)+G(TIGHTS(),0,-12,1.05)+O("M-22 2Q-14 -14 4 -12Q22 -12 26 4Q4 12 -22 2Z",SN,1.6),80,24)
    x,y=560,666;S.cbox(x,y,110,24,34);sw=w.box(x,y,0,110,24,30,SN,'#d3d9e6','#c3cadb')+w.fa(x,y+24,0,D_("M0 -15H110M20 0V-15M56 0V-15M90 0V-15M38 -15V-30M74 -15V-30",1.2,'#8e96b0'));w.add(x,x+110,y,y+24,sw,40,2)
    sb=lambda x_,y_:dot(x_,y_,7,SN,K,1.6);KK('gus',596,640,3,arm='cheer',mood='joy',mouth='fang',tx=.6,ty=-.2,add=sb(-27,-93));KK('snow',664,630,4,arm='up',mood='happy',mouth='tongue',tx=.5,ty=-.1,add=sb(27,-93))
    KK('bowl',744,650,2,arm='up',mood='shock',mouth='o',tx=-.6,ty=-.3,add=G(dot(0,0,11,SN,K,1.6,9)+D_("M-14 -6l-5 -3M-13 6l-6 3M13 -7l5 -3",1.6),-16,-92));S.bits_([(690,664,sb(0,-4)),(706,676,sb(0,-3)+sb(11,1)),(740,560,sb(0,-3))])
    # ----- shore people
    KK('nova',330,176,5,arm='show',ex='',mouth='o',tx=.3,ty=-.9,mood='happy',add='');KK('hood',430,146,0,arm='up',mood='happy',mouth='tongue',tx=.2,ty=-.9)
    KK('locs',250,150,1,view='b',tx=-.4,arm='down');KK('bob',210,196,2,view='b',tx=-.5,arm='wave')
    KK('otis',676,232,3,arm='cam',tx=-.7,ty=.2);KK('pony',540,176,4,arm='wave',tx=.6,ty=-.3,mood='joy',mouth='grin')
    KK('moss',270,712,0,arm='present',mood='happy',mouth='smile',tx=-.4,ty=.7,ex='',add=G(O("M-10 0L-7 12H7L10 0Z",'#b08e6f',1.5)+O("M-2 0Q-6 -10 0 -20Q6 -10 2 0Z",'#8fa088',1.4)+flw(0,-20,5,'#d9b9c4'),32,-60))
    KK('juniper',470,716,2,arm='hip',mood='sly',mouth='smirk',tx=.6,ty=.1);KK('ines',400,716,5,arm='hip',tx=-.5,ty=.8,mood='sly',mouth='tongue')
    KK('cloud',46,694,3,arm='up',mood='happy',mouth='tongue',tx=-.1,ty=-.95);KK('pippa',150,726,1,arm='nose',mood='sleep',mouth='o',tx=.6,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((32,-78,6),(44,-70,4),(46,-86,4))))
    # teacher with the cocoa
    x,y=70,440
    T=stu(dict(of='coat',c=('#7a6f8c','#c2a262',''),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='present',tx=.4,ty=.3,lash=1,fx=['cat'],lg='trouser',lc='#5b5965',ex=witchhat('#7a6f8c','#e8dfb9')))
    S.put(700,506,T,180,14,1.1);x,y=716,540
    None
    S.solid(716,556-28,48,40,32,'#c9b79f','#b3a088','#9f8c76',[(16,16,pot('#a5606a',14,16)+dot(-3,-30,5,'#e6eaf2','none',0)+dot(3,-40,6,'#e6eaf2','none',0)),(36,14,O("M-6 0V-10H6V0Q0 3 -6 0Z",'#a9c0c9',1.4)+dot(0,-10,6,'#8b6f5e',K,1.2,2)),(30,32,O("M-6 0V-10H6V0Q0 3 -6 0Z",'#efe4d0',1.4)+dot(0,-10,6,'#8b6f5e',K,1.2,2))],hh=50)
    # guitarist by a small fire
    S.put(540,722,cold_g(),150,13)
    # ----- owl with earmuffs, lost mitten, sledge, ice gifts
    S.put(752,236,tag('owl',G(O("M-18 0Q-16 -12 0 -13Q17 -12 19 0Q0 6 -18 0Z",SN,1.6)+G(ow(0),0,-8)+D_("M-15 -30Q-15 -52 0 -52Q15 -52 15 -30",4.6)+D_("M-15 -30Q-15 -52 0 -52Q15 -52 15 -30",2,'#a5606a')+dot(-15,-30,5,'#a5606a',K,1.5)+dot(15,-30,5,'#a5606a',K,1.5),0,0,.95)),56,13)
    S.put(210,746,tag('mitten',G(O("M-8 6L-9 -8Q-9 -18 0 -18Q9 -18 9 -8L8 -2Q14 -8 16 -4Q16 2 8 6Z",'#a5606a',1.7)+O("M-10 4H10V11H-10Z",'#efe6d8',1.5)+heart(0,-7,.6).replace('#111','#efe6d8'),0,-4,1,1,24)),34,9)
    S.bits_([(520,120,G(cat_loaf('#7f7b88','#5f5c69'),0,0)),(110,250,G(mon(1),0,0)),(740,740,G(ow(1),0,0)),(640,742,G(bits(1),0,0)),(44,760,G(pk(1),0,0)),(380,756,G(bits(9),0,0)),(170,240,G(mon(2),0,0)),(756,160,G(pk(3),0,0)),(300,280,G(pap(6),0,0)),(530,570,G(bits(10),0,0)),(380,590,G(mon(3),0,0)),(130,410,G(cat_walk(),0,0)),(700,300,G(bits(3),0,0))])
    f=''.join(dot(r.uniform(20,1380),r.uniform(30,1300),r.choice([1.8,2.4,3.2]),'#f6f7fb','none',0).replace('/>',' opacity=".8"/>') for _ in range(150))
    f+=G(cloud('#8c8ba1'),110,1200)+G(cloud2('#7b7a92',2),1270,1200,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),1180,120,.9)+G(tint(bat2(),'#484659'),1080,250)+G(ow(2)+G(O("M-3 -2l6 0l1 12l-8 0Z",'#a5606a',1.2),10,-4),1260,330)
    w.fg.append(f);crew();return S.finish('frozen')
def cold_g():
    return guitarist(tx=.3,ty=0,hat=headfit('locs',bobble('#a5606a','#efe6d8'),dict(tx=.3)))
