from willow import *
BN='#f1e8d6'
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,63);w,r=S.w,S.r;KK=S.K
    S.room(tiles('#e2d8cc','#a98f93','#7a6a6c',crack=((120,640),(560,300),(690,600))),'#9c8089','#b99ea1',edge=('#a99fa5','#948a97'),rock='#a1979a',beam=('#d9c39c','#bfa67c','#a38c66'),lip='#ece2d8',moon=(1290,150,50),hang=[(3,D_('M0 -6Q-8 10 0 24T-2 52',2)+''.join(leaf(px,py,q,'#8fa088',.8) for px,py,q in((-4,6,-70),(-1,18,60),(0,30,-60),(-2,42,70)))),(7,D_("M0 -8V22",1.3)+G(O("M-16 0V-22H16V0Z",'#c2a262',1.6)+O("M-11 -4V-18H11V-4Z",'#7a88a3',1.3),0,44)),(12,lantern(0,40)+D_("M0 -8V24",1.4))])
    b=''
    for F,c in((lambda g:w.fa(0,0,0,g),'#8f737c'),(lambda g:w.fm(0,0,0,g),'#7d636f')):
        b+=F(P(f"M0 0H{D}V-66H0Z",c,K,1.5,'data-f="1"')+''.join(P(f"M{8+i*55} -10h40v-44h-40Z",shade_(c,.12),K,1.1,'data-f="1"')+P(f"M{8+i*55} -10h40l-5 -6h-30v-32l-5 -6Z",SHC,'none',0,'data-f="1" opacity=".16"') for i in range(14)))
    b+=w.box(0,0,66,6,D,6,'#d9c39c','#bfa67c','#a38c66')+w.box(0,0,66,D,6,6,'#d9c39c','#bfa67c','#a38c66')
    w.bg.append(b)
    # ----- pictures. No two alike, and one of them is not a picture
    po=lambda s_=1.05,**k:G(stu(dict(seat=True,lash=0,**k)),0,30,s_)
    sky2=lambda c1,c2='none':P("M-80 0V-160H80V0Z",c1,'none',0,'data-f="1"')
    FR=['#c2a262','#8b6f5e','#a5707a','#7f8b78','#d0b06a','#6f5a72','#a08a6c']
    A=[ # right wall: u, z, w, h, frame, art, ground
     (24,176,74,92,FR[0],po(.92,of='waistcoat',c=('#5f5c69','#8f6a72','#a5606a'),hs='slick',hc='#cfcac6',sk='#d9d5dc',tx=.3,ty=0,mood='bored',mouth='fang',blush=0),'#8b7868'),
     (24,88,86,70,FR[3],sky2('#8d9bb0')+P("M-80 0V-22Q-50 -40 -20 -24T40 -26T80 -18V0Z",'#7f9073',K,1.4)+dot(20,-46,9,'#efe3c4',K,1.2)+O('M-26 -16V-34L-18 -44L-10 -34V-16ZM-10 -16V-28H4V-16Z','#75685f',1.4)+O('M-29 -33L-18 -48L-7 -33Z','#8a4f5c',1.4)+dot(-18,-27,2,'#f0dfa6',K,.8),'#8d9bb0'),
     (118,96,104,136,FR[4],sky2('#a9a58c')+P("M-80 0V-40Q-30 -56 0 -42T80 -46V0Z",'#8b9176',K,1.4)+G(tree(random.Random(4),80,'#75685f')[0],34,-34)+tag('willow',G(WIL('walk'),-10,-2,.88)),'#a9a58c'),
     (234,180,66,84,FR[1],sky2('#7e9181')+G(cat_arch('#d9c9ae'),2,-4,.62)+G(dot(0,0,0,'none'),0,0),'#7e9181'),
     (236,88,62,78,FR[2],sky2('#c9b48c')+''.join(P(f"M{x} {y}h{a}v{c}h-{a}Z",q,K,1.4,'data-f="1"') for x,y,a,c,q in((-30,-72,24,30,'#a5606a'),(-2,-72,32,16,'#7a88a3'),(-2,-52,14,50,'#efe4cf'),(16,-52,16,24,'#5b5368'),(-30,-38,24,36,'#8fa088'),(16,-24,16,22,'#c2a262'))),'#c9b48c'),
     (312,150,96,100,FR[0],tag('tongue',sky2('#8f7a9b')+G(tint(monster(0),'#6b8a7c').replace('fill="#fff"','fill="#f6efe2"'),0,-14,2.0)+O("M-7 -19Q-9 -2 1 0Q11 -2 9 -19Z",'#c97f86',1.7)+D_("M1 -17v11",1.3)),'#8f7a9b'),
     (318,90,84,48,FR[5],sky2('#b9a58c')+G(pk(2),-22,-3,.7)+G(skull3(),2,-3,.95)+G(cd(4),24,-3,.7)+D_("M-42 -4H42",1.6),'#b9a58c'),
     (420,186,70,72,FR[6],sky2('#55607c')+P("M-80 0V-18Q-60 -30 -44 -18T-14 -18T16 -18T46 -18T80 -18V0Z",'#7a9aa8',K,1.4)+G(O("M-20 0Q-16 12 0 12Q16 12 22 -2Z",'#8b6f5e',1.4)+D_("M0 0V-34",2)+O("M2 -32Q20 -24 3 -8Z",'#efe4cf',1.3)+O("M-2 -28Q-16 -20 -3 -8Z",'#efe4cf',1.3),0,-24,.9)+D_("M22 -62l-6 10l6 1l-7 11",2,'#e8cf86'),'#55607c'),
     (424,88,64,84,FR[3],po(.8,of='gown',c=('#6f8f94','#8fa8a8','#c2a262'),hs='longwave',hc='#6b5d57',sk='#f1e0cf',tx=-.3,ty=0,mood='sly',mouth='smirk')+G(raven(0,0,.7),21,-20),'#a5838f')]
    B=[(150,170,86,96,FR[4],sky2('#9c9176')+G(tint(frog(1),None,'#aebf9f'),0,-8,2.0)+P("M-30 0Q-26 -16 0 -14Q26 -16 30 0Z",'#a5606a',K,1.5),'#9c9176'),
     (150,90,92,64,FR[1],sky2('#5d5f7c')+''.join(star(x,-y,q,'#efe6cf') for x,y,q in((-34,46,4),(-10,30,3),(20,48,5),(34,26,3),(2,50,2.6)))+D_("M-34 -46L-10 -30L20 -48L34 -26",.9,'#efe6cf'),'#5d5f7c'),
     (252,112,80,112,FR[2],'','#d9cdbb'),
     (520,176,96,84,FR[0],sky2('#d9c9ae')+P("M-34 -36Q0 -74 34 -36Q0 -4 -34 -36Z",'#f3ece0',K,2)+dot(2,-37,14,'#7e9181',K,1.8)+dot(3,-37,6.4,'#4a4753')+dot(6,-41,2.4,'#fff')+D_("M-24 -54l-5 -7M-8 -62l-2 -8M10 -62l3 -8M26 -52l6 -6",2),'#d9c9ae'),
     (524,92,86,66,FR[5],sky2('#a5707a')+G(bigshroom(44,'#e0cfa9'),-14,-3,1)+G(bigshroom(26,'#7a88a3'),20,-3,1),'#a5707a'),
     (640,150,80,104,FR[3],po(.9,of='blazer',c=('#6f8f94','#5b5965','#c2a262'),hs='none',hc='#f3ead9',hl='#f3ead9',sk='#f3ead9',mood='skull',ears=0,blush=0,tx=.2,pc='#7a88a3'),'#7f8b78')]
    for u,z,a,h_,c,art,bg_ in A:S.frame('a',u,z,a,h_,c,art,bg_)
    for u,z,a,h_,c,art,bg_ in B:S.frame('b',u,z,a,h_,c,art,bg_)
    # the empty canvas: its owner went for a walk
    w.bg.append(w.fm(0,252,112,G(P("M10 -8Q30 -26 50 -14T72 -20V-8Z",'#a9b08c','none',0)+D_("M40 -28v-40M28 -56h24",1.2,'#b9ab98'),-5,5)))
    # the honest mirror
    mi=slab(0,-150,70,0,6,'#c2a262',P("M8 -142H62V-8H8Z",'#b9c9d2',K,1.6,'data-f="1"')+D_("M14 -60l28 -40M16 -40l16 -22M42 -100l12 -16",3,'#dfe9ee')+G(carrot(0,0,-24),34,-62,1.25,-1)+P("M12 -12Q35 -22 58 -12",'none','#9fb0ba',1.4),side='#8f7440',top='#d9c39c',m=-1);w.bg.append(w.fm(0,404,14,tag('mirror',mi)+G(flw(0,0,8,'#d9b06a'),30,-146)))
    # doorway on the right with a curtain
    A_="M0 4V-120Q0 -160 44 -166Q88 -160 88 -120V4Z"
    w.bg.append(w.fa(646,0,0,P("M-10 6V-122Q-10 -170 44 -176Q98 -170 98 -122V6Z",'#d9c39c',K,2,'data-f="1"')+recess(A_,'#8d7565',P("M-20 30V-190H110V30Z",'#5b5063','none',0,'data-f="1"')+G(''.join(dot(x,y,4.4,'#f0dfa6',K,1)+dot(x+1,y,1.7,K) for x,y in((24,-88),(38,-88))),0,0)+P("M-20 30V-8H110V30Z",'#8f7f88','none',0,'opacity=".6"'),12)+O("M-4 -168H40Q34 -90 8 -56Q12 -26 6 4H-6Z",'#8a4f5c',1.8)+D_("M8 -166Q8 -100 0 -60M24 -166Q20 -110 6 -66",1.3)+O("M-6 -60Q6 -54 14 -60L12 -52Q2 -46 -7 -53Z",'#c2a262',1.3)))
    S.shadeup()
    # ----- the dinosaur
    x,y,l,d=286,290,150,150;S.cbox(x,y,l,d,20);a,c=w.p(x+l/2-4,y+d/2+4,20);dn_=dino()
    pl_=w.box(x-8,y-8,0,l+16,d+16,8,'#cfc3ba','#ab9d9b','#93868c')+w.box(x,y,8,l,d,12,'#d9cec4','#b5a7a3','#9a8d90')+w.fa(x+l/2-46,y+d+8,0,O("M0 -1H92V-7H0Z",'#c2a262',1))+PQ(w,[(x+30,y+40,20),(x+l-30,y+40,20),(x+l-20,y+d-8,20),(x+10,y+d-8,20)],SHC,.16)
    gn=''
    ride=G(sitk('hood',ln=20,sp=3,arm='up',mood='joy',mouth='grin',tx=.5,ty=-.2),16,-132)+G(sitk('cloud',ln=16,sp=3,arm='up',mood='shock',mouth='o',tx=.4,ty=.1),-34,-110)
    w.add(x-8,x+l+8,y-8,y+d+8,pl_+G(dn_+ride,a,c,1.06),280,4);S.FS.append(translate(fall(G(dn_,0,0,1.06)),a,c+20))
    a,c=w.p(x+66,y+d/2,20)
    S.put(212,442,kid('gus',arm='up',mood='happy',mouth='none',tx=.6,ty=-.1)+G(O("M-10 -2Q-15 -7 -11 -9Q-7 -10 -7 -5L7 -5Q7 -10 11 -9Q15 -7 11 -2Q15 3 11 5Q7 6 7 1L-7 1Q-7 6 -11 5Q-15 3 -10 -2Z",'#f1e8d6',1.4),9,-46),130,12)
    # rope around it
    po_=lambda:O("M-9 1Q0 6 9 1L7 -3H-7Z",'#c2a262',1.5)+L("M0 -3V-44",K,5.4)+L("M0 -3V-44",'#c2a262',2.6)+dot(0,-47,4,'#c2a262',K,1.5)
    pts=[(262,474),(366,474),(470,474),(470,370),(470,264)]
    for i,(u,v) in enumerate(pts):S.put(u,v,po_(),60,5)
    for (u,v),(u2,v2) in zip(pts,pts[1:]):
        if (u,u2)==(330,444):continue
        p,q=w.p(u,v,42),w.p(u2,v2,42);dd=f"M{p[0]:.0f} {p[1]:.0f}Q{(p[0]+q[0])/2:.0f} {(p[1]+q[1])/2+26:.0f} {q[0]:.0f} {q[1]:.0f}";w.add(min(u,u2)+6,max(u,u2)-6 if u!=u2 else u+7,min(v,v2)+6 if v!=v2 else v-1,max(v,v2)-6 if v!=v2 else v+1,L(dd,K,6.4)+L(dd,'#a5606a',3.4),60,0)
    # ----- glass cases
    def case(x,y,ww,d,h,z,items,c=('#a08672','#8d7564','#7b6558'),extra='',nm=None,hh=0):
        S.cbox(x,y,ww,d,h);g=w.box(x,y,0,ww,d,h,*c)+w.fa(x,y+d,0,P(f"M8 -8H{ww-8}V{-h+8}H8Z",'none',K,1.1)+O(f"M{ww/2-12} {-h*.42:.0f}h24v-9h-24Z",'#efe4cf',1.1))+S.top(S.quad(x,y,ww,d,h),[(*w.p(x+u,y+v,h),q) for u,v,q in items])
        w.add(x,x+ww,y,y+d,g+glass(w,x+3,y+3,ww-6,d-6,h,z)+extra,h+z+20+hh,3)
    case(80,536,64,64,22,136,[(32,34,kid('juniper',arm='down',tx=.25,ty=-.1,mood='calm',mouth='flat',nosh=1)+O("M-9 -46h18v-10h-18Z",'#efe4cf',1.2)+D_("M-6 -52h12M-6 -49h8",.9))])
    egg=hatching_egg()
    case(112,196,56,56,54,58,[(28,30,tag('egg',egg))])
    KK('bowl',166,276,arm='up',tx=-.4,ty=-.35,mood='happy',mouth='o')
    fos=O("M-24 2Q-26 -20 0 -24Q28 -22 26 2Q0 10 -24 2Z",'#b9a998',1.8)+dot(0,-9,11,'#cfc0ad',K,1.6)+crl(0,-9,11,'#7a6a60')+D_("M-20 -14l5 3M18 -16l-5 4M-14 2l6 -2",1.2)
    x,y=606,560;S.solid(x,y,100,44,52,'#c9b79f',W1,W2,[(22,24,tag('fossil',fos)),(58,22,G(snail(0,0,1.05),0,0)),(84,24,G(O("M-14 2Q-14 -14 0 -16Q14 -14 14 2Q0 7 -14 2Z",'#a59c98',1.5)+D_("M0 -12V-1M0 -11l-6 3M0 -11l6 3M0 -7l-7 3M0 -7l7 3M0 -3l-5 2M0 -3l5 2",1.3,'#6a6068'),0,0))],front=O("M34 -20h34v-12h-34Z",'#efe4cf',1.2)+D_("M39 -28h24M39 -24h16",1))
    KK('moss',640,544,seat=False,arm='chin',mood='happy',mouth='smile',tx=.3,ty=.9,ex='')
    x,y=600,150;case(x,y,56,50,60,46,[(28,28,O("M-16 0Q-18 -7 0 -8Q18 -7 16 0Q0 6 -16 0Z",'#7a4f5c',1.6)+dot(-3,-3,2,'#e9dfc9'))],c=('#8f7a9b','#7a6888','#695a77'),extra=D_("M%.0f %.0fl8 6l-3 8l9 5M%.0f %.0fl-9 2"%(*w.p(x+30,y+47,94),*w.p(x+30,y+47,94)),1.6))
    dia=O("M-10 -8L-5 -14H5L10 -8L0 4Z",'#c9dfe6',1.6)+D_("M-10 -8H10M-4 -8L0 3L4 -8L0 -14Z",1);S.put(700,172,tag('thief',mon(4)+P("M-10 -16Q0 -21 11 -16L11 -11Q0 -14 -10 -11Z",'#4a4753',K,1.2)+dot(-4,-14,1.7,'#f3eee5')+dot(6,-14,1.7,'#f3eee5')+G(dia,20,-14,1.05)+star(28,-28,4,'#efe6cf'))+D_("M-22 -5h-13M-22 -13h-17",1.5),50,9,1.1)
    # ----- armour, mummy, vase
    S.put(40,96,armour('#a9b0ba'),160,12);S.put(40,360,tag('armour',G(armour('#b0a694',1),0,0)),160,12)
    x,y=520,8;cf=lambda ins:w.fa(520,30,0,recess("M4 0L0 -96Q-2 -112 10 -122Q12 -146 34 -148Q56 -146 58 -122Q70 -112 68 -96L64 0Z",'#a08a5c',P("M-20 20V-170H90V20Z",'#5b4a52','none',0,'data-f="1"')+ins,9)+P("M4 0L0 -96Q-2 -112 10 -122Q12 -146 34 -148Q56 -146 58 -122Q70 -112 68 -96L64 0Z",'none','#c2a262',5)+P("M4 0L0 -96Q-2 -112 10 -122Q12 -146 34 -148Q56 -146 58 -122Q70 -112 68 -96L64 0Z",'none',K,1.6))
    w.add(516,592,4,30,w.box(518,4,0,72,26,150,'#c9a86f','#c2a262','#8f7440')+cf(''),180,1);S.cbox(518,4,72,26,140)
    S.put(500,96,mummy(),130,14);KK('dance',446,100,arm='none',tx=.8,ty=0,mood='joy',mouth='grin',pre=tube("M-11 -62Q-24 -54 -26 -40",'#efe8dc')+dot(-26,-40,4,'#cfae92',K,1.8),add=tube("M11 -62Q20 -56 22 -58",'#efe8dc')+dot(24,-58,4,'#cfae92',K,1.8)+note2(-10,-126,'#8f7a9b'))
    KK('spike',610,280,walk=1,arm='up',mood='shock',mouth='wobble',tx=-.5,ty=-.2)
    USED.append('legs');S.put(724,300,G(tag('legsv',TIGHTS()),0,-86,1)+vase('#7a88a3','#efe4cf',1.5,1),150,18)
    # ----- pictures need an audience
    None
    KK('ines',64,556,arm='none',tx=-.7,ty=-.4,mood='sly',mouth='tongue',add=tube("M11 -62Q20 -54 20 -40",'#e6dcc8')+dot(20,-40,4.1,'#cfa184',K,1.8)+tube("M-11 -62Q-26 -64 -36 -84",'#e6dcc8')+L("M-34 -82L-46 -98",K,4)+L("M-34 -82L-46 -98",'#c9a86f',1.8)+L("M-46 -98l-3 -4",'#5f64a6',4)+dot(-36,-84,4.1,'#cfa184',K,1.8))
    KK('otis',352,120,arm='cam',tx=.1,ty=-.7);KK('locs',236,86,view='b',tx=.3,arm='wave');KK('bob',290,120,view='b',tx=-.4,arm='down')
    ARMS['offer']=("M-11 -62Q-26 -50 -40 -61","M11 -62Q20 -54 20 -40") # left arm stretched out from the shoulder
    KK('barty',80,476,arm='offer',mood='sad',mouth='fang',tx=-.75,ty=-.05,ex='',add=G(carrot(0,0,-24),-34.8,-108.8,1.25)+dot(-32.8,-98.8,4,'#dcd8e2',K,1.8))
    KK('isolde',58,250,tx=.4,ty=.4,arm='rail',mood='happy',mouth='smile',ex='')
    None
    w.bg.append(w.fm(0,680,0,'<g/>'));a,c=w.p(12,680,70);cl=G(kid('climb',view='b',tx=.4,arm='up',nosh=1),a+6,c,1,1,6);w.add(6,14,670,690,sh_path(translate(sil(cl),-7,9),.24)+cl,240,0)
    # ----- the rest of the class trip
    S.put(380,530,G(kid('theo',seat=True,arm='read',bookc='#efe4cf',tx=.3,ty=.35),0,16)+tube("M-8 -8Q-20 0 4 2",'#7c8b99',11)+tube("M8 -8Q22 0 -2 4",'#7c8b99',11),130,13)
    KK('bun',506,176,arm='read',bookc='#a5606a',mood='happy',mouth='o',tx=-.6,ty=-.1);KK('pony',560,356,arm='hip',tx=-.6,ty=-.1,mood='bored',mouth='flat',add=headfit('pony',muffs('#7a88a3')))
    KK('pippa',470,650,arm='nose',mood='sleep',mouth='o',tx=.7,ty=0,add=''.join(star(x,y,q,'#e3b96a') for x,y,q in((32,-78,6),(44,-70,4),(46,-86,4),(58,-78,3))));S.put(548,640,L("M0 0V-1",K,1)*0+G(vase('#a5707a','#efe4cf',.9),6,-78,1,1,28)+D_("M-20 -130l-5 -8M-28 -116h-9M34 -128l5 -8",1.7),190,10)
    KK('puffs',574,650,arm='reach',walk=1,mood='shock',mouth='o',tx=-.6,ty=-.5)
    KK('snow',330,652,arm='present',mood='sad',mouth='wobble',tx=.4,ty=.8,add=G(tube("M0 0Q10 -14 26 -12",'#e4ddd3',10)+dot(28,-12,4.6,'#e4ddd3',K,1.6)+D_("M30 -16l5 -3M32 -13h6M31 -9l5 2",2.2),12,-44))
    vn=broken_statue()
    S.solid(276,644,36,36,30,'#cfc3ba','#ab9d9b','#93868c',[(18,20,vn)],hh=130)
    S.solid(560,430,44,44,24,'#cfc3ba','#ab9d9b','#93868c',[(22,24,guitarist(tx=.3,ty=-.2,nosh=1))],hh=140,front=O("M8 -8h28v-9h-28Z",'#c2a262',1.1))
    KK('nova',700,662,arm='show',ex='',mouth='o',tx=-.45,ty=.7,mood='happy')
    x,y=628,684;S.solid(x,y,50,50,22,'#8d8590','#7b7482','#6b6574',[(25,27,C(0,-20,50,'url(#glow)','none',0)+O("M-22 2Q-30 -18 -12 -32Q2 -42 18 -30Q32 -16 22 0Q0 8 -22 2Z",'#66636f',2)+dot(-8,-18,5,'#55515f',K,1.2,4)+dot(8,-12,4,'#55515f',K,1.2,3)+dot(6,-26,3,'#55515f',K,1,2.4)+D_("M-16 -6l6 4M12 -2l6 -5",1.4,'#e8cf86')+star(20,-34,4,'#efe6cf')+star(-24,-26,3,'#efe6cf'))],hh=60)
    # guard asleep in the corner
    ch=O("M-24 0L-22 -34H22L24 0H18L17 -20H-17L-18 0Z",W2,1.8)+O("M-24 -34Q0 -28 24 -34L22 -44H-22Z",'#a5606a',1.8)
    T=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='sleep',mouth='o',arm='sit',tx=.3,ty=.9,lash=1,seat=True,ex=witchhat('#7a6f8c','#e8dfb9')))
    S.put(150,706,O("M-22 -30V-96Q0 -104 22 -96V-30Z",'#a5606a',1.8)+ch+G(T,0,-14)+tube("M-8 -36L-10 -8",'#efe6d8',9.4)+tube("M8 -36L10 -8",'#efe6d8',9.4)+boot2(-10,0,'#5b5560',-1)+boot2(10,0,'#5b5560',1)+zzz(-66,-96),170,15,1.08)
    # bench with yawner
    x,y=470,718
    S.cbox(330,716,110,34,24);bn=w.box(338,722,0,8,22,20,W1,W2,W3)+w.box(424,722,0,8,22,20,W1,W2,W3)+w.box(330,716,20,110,34,6,'#a5838f','#8d6c79','#7c5d6a');a,c=w.p(388,734,26)
    w.add(330,440,716,750,bn+G(G(kid('yawn',mood='sleep',mouth='o',arm='sit',nosh=1),0,0,.94,1,-62),a+44,c+30)+zzz(a-20,c-40),110,2)
    # ----- small life
    S.put(640,392,tag('tooth',G(P("M-7 -9Q0 -14 7 -9L1 9Q-5 0 -7 -9Z",'#fbf6ea',K,1.7)+D_("M-3 -8q2 4 2 8",1),0,-3,1,1,64)),30,6)
    S.bits_([(240,250,G(cat_walk(),0,0)),(420,240,G(mon(3),0,-2)),(700,420,G(fr(1),0,0)),(480,580,G(pap(9),0,0)),(250,580,G(mon(2),0,0)),(200,620,G(pap(1),0,0)),(740,740,G(ow(1),0,0)),(560,720,G(bits(2),0,0)),(490,740,G(bits(11),0,0)),(740,600,G(bk(5),0,-14,.85)),(740,500,G(bits(6),0,0)),(90,740,G(cat_curl('#5f5c69'),0,-2)),(30,740,G(pk(3),0,0)),(640,300,G(bk(6),0,-6,.9)),(384,250,G(bits(3),0,0)),(260,740,G(mon(1),0,0)),(170,150,G(bits(7),0,0)),(736,96,G(bt3(14),0,0)),(680,60,G(fr(2),0,0)),(300,560,G(bits(9),0,0)),(520,650,G(pap(3),0,0)),(740,380,G(cd(8),0,0))])
    f=G(cloud('#8c8ba1'),110,1180)+G(cloud2('#7b7a92',2),1270,1190,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),70,170,.9)+G(tint(bat2(),'#484659'),340,130)+G(tint(bat(1.1),'#484659'),1030,90)+G(ow(2)+G(O("M-9 0V-13H9V0Z",'#c2a262',1.4)+O("M-6 -3V-10H6V-3Z",'#7a88a3',1.1),0,16),170,330)
    # chandelier
    a,c=700,230;f+=D_(f"M{a} 118V{c-40}",2.4)+G(C(0,-20,90,'url(#glow)','none',0)+D_("M-60 -14Q-40 14 0 6Q40 14 60 -14M-32 -20Q-20 4 0 6Q20 4 32 -20M0 6V-44",6)+D_("M-60 -14Q-40 14 0 6Q40 14 60 -14M-32 -20Q-20 4 0 6Q20 4 32 -20M0 6V-44",3,'#c2a262')+''.join(G(cd(0),x,y,.62) for x,y in((-60,-14),(-32,-20),(32,-20),(60,-14)))+dot(0,12,6,'#c2a262',K,1.5),a,c)
    w.fg.append(f);crew();return S.finish('museum')
