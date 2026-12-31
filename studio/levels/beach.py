from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,73,58);w,r=S.w,S.r
    ba=lambda n,**k:kid(n,**bath(n,**k))
    def KK(n,x,y,add='',pre='',**k):S.put(x,y,pre+ba(n,**k)+add,150,13)
    S.land('#e2d2b2',('#c4ad8b','#ab9678'),blobs=['#d9c7a4','#eadcc0','#cfbb97'],tuft='#a59c78',lip='#d9c9a6',rock='#a59a8c',moon=(330,140,72),ntuft=26,
        side=[(500,G(starfish(),0,40)),(700,G(bt3(3),0,46))],side2=[(110,G(starfish(),0,44,.9)),(330,G(bits(4),0,36)),(560,G(skull3(),0,46,1,1,14))],hang=[(4,D_('M0 -6Q-8 10 0 24T-2 52',2.4,'#7f9470')),(9,D_("M0 -8V26",1.2)+G(crab(),0,44)),(12,lantern(0,44)+D_("M0 -8V28",1.4))])
    # ----- the sea takes the left half of the front
    co=[(2,430),(80,452),(160,436),(240,476),(320,500),(400,560),(440,640),(452,768)];sea=Polygon([*co,(2,768)]);coast=Polygon(sea.buffer(1)).buffer(16).buffer(-8);sea=coast.intersection(sbox(2,2,768,768));sp=S.proj(sea).simplify(.8);WT='#8fb8c2'
    b=P(geo(S.proj(coast.buffer(26).intersection(sbox(2,2,768,768))).simplify(1)),'#cbb794','none',0,'data-f="1" opacity=".8"')+P(geo(S.proj(coast.buffer(9).intersection(sbox(2,2,768,768))).simplify(1)),'#f0f1ee',K,1.4,'data-f="1"')+P(geo(sp),WT,K,1.7,'data-f="1"')+P(geo(S.proj(Polygon([(2,560),(120,560),(230,600),(300,680),(312,768),(2,768)]).buffer(6).intersection(sea)).simplify(1)),'#769fae','none',0,'data-f="1" opacity=".7"')
    for _ in range(70):
        x,y=r.uniform(12,430),r.uniform(450,756)
        if sea.contains(Point(x,y).buffer(20)):X,Y=w.p(x,y);q=r.uniform(8,20);b+=D_(f"M{X-q:.0f} {Y:.0f}q{q/2:.0f} -6 {q:.0f} 0t{q:.0f} 0",1.6,r.choice(['#d8e8ea','#d8e8ea','#6d95a4']))
    b+=w.fa(0,D,0,P("M0 0H452V44"+''.join(f"Q{452-i*30-15} {52 if i%2 else 38} {452-i*30-30} 44" for i in range(15))+"L0 44Z",'#769fae',K,1.7,'data-f="1"')+D_("M20 16q8 -6 16 0t16 0M120 26q8 -6 16 0t16 0M250 14q8 -6 16 0t16 0M350 28q8 -6 16 0t16 0",1.6,'#a9ccd4')+tag('deepfish',G(O("M-16 0Q-10 -9 2 -9Q12 -8 16 -2L24 -8V8L16 3Q10 9 0 9Q-12 8 -16 0Z",'#cf9468',1.6)+dot(-8,-2,3,W,K,1.1)+dot(-8,-2,1.2,K)+O("M-13 -8Q-6 -20 6 -9Z",'#5b5965',1.4),190,24)))
    w.bg.append(b);S.water=sea
    def sw(x,y,cut,g,h=110,sc=1):S.put(x,y,G(cutw(g,cut,24,'#e6f1f2'),0,cut),h,12,sc,shadow=0)
    # ----- in the water
    fin=O("M-15 -86Q-14 -112 14 -124Q8 -104 17 -86Q0 -92 -15 -86Z",'#a9b0bd',2)+D_("M-8 -92Q-6 -104 4 -112",1.3)
    sw(120,560,54,tag('shark',ba('snow',nosh=1,arm='low',mood='sly',mouth='smirk',tx=.6,ty=0)+G(fin,0,-16,1)))
    sw(250,560,50,ba('bun',nosh=1,arm='up',mood='shock',mouth='o',tx=-.6,ty=0));sw(210,650,56,ba('hood',nosh=1,arm='up',mood='shock',mouth='wobble',tx=-.5,ty=-.2))
    a=ringf('#a5606a','#efe8dc',0);S.put(360,650,G(a,0,-2,1.3)+G(cutw(ba('bowl',arm='rail',nosh=1,mood='bored',mouth='flat',tx=.4,ty=-.2),42,1,'#e6f1f2'),0,40)+G(ringf('#a5606a','#efe8dc'),0,-2,1.3),120,16,shadow=0)
    S.put(70,690,G(lake_monster(),0,0,1)+G(ringf('#c2a262','#efe8dc'),0,-4,1.5),100,28,shadow=0)
    # a surfer who fell asleep
    bd=lambda c,c2:O("M-62 -4Q-40 -16 10 -14Q56 -12 66 -2Q50 8 0 8Q-46 8 -62 -4Z",c,2)+D_("M-50 -3Q0 -7 58 -2",2.4,c2)
    S.put(330,720,bd('#c2a262','#a5606a')+G(ba('yawn',mood='sleep',mouth='o',arm='sit',nosh=1),46,2,.95,1,-86)+zzz(-54,-40),60,30,shadow=0)
    S.put(36,530,G(tag('bottle',bottle_msg()),0,2,1.2),24,10,shadow=0);S.put(160,730,duck(),40,10,1.2,shadow=0)
    # ----- striped wind break: who would look for stripes behind stripes
    x,y=560,120;n=9;wd_=196;S.cbox(x,y,wd_,4,70)
    S.put(x+112,y-13,G(only_top(tag('willow',WIL('crouch'))),0,48),80,8,shadow=0)
    wb=''.join(P(f"M{i*wd_/n:.1f} 0V-62Q{(i+.5)*wd_/n:.1f} -57 {(i+1)*wd_/n:.1f} -62V0Q{(i+.5)*wd_/n:.1f} 4 {i*wd_/n:.1f} 0Z",'#5b5965' if i%2 else '#f3eee5',K,1.5,'data-f="1"') for i in range(n));po=''.join(L(f"M{q} 6V-74",K,6)+L(f"M{q} 6V-74",W1,3) for q in(0,wd_/3,2*wd_/3,wd_))
    w.add(x,x+wd_,y,y+6,w.fa(x,y+5,0,wb+po),80,1)
    # ----- palms, parasols, chairs
    S.put(80,90,palm(230),260,14);S.put(190,60,palm(180,'#94816a',-1),210,13);S.put(60,230,palm(170,'#86705c',1),200,13);S.put(736,60,palm(200,'#8d7560',-1),230,13)
    towel=lambda c,c2,ex='':P("M-52 -6L10 -40L56 -12L-6 24Z",c,K,1.8)+P("M-38 -14L24 -46L30 -42L-32 -10ZM-20 -2L42 -34L48 -30L-14 2Z",c2,'none',0)*0+D_("M-40 -8L20 -40M-24 2L38 -30M-12 12L50 -20",3.4,c2)+P("M-52 -6L10 -40L56 -12L-6 24Z",'none',K,1.8)+ex
    S.put(470,300,towel('#8f7a9b','#c9b9d6'),30,30);S.put(300,300,towel('#a5707a','#e6c9c4'),30,30);S.put(640,470,towel('#7f9470','#c9d3b4'),30,30);S.put(150,330,towel('#7a88a3','#c3cde0'),30,30)
    S.put(440,262,parasol('#a5606a','#f0e6d6',140,62,-6),160,10);S.put(262,262,parasol('#7a88a3','#efe8dc',132,58,5),150,10);S.put(664,420,parasol('#c2a262','#f3ece0',128,56,-4),150,10)
    # Barty: three umbrellas are never enough, not even at night
    bx,by=470,312;S.put(bx,by,G(ba('barty',arm='cross',mood='sleep',mouth='fang',nosh=1,ex=''),52,-2,.95,1,-62)+G(carrot(0,0,40),-20,-30,1.3),70,16);w.fg.append('')
    S.put(300,316,ba('juniper',seat=True,arm='sit',mood='calm',mouth='smile',tx=.4,ty=-.5,fx=['shades']) if 0 else G(ba('juniper',seat=True,arm='sit',mood='calm',mouth='smile',tx=.4,ty=-.5),0,14),110,13)
    # ----- mermaid gets a tan from the moon
    S.put(640,484,G(tag('mermaid',G(mermaid(),52,6,.8,1,-62)),0,-6),110,15)
    # ----- buried up to the neck
    hd='<clipPath id="bur1"><path d="M-50 -140H50V-62Q0 -56 -50 -62Z"/></clipPath><g clip-path="url(#bur1)">'+ba('spike',nosh=1,mood='bored',mouth='flat',tx=-.4,ty=-.2)+'</g>'
    S.put(330,410,tag('buried',O("M-54 6Q-46 -20 0 -24Q46 -20 54 6Q0 22 -54 6Z",'#d3c09b',1.9)+G(hd,0,44)+O("M-26 -14Q0 -24 26 -14Q30 0 0 2Q-30 0 -26 -14Z",'#dccba8',1.6)+D_("M-34 0q6 -4 12 0M18 4q6 -4 12 0",1.3,'#a59472')),70,26);S.put(386,420,G(crab(),0,0),30,10)
    KK('cloud',290,392,arm='present',mood='joy',mouth='grin',tx=.6,ty=.4,add=O("M20 -52H38L35 -36H23Z",'#a5606a',1.6)+D_("M21 -52Q29 -66 37 -52",1.6))
    # ----- the castle, and its owner
    tw=lambda x_,h_,q=13:O(f"M{x_-q} 6V{-h_}h6v6h5v-6h{2*q-22}v6h5v-6h6V6Q{x_} 14 {x_-q} 6Z",'#d3bd94',1.9)+D_(f"M{x_-q+3} {-h_+14}h{2*q-6}",1.2)+O(f"M{x_-3} {-h_+34}v-7q3 -5 6 0v7Z",'#8d7a5f',1.2)
    cs=O("M-66 10V-34H66V10Q0 28 -66 10Z",'#d9c59d',2)+D_("M-60 -24h20M-30 -16h22M14 -22h24M-54 -6h18M24 -4h26",1.2)+tw(0,92,17)+tw(-62,58)+tw(62,62)+O("M-14 14V-14Q0 -30 14 -14V14Q0 18 -14 14Z",'#8d7a5f',1.8)+D_("M0 -92V-116",2)+O("M0 -116L20 -109L0 -102Z",'#a5606a',1.5)
    S.put(520,520,cs+tag('king',G(O("M-8 0Q-11 -16 0 -17Q11 -16 8 0Z",'#b9b4be',1.6)+dot(-7,-20,5,'#b9b4be',K,1.4)+dot(7,-20,5,'#b9b4be',K,1.4)+dot(0,-16,8,'#b9b4be',K,1.5,7)+dot(-3,-17,1.3,K)+dot(3,-17,1.3,K)+dot(0,-12.5,1.6,'#d9a0a8')+O("M-6 -22L-7 -31L-2 -26L0 -32L2 -26L7 -31L6 -22Z",'#c2a262',1.3),0,12,1.05)),130,42)
    KK('puffs',474,592,arm='present',mood='happy',mouth='smile',tx=.7,ty=.2);KK('pony',745,330,arm='hip',mood='bored',mouth='flat',tx=.6,ty=.5)
    # ----- ice cream hut
    x,y=300,40;S.cbox(x,y,130,64,120);g=w.box(x,y,0,130,64,46,'#e6d9c4','#c99a9c','#ab7f86')+w.box(x,y,46,130,10,66,'#8f7a86','#7a6a78','#6f6070')+''.join(w.box(x+u,y+v,46,5,5,66,W1,W2,W3) for u,v in((0,59),(125,59)))
    ms=dict(of='smock',c=('#efe8dc','','#a5606a'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='show',tx=.2,ty=.2,lash=1,seat=True,ex=witchhat('#7a6f8c','#e8dfb9'))
    a,c=w.p(x+62,y+36,20);g+=G(stu(ms),a,c);g+=w.box(x-4,y+52,44,138,18,6,'#f0e6d6',W1,W2)
    ice=lambda c1,c2='':O("M-5 -12L0 4L5 -12Z",'#c9a06a',1.4)+dot(0,-15,6.4,c1,K,1.4)+(dot(0,-23,5.4,c2,K,1.4) if c2 else '')
    for u,q in((14,ice('#d9b9c4','#b9c9a9')),(110,ice('#efe4c8','#8b6f5e'))):a,c=w.p(x+u,y+62,54);g+=G(q,a,c)
    g+=w.fa(x,y+64,0,G(O("M-16 0h32v-30h-32Z",'#efe4cf',1.4)+G(ice('#a5606a'),0,-6,1),64,-8))
    ro=''
    for i in range(6):ro+=w.poly([(x-10+i*25,y+78,104),(x-10+(i+1)*25,y+78,104),(x-10+(i+1)*25,y-6,136),(x-10+i*25,y-6,136)],'#a5606a' if i%2 else '#f0e6d6',K,1.5)+''.join([P("M%.0f %.0fQ%.0f %.0f %.0f %.0fZ"%(*w.p(x-10+i*25,y+78,104),*w.p(x+2+i*25,y+78,88),*w.p(x+15+i*25,y+78,104)),'#a5606a' if i%2 else '#f0e6d6',K,1.4)])
    w.add(x-4,x+134,y-4,y+72,g+ro,200,2)
    KK('locs',340,150,view='b',tx=.3,arm='point');KK('gus',300,166,arm='up',mood='joy',mouth='grin',tx=.4,ty=-.7)
    KK('moss',420,170,arm='present',mood='sad',mouth='wobble',tx=.6,ty=-.7,ex='',add=O("M24 -48L29 -30L34 -48Z",'#c9a06a',1.4))
    a,c=w.p(470,200);S.put(440,222,G(tag('thief',G(gull(),0,0,1.25)+G(ice('#d9b9c4','#b9c9a9'),42,-26,1,1,70))),50,12);a_=0
    # ----- volleyball over somebody's washing line of a net
    p1,p2=w.p(560,250),w.p(700,250);nt=L(f"M{p1[0]} {p1[1]}V{p1[1]-112}M{p2[0]} {p2[1]}V{p2[1]-112}",K,6)+L(f"M{p1[0]} {p1[1]}V{p1[1]-112}M{p2[0]} {p2[1]}V{p2[1]-112}",W1,3)
    nt+=D_(''.join(f"M{p1[0]} {p1[1]-70-i*8:.0f}L{p2[0]} {p2[1]-70-i*8:.0f}" for i in range(6))+''.join(f"M{p1[0]+(p2[0]-p1[0])*i/16:.0f} {p1[1]-70+(p2[1]-p1[1])*i/16:.0f}v-40" for i in range(1,16)),1,'#f0ece4')+D_(f"M{p1[0]} {p1[1]-111}L{p2[0]} {p2[1]-111}",3,'#f0ece4');w.add(556,704,248,252,nt,120,0)
    KK('dance',600,208,arm='up',mood='joy',mouth='grin',tx=-.2,ty=-.9);KK('bob',640,300,view='b',arm='up',tx=.2);KK('climb',690,212,arm='reach',mood='shock',mouth='o',tx=-.4,ty=-.8)
    X,Y=w.p(640,250);w.fg.append(G(pk(0),X-6,Y-150,.9)+D_(f"M{X-30} {Y-140}q-8 6 -10 14M{X-22} {Y-132}q-6 6 -6 12",1.6))
    # ----- lifeguard: sleeps on the job
    x,y=560,360
    KK('otis',120,392,arm='cam',tx=.6,ty=.1);KK('nova',160,170,mouth='o',tx=.5,ty=-.9,mood='happy',arm='point')
    S.put(120,350,G(ba('theo',seat=True,arm='read',bookc='#7e9181',tx=.3,ty=.6,ex=''),0,14),110,13);S.put(204,360,G(raven(0,0,1.1),0,0)+D_("M4 -20h7M13 -20h5",3.6,K),40,10)
    KK('pippa',700,440,arm='nose',mood='sleep',mouth='o',tx=.5,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((32,-78,6),(44,-70,4),(46,-86,4),(57,-78,3))))
    KK('ines',550,660,arm='hip',tx=.5,ty=.8,mood='sly',mouth='tongue');S.put(572,728,D_("M0 0",1)+G(P("M-58 0Q-50 -30 0 -32Q50 -30 58 0Q50 28 0 30Q-50 28 -58 0Z",'none','#a08c68',2.6)+D_("M-24 -8q6 -8 14 0M10 -8q6 -8 14 0M-24 10Q0 -2 24 10M-12 6v5M0 4v5M12 6v5",2.6,'#a08c68'),0,-4,.8),20,30)
    S.put(690,690,guitarist(tx=-.4,ty=.2),150,13)
    # treasure hunter: beeps at everything
    KK('isolde',700,340,tx=-.5,ty=.3,arm='rail',mood='happy',mouth='smile',ex='')
    S.solid(700,585,34,50,30,'#c9a884','#a08672','#8b7462',[(17,25,G(bt3(8),0,0)+G(bt3(1),0,14))],hh=50)
    USED.append('legs');S.put(480,700,O("M-34 6Q-28 -14 0 -18Q28 -14 34 6Q0 18 -34 6Z",'#d3c09b',1.8)+G(tag('legs2',TIGHTS()),0,-10,1.1)+O("M-20 2Q0 -14 20 2Q0 10 -20 2Z",'#dccba8',1.4),80,20)
    S.put(410,356,fire(.8),80,16) if 0 else None
    S.put(214,410,G(stone_lion(),0,0,.8),100,18);S.put(110,250,boulder(40,34),50,24);S.put(742,705,boulder(34,30,'#b3a79c'),40,18)
    S.put(740,250,G(O("M-14 0V-120Q0 -146 14 -120V0Q0 6 -14 0Z",'#7a88a3',2)+D_("M0 -128V0",2.4,'#efe8dc')+star(0,-90,8,'#efe8dc'),0,0,1,1,8),150,10)
    S.bits_([(400,220,G(ball_(),0,0)),(540,420,G(starfish(),0,0,1)),(690,750,G(ow(1),0,0)),(240,220,G(bits(10),0,0)),(560,740,G(bt3(3),0,0)),(640,620,G(bits(1),0,0)),(370,250,G(pap(6),0,0)),(40,340,G(mon(2),0,0)),(570,480,G(bits(7),0,0)),(160,250,G(bt3(14),0,0)),(500,400,G(bits(9),0,0)),(700,620,G(bits(11),0,0)),(420,90+40,G(bits(0),0,0)),(230,130,G(fr(3),0,0)),(530,60,G(bk(3),0,0)),(740,560+30,G(starfish(),0,0,.8)),(470,640,G(bits(6),0,0)),(600,740,G(mon(1),0,0)),(520,230,G(bits(12),0,0)),(660,760,G(hedgehog(),0,0)),(250,440,G(starfish(),0,0,.9)),(420,470,G(crab(),0,0,.9))])
    f=G(cloud('#8c8ba1'),110,1190,.9)+G(cloud2('#7b7a92',1),1270,1220,1.1)+G(cloud2('#7b7a92',2),330,1310,.9)+G(cloud2('#74748c',0),90,330,.9)+G(cloud2('#74748c',1),1290,250,1)+G(tint(bat2(),'#484659'),560,120)+G(gull(),1090,170,1.1)+D_("M900 130q14 -14 24 0q10 -14 24 0M960 170q10 -10 18 0q8 -10 18 0",2.4,'#d9d5e0')
    w.fg.append(string_lights((420,300),(1010,330),14,40,['#e8cf86','#d9a0a0','#a9c9b4']) if 0 else '');w.fg.append(f);crew();return S.finish('beach')
def ball_():return dot(0,-14,14,'#efe8dc',K,1.8)+P("M-2 -28Q-12 -14 -2 0Q-14 -2 -14 -14Q-13 -26 -2 -28Z",'#a5606a',K,1.3)+P("M2 -28Q12 -14 2 0Q14 -2 14 -14Q13 -26 2 -28Z",'#7a88a3',K,1.3)
