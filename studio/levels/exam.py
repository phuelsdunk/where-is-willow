from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,83);w,r=S.w,S.r
    S.room(tiles('#d9cfc2','#a59488','#7a6a62',crack=((90,700),(640,60),(740,520))),'#9fa79a','#b9bba9',edge=('#a79d9c','#928890'),rock='#a09a9a',beam=(W1,W2,W3),lip='#e8e0d2',moon=(150,150,54),hang=[(4,D_('M0 -6Q-8 10 0 24T-2 52',2)),(8,G(pap(1),0,30)+D_("M0 -8V22",1.2)),(12,lantern(0,40)+D_("M0 -8V24",1.4))])
    # ----- a big clock, a banner, windows, a board
    ck=C(0,0,34,'#8b7868',K,2.2)+C(0,0,29,'#f3ece0',K,1.8)+D_(''.join(f"M{25*math.sin(i*math.pi/6):.1f} {-25*math.cos(i*math.pi/6):.1f}L{21*math.sin(i*math.pi/6):.1f} {-21*math.cos(i*math.pi/6):.1f}" for i in range(12)),2)+D_("M0 0L-9 -13M0 0L3 -21",3)+dot(0,0,3,'#a5606a',K,1.2)
    w.bg.append(w.fa(388,0,210,ck))
    bn=lambda u,wd_,t:slab(0,-54,wd_,0,4,'#5f7466',t,side='#8b7868',top='#b59a78',sh=1)
    w.bg.append(w.fa(470,0,192,bn(0,210,D_("M20 -36h30M58 -36h50M116 -36h34M20 -18h46M74 -18h26M108 -18h60",4,'#eef0e6')+D_("M172 -40l10 10M182 -40l-10 10",3,'#e6b9b4'))))
    A_="M0 -140V-216Q30 -258 60 -216V-140Z"
    for u in(60,160):
        w.bg.append(w.fa(u+200,0,0,'') if 0 else w.fm(0,u+470,40,P("M-7 -136V-218Q30 -268 67 -218V-136Z",'#cfc6b6',K,2,'data-f="1"')+recess(A_,'#8d7565',P("M-20 -120V-280H100V-120Z",'url(#night)','none',0,'data-f="1"')+star(16,-216,5,'#efe6cf')+star(42,-196,4,'#efe6cf')+L("M30 -130V-250M0 -178H60",K,5)+L("M30 -130V-250M0 -178H60",'#efe8dc',2.6))) if u==60 else '')
    S.shadeup()
    # ----- shelves along both walls, full of things that should not be there
    e2=lambda n:''.join(dot(x,-12,4,'#f0dfa6',K,1)+dot(x+1,-12,1.6,K) for x in(-5,6))
    A1=Case(S,'a',34,2,330,186,4,26);w.bg.append(A1.draw({(0,0):[(46,44,G(mon(2),0,0))],(1,0):[(44,34,G(fr(0),0,0,.85))],(2,0):[(50,34,G(ow(0),0,0,.8))],(0,1):[(130,40,G(bt3(6),-10,0,.9)+G(bt3(1),12,0,.9))],(1,1):[(150,30,G(skull3(),0,0,.9))],(2,1):[(134,34,G(tag('mouse',mouse_chef()),0,0,.92))],(0,2):[(226,40,G(bt3(13),0,0,.95))],(1,2):[(240,40,G(e2(0),0,0))],(3,2):[(216,30,G(bt3(18),0,0,.9))],(0,3):[(300,30,G(bt3(15),0,0,.9))],(2,3):[(296,34,G(cd(6),0,0,.9))],(3,1):[(140,34,G(bt3(17),0,0,.9))]},82,[(30,14,G(bt3(2),0,0)),(74,14,G(school_globe(),0,0,.8)),(130,14,G(cat_loaf('#7f7b88','#5f5c69'),0,0,.9)),(196,14,G(hat_box(),0,0,.8)),(250,14,G(bust(),0,0,.62)),(300,14,G(pk(1),0,0,.95))]))
    B1=Case(S,'b',2,40,390,186,4,26,('#94826f','#81705f','#6f6052'))
    bx,by=2,40
    wl_=G(tag('willow',WIL('crouch')),0,22,.86)
    w.bg.append(B1.draw({(0,0):[(44,36,G(bt3(5),0,0,.95))],(1,0):[(50,34,G(mon(4),0,0,.85))],(2,0):[(46,40,G(bk(2),0,-2,.7))],(0,1):[(140,40,G(cat_curl('#cbbfae'),0,-1,.7))],(3,1):[(136,34,G(bt3(3),-8,0,.8)+G(bt3(0),8,0,.9))],(2,2):[(244,34,G(tag('eye',G(dot(0,-13,11,W,K,1.7)+dot(3,-12,5.4,'#7f9a8a',K,1.3)+dot(4,-12,2.4,K)+D_("M-9 -17l4 2M-9 -9l4 -1",1,'#a5606a')+O("M-9 0Q0 -6 9 0L7 3H-7Z",'#8b7868',1.3),0,0))))],(0,3):[(330,40,G(bt3(10),0,0,.8))],(1,3):[(300,30,G(cd(3),0,0,.8))],(3,3):[(352,34,G(fr(2),0,0,.8))],(0,2):[(238,34,G(bt3(8),0,0,.95))],(1,2):[(240,36,G(book_eyes(),0,0))]},96,[(34,14,G(bk(2),0,-4,.9)),(92,14,G(cage(),0,0,.62)),(150,14,G(bt3(14),0,0)),(210,14,G(V(bk(2),120),0,-4,.9)),(262,14,G(raven(0,0,1),0,0)),(330,14,G(teapot('#a5707a'),0,0,.9))]))
    # ----- the cupboard: not quite shut
    x,y=2,470;cw,dp,ch=96,40,170
    # ----- one desk each, in very straight lines
    names=['pippa','barty','moss','juniper','gus','isolde','otis','nova','theo','ines','puffs','locs','bob','spike','yawn','snow','bun','bowl','pony','hood','cloud','dance']
    ex=[B_('cardigan',('#7f8b78','#c2a262','#8d95a9'),'longwave','#a5674f','#f1e0cf',fx=['freckles']),B_('hoodie',('#a5707a','',''),'curl','#4f4c5c','#8a6c5a',lg='trouser',lc='#66636f'),B_('blazer',('#7a6f8c','#8b8892','#c2a262'),'bob','#5f4d45','#e6cdb6',fx=['round']),B_('toggle',('#7f9470','#8d95a9',''),'messy','#c9a86f','#f1e0cf',lg='trouser',lc='#7c8b99'),B_('smock',('#d9c9b4','','#a5606a'),'bunhi','#5b5965','#ab8a72',hc2='#8f7a9b'),B_('argyle',('#a5606a','#c9b48c','#7f8b78'),'bowl','#6b5d57','#f1e0cf',lg='trouser',lc='#5b5965'),B_('pinafore',('#8f7a9b','','#c2a262'),'puffs','#a5674f','#e6cdb6',hc2='#7a88a3'),B_('hoodie',('#c2a262','',''),'slick','#8b7868','#cfa184',lg='trouser',lc='#7a88a3')]
    P0=dict(arm='desk',tx=0,ty=.85,mood='calm',mouth='flat')
    act=dict(pippa=dict(mood='sleep',mouth='o',arm='nose',tx=.4,ty=0),gus=dict(mood='sleep',mouth='o',ty=.9),yawn=dict(mood='sleep',mouth='o',arm='cheer',tx=-.2,ty=-.3),spike=dict(mood='shock',mouth='wobble',arm='up',ty=.4),bob=dict(mood='happy',mouth='smile'),puffs=dict(arm='wave',ty=-.3,tx=.2,mood='happy',mouth='o'),theo=dict(ex='',mouth='smile'),ines=dict(mouth='tongue',mood='sly'),barty=dict(mouth='fang',mood='bored',arm='chin',ex='',tx=.3,ty=-.4),moss=dict(ex=''),isolde=dict(ex=''),hood=dict(tx=.95,ty=.2,mood='sly',mouth='o'),juniper=dict(tx=-.95,ty=.2,mood='sly',mouth='smirk'),nova=dict(ex='',ty=-.9,tx=.3,mouth='o',arm='desk'),snow=dict(mood='sad',mouth='wobble'),pony=dict(mood='shock',mouth='flat'),dance=dict(mood='joy',mouth='grin',tx=.3,ty=-.2,arm='hip'))
    grid=[(i,j) for j in range(6) for i in range(5)];skip={(2,2)}
    order=names+list(range(7));random.Random(9).shuffle(order);seats=[g_ for g_ in grid if g_ not in skip]
    tops=[pap(0),pap(10),pap(7),pap(3),pap(11),pap(4),pap(9)];ink=[bt3(8),bt3(0),cd(1),bt3(9),G(bits(8),0,0,.8),bt3(16),G(bits(3),0,0,.8),cd(6),bt3(14)]
    note_={}
    for q,(i,j) in enumerate(seats):
        x,y=92+i*132,128+j*108
        if q>=len(order):continue
        n=order[q];k={**P0,**(act.get(n,{}) if isinstance(n,str) else dict(tx=r.choice([-.2,0,.25]),ty=r.choice([.8,.9]),mouth=r.choice(['flat','o','tongue','smile'])))}
        it=[(44,22,G(r.choice(tops),0,0,.85)),(14,14,G(ink[(i*2+j*3)%9],0,0,.72))]
        g=kid(n,seat=True,**k) if isinstance(n,str) else stu({**ex[n],**k,'seat':True})
        if n=='bob':it=[(40,22,tag('cheat',G(book2('#a5606a'),0,-11,.8)+G(mon(3),0,-12,.62)))]
        if n=='spike':it=[(40,20,G(pap(1),0,0,.9)),(58,26,G(pap(1),0,0,.7)),(20,26,G(pap(1),0,0,.8))]
        if n=='ines':it=[(40,22,tag('portrait',G(pap(0),0,0,1.1)+G(dot(0,-3,5,'#efe6d8',K,1,3)+P("M-6 -5L0 -12L4 -5Z",'#7a6f8c',K,1),0,0)))]
        if n=='moss':it=[(40,20,G(snail(0,0,1.1),0,0)+D_("M-12 3h-14",1.4,'#c9d6cc')),(58,28,G(pap(5),0,0,.7))]
        if n=='gus':it=[(40,22,G(pap(5),0,0,.9))]
        S.seat(x+32,y-20,(i+j)%3,G(g,0,-4));S.table(x,y,it,TW=66,TD=38,H=58,tk=None)
    # a desk for somebody who has been writing for a very long time
    x,y=92+2*132,128+2*108;S.seat(x+32,y-20,1,tag('bones',G(skel2("M-8 -61Q-20 -54 -14 -40","M8 -61Q24 -52 16 -38"),0,2)));S.table(x,y,[(34,20,G(pap(7),0,0,1)+G(pap(7),0,-6,.9)+G(pap(7),1,-12,.9)),(56,26,cd(4))],TW=66,TD=38,H=58,tk=None);cb=w.p(x+66,y+38,50);w.fg.append('')
    # ----- the ones who watch
    def T_(of,c,hat,hs='longwave',hc='#cfcac6',sk='#e6cdb6',**k):return stu({**dict(of=of,c=c,hs=hs,hc=hc,sk=sk,mood='bored',mouth='flat',arm='hip',lash=1,lg='trouser',lc='#5b5965',shoe='#4a4753',ex=hat),**k})
    t1=T_('gown',('#7a6f8c','#8f86a3','#e8cf86'),witchhat('#7a6f8c','#e8dfb9'),arm='chin',tx=-.6,ty=.1,mood='sly',mouth='smirk');S.put(400,86,t1,180,14,1.08)
    t2=T_('waistcoat',('#5f6f66','#8b9a78','#a5606a'),tophat('#4f5a54','#c2a262'),hs='slick',hc='#8b7868',sk='#f1d8c4',tx=.6,ty=.3,mood='bored');S.put(742,400,t2,190,13,1.1)
    # the third one sits on a very high chair with binoculars
    x,y=700,60;S.cbox(x,y,46,46,120);ch_=''.join(w.box(x+u,y+v,0,6,6,120,W1,W2,W3) for u,v in((0,0),(40,0),(0,40),(40,40)))+D_('',1)+w.box(x-2,y-2,118,50,50,7,'#a5707a','#8d6c79','#7c5d6a');a,c=w.p(x+24,y+28,124)
    t3=T_('gown',('#8a5a60','#a5707a','#e8cf86'),witchhat('#5f4a55','#a5606a'),hs='bunhi',hc='#8d8590',seat=True,arm='sit',tx=-.6,ty=.6,mouth='o');bi=O("M-17 -96h13v14h-13ZM0 -96h13v14h-13Z",'#5b5965',1.7)+dot(-10,-84,5.4,'#a9c0c9',K,1.4)+dot(7,-84,5.4,'#a9c0c9',K,1.4)
    ch_+=G(sitk('cloud',ln=10) if 0 else t3,a,c,1.05)+G(bi,a-10,c+2)+''.join(L(f"M{w.p(x+46,y+42,q)[0]:.0f} {w.p(x+46,y+42,q)[1]:.0f}L{w.p(x+46,y+4,q)[0]:.0f} {w.p(x+46,y+4,q)[1]:.0f}",K,4) for q in(24,48,72,96));w.add(x-2,x+50,y-2,y+48,ch_,290,2)
    # the climber at the window, legs in the bin, a guitar that has to wait outside
    USED.append('legs');S.put(748,300,O("M-20 0L-25 -40H25L20 0Q0 8 -20 0Z",'#8d95a9',2)+dot(0,-40,25,'#5b5965',K,1.8,9)+G(TIGHTS(),0,-34,1)+O("M-25 -40Q0 -26 25 -40L24 -32Q0 -18 -24 -32Z",'#8d95a9',1.8)+D_("M-14 -24V-2M0 -20V2M14 -24V-2",1.4)+G(pap(1),-20,-40,.8),90,18)
    S.put(744,660,guitarist(tx=-.6,ty=.1,mood='sad',mouth='flat'),150,13)
    S.put(44,170,G(kid('climb',view='b',arm='up',tx=.3,nosh=1),0,-62),200,8,shadow=0)
    # ----- the cupboard at the left wall
    x,y=2,446;bxx=lambda *q:w.box(*q)
    S.cbox(x,y,40,100,176);g=w.box(x,y,0,40,100,176,'#a08a78','#8d7564','#8d7564')
    ins=P("M34 -12V-164H66V-12Z",'#4a4152',K,1.6,'data-f="1"')+'<clipPath id="gap1"><path d="M36 -12V-164H56V-12Z"/></clipPath><g clip-path="url(#gap1)">'+G(tag('willow',WIL('walk')),70,-10,1.06)+'</g>'
    pnl=lambda a_:P(f"M{a_} -12V-164h36v152Z",'#a08a78',K,1.7,'data-f="1"')+P(f"M{a_+6} -22V-82h24v60ZM{a_+6} -94V-154h24v60Z",'#937d6b',K,1.2,'data-f="1"')
    g+=w.fm(42,y,0,ins+pnl(4)+P("M49 -12L96 -12V-164L49 -164Z",'#a08a78',K,1.7,'data-f="1"')+P("M57 -22V-82h31v60ZM57 -94V-154h31v60Z",'#937d6b',K,1.2,'data-f="1"')+dot(53,-88,2.6,'#c2a262',K,1.1)+dot(36,-88,2.6,'#c2a262',K,1.1))
    a,c=w.p(22,y+30,176);g+=G(G(bk(2),0,-2),a,c)+G(G(pap(2),0,0),*w.p(20,y+74,176));w.add(x,x+42,y,y+100,g,220,2)
    # ----- small crimes on the floor and in the air
    pl=lambda x_,y_,s_=1,q=0:G(O("M-20 4L22 -10L2 12L-2 4Z",'#f6f1e6',1.6)+D_("M22 -10L-2 4",1.2)+D_("M-28 8q-10 2 -16 8",1.3,'#efe8dc'),x_,y_,s_,1,q)
    w.fg.append(tag('plane',pl(1095,575,1.35,-6)))
    S.put(600,752,tag('frog',G(froggy(1),0,0,1.25)+O("M-13 -2H13V-14H-13Z",'#f6f1e6',1.3)+D_("M-9 -10h16M-9 -6h11",1.2)),50,12)
    S.bits_([(740,740,G(ow(1),0,0)),(40,640,G(bits(8),0,0)),(700,740,G(bits(1),0,0)),(440,752,G(pap(1),0,0)),(300,752,G(bits(9),0,0)),(740,560,G(mon(0),0,0)),(180,756,G(bits(3),0,0)),(740,480,G(pap(9),0,0)),(70,110,G(cat_walk(),0,0)),(640,80,G(bk(3),0,0)),(560,60,G(mon(1),0,0)),(490,70,G(bt3(14),0,0)),(740,200,G(bits(13),0,0)),(60,400,G(pap(3),0,0)),(520,756,G(bits(10),0,0)),(740,610,G(pap(1),0,0)),(70,700,G(bits(6),0,0)),(400,760,G(bits(4),0,0)),(66,300,G(bits(2),0,0)),(100,760,G(pap(1),0,0))])
    f=G(cloud('#8c8ba1'),110,1190)+G(cloud2('#7b7a92',2),1270,1200,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),1180,170,.9)+G(tint(bat2(),'#484659'),420,130)+G(ow(2)+G(pap(9),0,22),1080,110)
    w.fg.append(f);crew();return S.finish('exam')
def book_eyes():return O("M-10 0V-26H-2V0ZM-1 0V-28H8V0Z",'#7a6f8c',1.4)+dot(-6,-18,2.4,'#f0dfa6',K,.9)+dot(4,-18,2.4,'#f0dfa6',K,.9)+dot(-5.6,-18,1,K)+dot(4.4,-18,1,K)
