from willow import *
def scene():
    USED.clear();N[0]=0;S=Stage(770,33);w,r,D=S.w,S.r,770;Z=300
    b=S.sky()+C(1290,150,170,'url(#glow)','none',0).replace('/>',' opacity=".6"/>')+dot(1290,150,50,'#efe3c4',K,1.8)+dot(1274,136,8,'#e2d3ae')+dot(1304,166,11,'#e2d3ae')+dot(1312,132,5,'#e2d3ae')+dot(1280,170,4,'#e2d3ae')
    chain=''
    b+=S.rock('#a39a9c',[(3,D_('M0 -6Q-8 10 0 24T-2 52',2)+''.join(leaf(px,py,q,'#8fa088',.8) for px,py,q in((-4,6,-70),(-1,18,60),(0,30,-60),(-2,42,70),(-2,52,170)))),(6,G(bbird('#7a88a3',1),0,34,.8)+D_("M0 -8V34",1.3)),(11,lantern(0,40)+D_("M0 -8V24",1.4)),(13,D_('M-3 -6Q-1 14 -7 30M4 -6Q8 18 2 38',2)+''.join(dot(px,py,2.6,'#8f7a9b',K,1) for px,py in((-6,20),(-7,31),(5,16),(4,28),(2,39))))])
    for a in((0,D,D,D,'#aa9ea6'),(D,D,D,0,'#94899a')):
        b+=w.poly([(a[0],a[1],0),(a[2],a[3],0),(a[2],a[3],-26),(a[0],a[1],-26)],a[4]);o=''
        for i in range(1,14):
            t=i/14;x=a[0]+(a[2]-a[0])*t;y=a[1]+(a[3]-a[1])*t;o+="M%.1f %.1fL%.1f %.1f"%(*w.p(x,y,-26 if i%2 else -13),*w.p(x,y,-13 if i%2 else 0))
        b+=D_(o+"M%.1f %.1fL%.1f %.1f"%(*w.p(a[0],a[1],-13),*w.p(a[2],a[3],-13)),1.3)
    # chequered stone floor, every few tiles cracked or chipped
    b+=w.poly([(0,0,0),(D,0,0),(D,D,0),(0,D,0)],'#ddd6cf');T=55;da=mo=''
    for i in range(14):
        for j in range(14):
            q=[(i*T,j*T),(i*T+T,j*T),(i*T+T,j*T+T),(i*T,j*T+T)];pa="M"+"L".join("%.0f %.0f"%w.p(*p) for p in q)+"Z"
            if (i+j)%2:da+=pa
            if r.random()<.25:mo+=pa
    b+=P(da,'#a59db0','none',0,'data-f="1" opacity=".62"')+P(mo,'#8a7a70','none',0,'data-f="1" opacity=".13"')
    b+=D_(''.join("M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f"%(*w.p(i*T,0),*w.p(i*T,D),*w.p(0,i*T),*w.p(D,i*T)) for i in range(1,14)),.9)
    for x,y in((150,440),(560,480),(300,650),(720,330),(610,740),(50,300)):a,c=w.p(x,y);b+=D_(f"M{a:.0f} {c:.0f}l12 5l6 -3l10 7M{a+12:.0f} {c+5:.0f}l-2 8",1)
    b+=w.poly([(0,0,0),(D,0,0),(D,0,Z),(0,0,Z)],'#cfc3c6')+w.poly([(0,0,0),(0,D,0),(0,D,Z),(0,0,Z)],'#b5a9b6')
    # wallpaper: little keys and moons
    for u in range(300,470,42):
        for v in range(120,290,44):b+=w.fa(u+(21 if (v//44)%2 else 0),0,v,D_("M0 -4a3 3 0 1 0 .1 0M0 2v8M0 7h3",1.2,'#a3929f'))
    for u in range(296,430,36):
        for v in range(60,290,44):b+=w.fm(0,u+(18 if (v//44)%2 else 0),v,D_("M0 -4a3 3 0 1 0 .1 0M0 2v8M0 7h3",1.2,'#8f8096'))
    TT=22;b+=w.poly([(0,0,Z),(D,0,Z),(D,-TT,Z),(-TT,-TT,Z),(-TT,D,Z),(0,D,Z)],'#e6dcd6')+w.poly([(D,0,0),(D,-TT,0),(D,-TT,Z),(D,0,Z)],'#a89ca3')+w.poly([(0,D,0),(-TT,D,0),(-TT,D,Z),(0,D,Z)],'#bdb0b8')
    b+=PQ(w,[(0,0,0),(D,0,0),(D,150,0),(0,150,0)],'url(#aoR)',.999)+PQ(w,[(0,0,0),(0,D,0),(150,D,0),(150,0,0)],'url(#aoL)',.999)+PQ(w,[(0,0,0),(0,230,0),(0,230,Z),(0,0,Z)],'url(#aoC1)',.999)+PQ(w,[(0,0,0),(170,0,0),(170,0,Z),(0,0,Z)],'url(#aoC2)',.999)
    b+=w.box(0,0,286,11,D,14,'#b89f88','#a48b75','#947c68')+w.box(0,0,286,D,11,14,'#b89f88','#a48b75','#947c68')
    b+=PQ(w,[(0,0,286),(0,D,286),(0,D,270),(0,0,270)],SHC,.2)+PQ(w,[(0,0,286),(D,0,286),(D,0,270),(0,0,270)],SHC,.2)
    w.bg.append(b)
    # ----- tall window with a seat
    A_="M0 -70V-196Q42 -262 84 -196V-70Z"
    sk=P("M-30 -50V-280H120V-50Z",'url(#night)','none',0,'data-f="1"')+P("M-30 -90L6 -120L24 -108L52 -140L80 -112L120 -128V-50H-30Z",'#565870','none',0)+star(14,-196,5,'#efe6cf')+star(56,-216,4,'#efe6cf')+star(66,-172,5,'#efe6cf')+star(30,-160,3,'#efe6cf')
    bars=lambda c,q:L("M21 -60V-250M42 -60V-262M63 -60V-250M-10 -112H104M-10 -154H104M-10 -196H104",c,q)
    col=''.join(P(d,c,'none',0,'opacity=".42" data-f="1"') for d,c in(("M21 -154H42V-112H21Z",'#a5707a'),("M42 -196H63V-154H42Z",'#7e9181'),("M0 -196H21V-154H0Z",'#c2a262'),("M63 -112H84V-70H63Z",'#8f7a9b'),("M42 -112H63V-70H42Z",'#7a88a3'),("M21 -238H42V-196H21Z",'#8fa3c4')))
    w.bg.append(w.fm(0,316,0,P("M-8 -66V-198Q42 -276 92 -198V-66Z",'#a48b75',K,2,'data-f="1"')+recess(A_,'#93868f',sk+col+bars(K,5)+bars('#d9cdc4',2.6))))
    bench=w.box(0,306,0,44,104,30,'#c9b79f',WD2,WD3)+w.box(2,309,30,42,98,8,'#a5838f','#8d6c79','#7c5d6a')+''.join(L("M%.1f %.1fL%.1f %.1f"%(*w.p(44,y,2),*w.p(44,y,28)),K,1) for y in(332,358,384))
    S.cbox(0,306,44,104,36);w.bg.append(bench+PQ(w,[(2,309,38),(20,309,38),(20,407,38),(2,407,38)],SHC,.16))
    a,c=w.p(22,392,38);w.bg.append(G(O("M-15 0Q-18 -16 -14 -22Q0 -26 14 -22Q18 -16 15 0Q0 5 -15 0Z",'#8fa088',1.7)+star(0,-11,5,'#e8dfb9'),a,c))
    # ----- wall cases
    eyes_=''.join(dot(x,-20+q,4.6,'#f0dfa6',K,1)+dot(x+1,-20+q,1.7,K) for x,q in((-11,0),(1,0),(18,7),(28,7)))
    dark=lambda g:(P("M-20 0V-32H40V0Z",'#5b4d55','none',0)+g)
    A1=Case(S,'b',2,30,262,264,5,26);w.bg.append(A1.draw({(1,1):[(134,56,G(bt3(6),-12,0,.95)+G(cd(4),12,0,.9))],(2,0):[(50,48,G(mon(0),0,0))],(3,1):[(150,56,G(dark(eyes_),-8,0))],(4,2):[(214,34,G(V(bk(2),-110,.05),0,-2,.8))],(0,2):[(224,30,G(bt3(18),0,0,.95))],(3,2):[(238,30,G(ow(1),0,0,.9))]},86,[(40,14,G(fr(0),0,0,.9)),(110,13,G(bk(4),0,-5,.9)),(170,14,G(bt3(3),0,0)+G(bt3(0),18,4)),(232,14,G(pk(0),0,0,.95))]))
    B1=Case(S,'b',2,428,312,264,5,26,('#94826f','#81705f','#6f6052'));w.bg.append(B1.draw({(2,1):[(118,46,G(fr(2),0,0,.95))],(3,2):[(184,42,G(bt3(5),-8,0,.95)+G(bt3(1),13,0,.95))],(1,0):[(38,40,G(cd(6),0,0))],(4,1):[(124,30,skull3())],(1,3):[(270,56,G(dark(G(mon(2),6,0)),-6,0))],(0,2):[(196,30,G(bt3(13),0,0))],(4,3):[(268,40,G(bk(7),0,-15,.7))]},80,[(36,14,G(bt3(14),0,0)),(100,14,G(cat_loaf('#a9a6ad','#85828d'),0,0,.95)),(172,14,G(bk(1),0,-4,.9)),(232,14,G(V(mon(4),100,.04),0,0)+G(O('M-9 0Q0 3 9 0L1 -18Z','#8fa088',1.4),0,-23)),(288,14,G(cd(9),0,0))]))
    C1=Case(S,'a',34,2,254,264,5,26);w.bg.append(C1.draw({(1,1):[(128,40,G(ow(0),0,0,.86))],(3,0):[(46,44,G(bt3(4),-9,0,.95)+G(bt3(16),11,0,.95))],(4,2):[(214,30,G(cd(1),0,0))],(2,2):[(206,46,G(mon(3),0,-3))],(0,0):[(50,40,G(bk(6),0,-6,.85))]},84,[(30,14,G(bt3(17),0,0)),(82,14,G(V(bk(2),130),0,-2,.9,-1)),(150,15,G(V(bt3(2),0),0,0,1.05)+flower(-7,-24,5,'#c9a3b0')),(212,14,G(O("M-9 0H9L6 -4H-6Z",WD3,1.5)+D_("M0 -4v-3",3)+dot(0,-19,12,'#a9b3c8',K,1.8)+P("M-7 -25Q-1 -29 3 -25Q2 -18 -3 -18Q-8 -19 -7 -25ZM2 -15Q9 -18 9 -13Q6 -9 2 -10Z",'#8fa088','none',0)+D_("M9 -30Q17 -18 6 -7",1.5),0,0))]))
    D1=Case(S,'a',478,2,256,264,5,26,('#94826f','#81705f','#6f6052'));w.bg.append(D1.draw({(2,0):[(48,50,G(dark(G(mon(1),4,0)),-6,0))],(0,1):[(130,50,G(tent(34,'#7e9181'),-6,0,.9)+G(tent(24,'#7e9181',1,-1),14,0,.9))],(4,1):[(120,34,G(bt3(8),0,0))],(3,2):[(214,46,G(bk(0),0,-13,.8))],(1,2):[(222,30,G(bt3(19),0,0))]},84,[(28,14,G(cd(3),0,0)),(90,14,G(pap(1),0,0)),(228,14,G(pk(1),0,0,.95))]))
    # ----- fireplace
    fx=306;w.bg.append(w.box(fx+18,0,112,112,20,174,'#b9aeb0','#a99ea3','#978c94')+w.box(fx,0,0,148,30,104,'#c6bbb8','#b5aaab','#a1969b')+w.box(fx-7,0,104,162,38,9,'#d3c2ab',WD2,WD3))
    st_='';
    for z,off in((0,0),(17,12),(34,0),(51,12),(68,0),(86,12)):
        st_+="M0 -%d H148"%z
        for q in range(off,150,24):st_+="M%d -%dv-17"%(q,z)
    fire=P("M-20 30V-100H140V30Z",'#4f4653','none',0,'data-f="1"')+C(34,-14,60,'url(#glow)','none',0)+O("M8 0Q-2 -20 10 -30Q10 -18 18 -20Q14 -44 30 -56Q30 -38 42 -34Q46 -44 42 -52Q60 -40 56 -22Q62 -24 62 -32Q74 -14 62 0Z",'#cf9468',1.6)+P("M20 0Q14 -14 24 -20Q26 -10 32 -12Q32 -26 38 -30Q40 -18 48 -14Q54 -8 50 0Z",'#ecd29a','none',0)+L("M4 -2L64 -9M8 -10L66 0",K,8.5)+L("M4 -2L64 -9M8 -10L66 0",'#8b6f5e',5)
    w.bg.append(w.fa(fx,30,0,D_(st_,.8,'#8b818a')+G(recess("M0 0V-52Q36 -86 72 -52V0Z",'#8b818a',fire,11),38,0)))
    w.bg.append(S.top([w.p(*q) for q in((fx-7,0,113),(fx+155,0,113),(fx+155,38,113),(fx-7,38,113))],[(*w.p(fx+20,20,113),cd(2)),(*w.p(fx+66,18,113),G(bt3(10),0,0)),(*w.p(fx+130,20,113),G(O("M-11 0H11V-20L0 -29L-11 -20Z",'#8b6f5e',1.7)+dot(0,-13,7,'#efe4d2',K,1.4)+D_("M0 -13V-17M0 -13h3",1.4)+D_("M-4 0v5M4 0v6",1.1),0,0,1.1))]))
    w.bg.append(w.fa(fx+40,20,0,P("M-4 -190H64V-124H-4Z",SHC,'none',0,'opacity=".25"')+slab(0,-202,70,-136,4,'#c2a262',P("M7 -195H63V-143H7Z",'#66736d',K,1.4)+dot(35,-162,11,'#c9d4b8',K,1.5,10)+dot(29,-172,4,'#c9d4b8',K,1.4)+dot(41,-172,4,'#c9d4b8',K,1.4)+D_("M28 -172h2M40 -172h2M29 -159q6 3 12 0",1.4)+O("M20 -143Q22 -153 35 -152Q48 -153 50 -143Z",'#8f7a9b',1.4)+P("M29 -178l-1 -7l4 3l3 -5l3 5l4 -3l-1 7Z",'#d9c48e',K,1.1),sh=0)))
    # runner rug under the middle
    x,y=392,400;w.bg.append(w.fl(x,y,C(0,0,178,'#6d5568',K,2),-5)+w.fl(x,y,C(0,0,177,'#9a7d8c',K,2)+C(0,0,164,'#c9b7bd',K,1.4)+C(0,0,152,'#8f7a90',K,1.4)+''.join(star(158*math.cos(i*math.pi/14),158*math.sin(i*math.pi/14),5,'#efe4d8') for i in range(28))+C(0,0,136,'#b3a2b0',K,1.3))+P('M%.0f %.0fm-190 0a190 110 0 1 0 380 0a190 110 0 1 0 -380 0Z'%w.p(x,y),'url(#pool)','none',0,'opacity=".99"'))
    # ----- people on the walls
    a,c=w.p(120,34,92);cl=G(kid('climb',view='b',tx=.4,arm='up',nosh=1),a,c,1,1,6);w.bg.append(sh_path(translate(sil(cl),-7,9),.24)+cl)
    # ----- ladder with Nova on top
    lx,ly=622,44;a,b_=w.p(lx,ly)
    lad=L("M0 0L26 -262M34 0L60 -262",K,8)+L("M0 0L26 -262M34 0L60 -262",'#b08e6f',4)+''.join(L(f"M{2+i*2.2:.1f} {-22*i-14}h31",K,5.6)+L(f"M{2+i*2.2:.1f} {-22*i-14}h31",'#c9a884',2.4) for i in range(11))
    w.add(lx-20,lx+20,ly-6,ly+10,G(lad,a-20,b_)+G(kid('nova',mood='happy',mouth='smile',tx=.8,ty=-.8,nosh=1),a+22,b_-206),330,2);S.cast(lad,a-20,b_)
    # ----- low shelves
    def low(x,y,l,gags,top,h=92,wood=None,name=None):
        cs=Case(S,'a',x,y,l,h,2,32,*( [wood] if wood else []));S.cbox(x,y,l,34,h);w.add(x,x+l,y,y+34,cs.draw(gags,100,top),h+90,3);return cs
    gus=G(G(kid('gus',mood='sleep',mouth='smile',arm='sit',nosh=1),0,0,.96,1,-64),46,14)+zzz(-52,-40)
    low(130,190,200,{(1,0):[(56,40,G(fr(1),0,0,.8))],(0,1):[(150,40,G(bt3(11),0,-3,.9))]},[(24,16,G(bk(5),0,-14,.9)),(72,18,cd(7)),(150,18,G(cat_curl('#cbbfae'),0,-2,.9))])
    low(540,190,192,{(1,0):[(60,56,G(tent(38),-14,0)+G(tent(30,'#8a7a92',1,-1),10,0))],(0,1):[(146,30,G(bt3(15),0,0))]},[(64,17,gus),(168,18,cd(1))],wood=('#94826f','#81705f','#6f6052'))
    low(486,560,214,{(1,1):[(120,30,G(V(cd(8),90),0,0,.9))],(0,0):[(52,46,G(V(mon(2),200,.1),0,0))],(0,1):[(168,44,G(cat_loaf('#66636f','#55515f'),0,-1,.8))]},[(28,17,G(V(ow(0),150,-.08,.55),0,0,.95)),(82,18,G(tag('cage',cage()),0,0,1.0)),(138,18,G(bk(3),0,-3,.9)),(190,18,G(bt3(7),0,0))])
    # ----- the noisy corner: guitar against librarian
    S.put(166,276,guitarist(tx=-.3,ty=-.6,mood='joy')+note2(-22,-136,'#8f7a9b')+note2(48,-104,'#7e9181'))
    lib=stu(dict(of='gown',c=('#6f8f94','#8fa8a8','#c2a262'),hs='bunhi',hc='#cfcac6',hc2='#a5707a',sk='#e6cdb6',mood='bored',mouth='o',arm='shush',tx=-.7,ty=.05,lash=1,lg='stripe',lc='#efe6d8',lc2='#6f8f94',shoe='#5b5560'))+D_("M-18 -84Q-26 -66 -14 -60",1.3,'#c2a262')
    S.put(258,278,lib,190,15,1.24)
    # ----- giant open book with something hungry in it, and somebody who fell in
    bx,by,bw,bd=296,324,196,150
    a,c=w.p(bx+52,by+70,22);a2,c2=w.p(bx+bw/2+52,by+62,22)
    pg=w.fl(bx,by,L(''.join(f"M12 {16+i*13}H{bw/2-14-(i%3)*10}" for i in range(10)),'#8b8290',1.7),22)+w.fl(bx+bw/2,by,star(bw/4,26,14,'#a5707a')+L(''.join(f"M14 {108+i*13}H{bw/2-14-(i%2)*18}" for i in range(3)),'#8b8290',1.7),22)
    hole=lambda q:dot(0,0,q,'#5b5368',K,1.7,q*.5)+dot(0,1.5,q*.72,'#4a4358','none',0,q*.34)
    USED.append('legs')
    ins=pg+G(hole(30),a,c)+G(G(tag('lost',TIGHTS()),0,0,1.05),a,c+4)+G(O("M-34 5Q-26 14 0 15Q26 14 34 5L30 12L22 11L14 19L4 15L-8 20L-16 13L-28 14Z",'#f3ece0',1.5),a,c)
    ins+=G(hole(44),a2,c2)+G(tent(92),a2-34,c2)+G(tint(monster(0),'#7a6f8c').replace('fill="#fff"','fill="#f6efe2"'),a2+4,c2+10,2.5)+G(tent(66,'#8a7a92',1,-1),a2+38,c2+6)+G(O("M-48 6Q-30 20 0 21Q30 20 48 6L42 17L30 15L20 25L6 20L-10 27L-20 18L-38 19Z",'#f3ece0',1.5),a2,c2)
    w.add(bx-7,bx+bw+7,by-7,by+bd+7,openbig(S,bx,by,bw,bd,ins),150,4)
    BOOKM=(a2,c2-40)
    S.put(468,274,kid('otis',arm='cam',**eyes_at(w,468,274,BOOKM)))
    S.put(516,372,kid('spike',mood='shock',mouth='wobble',arm='up',**eyes_at(w,516,372,BOOKM)))
    # ----- by the fire
    S.put(352,82,kid('pippa',mood='shock',mouth='o',arm='read',tx=.1,ty=.9,fx=['freckles','round','soot'],bookc='#7e9181')+C(0,-60,30,'url(#glow)','none',0)+''.join(dot(x,y,q,'#c9c3cc',K,1.3) for x,y,q in((12,-70,5),(20,-82,7),(28,-98,9)))+''.join(star(x,y,4,'#e3b96a') for x,y in((-14,-66),(4,-72),(18,-60))))
    ch=armchair('#7f8b8c')+G(kid('barty',seat=True,arm='read',bookc='#cf9468',mood='calm',mouth='fang',ty=.8,tx=-.62,ex='',bt='n'),0,-22)+tube("M-9 -30Q-10 -20 -14 -8",'#5b5965',11)+tube("M9 -30Q24 -26 22 -8",'#5b5965',11)+boot2(-14,2,'#4a4753',-1)+boot2(22,2,'#4a4753',1)+arms_('#7f8b8c')
    S.put(452,92,ch,170,24);S.put(404,118,O("M-15 -20H15L12 -16H-12Z",'#b08e6f',1.6)+D_("M0 -16V0M-9 1L0 -5L9 1",2.6)+G(carrot(-4,-24,70),0,-3)+G(carrot(6,-26,84),0,-4)+G(carrot(2,-31,78),0,-3),40,10)
    # ----- yawner on the window seat
    a,c=w.p(30,346,38);w.fg.append('') ;g=G(kid('yawn',seat=True,mood='sleep',mouth='o',arm='cheer',tx=.3,ty=-.5),a,c+15)+tube(f"M{a-7} {c-4}L{a-8} {c+20}",'#7c8b99',11)+tube(f"M{a+7} {c-4}L{a+9} {c+22}",'#7c8b99',11)+boot2(a-8,c+28,'#5b5560',-1)+boot2(a+9,c+30,'#5b5560',1)
    w.add(4,46,326,366,g,150,1)
    # ----- Moss waters a book
    can=O("M-9 0L-10 -15H9L8 0Z",'#7a88a3',1.6)+O("M8 -9L20 -17L22 -14L9 -3Z",'#7a88a3',1.4)+D_("M-10 -12Q-20 -10 -10 -3M-6 -15Q0 -22 6 -15",1.7)+D_("M23 -14l5 5M25 -17l6 4M21 -11l3 6",1.3,'#8fa3c4')
    S.put(132,436,kid('moss',arm='present',mood='calm',mouth='smile',tx=.7,ty=.8,ex='')+G(can,30,-52,1.05),150,15)
    S.put(178,452,G(book2('#8b6f5e'),0,-16,1.05)+shroom(-10,-24,1.2,'#b98b78')+shroom(3,-30,1.6,'#c9b48c')+shroom(14,-22,.9,'#a5707a')+leaf(-17,-14,-30)+leaf(20,-14,34)+G(snail(0,0,.9),-24,-3),70,14)
    # ----- table: study pile and bookworm
    S.seat(140,530,0,G(kid('pony',seat=True,arm='desk',mood='bored',mouth='smirk',tx=.4,ty=.5),0,-10))
    S.seat(214,530,5)
    S.table(98,560,[(28,32,G(bk(2),0,-4,1.05)),(66,44,G(tag('worm',worm()),0,0,1)),(128,18,G(cd(10),0,0)),(122,42,G(pap(7),0,0,.85))],tk=8)
    # ----- story time for monsters
    S.w.box
    S.cbox(236,372,34,30,30);bun=w.box(236,372,0,34,30,10,'#7a88a3','#66748f','#efe6d6')+w.box(238,373,10,32,28,9,'#b59a6e','#a1875c','#efe6d6')+w.box(235,371,19,33,30,10,'#a5707a','#8f5e68','#efe6d6')
    a,c=w.p(253,389,29);w.add(236,270,370,404,bun+G(kid('bun',seat=True,arm='read',mood='calm',mouth='o',bookc='#6f8f94',tx=-.3,ty=.8),a,c+20)+tube(f"M{a-7} {c}L{a-9} {c+22}",'#efe6d8',9.4)+tube(f"M{a+7} {c}L{a+8} {c+24}",'#efe6d8',9.4)+boot2(a-9,c+30,'#5b5560',-1)+boot2(a+8,c+32,'#5b5560',1),150,2);S.cast(kid('bun',seat=True),a,c+28);USED.pop()
    for x,y,g in((204,424,G(V(mon(1),150),0,0,.95)),(232,446,G(V(mon(2),-120)+O('M-6 -21L0 -33L6 -21Z','#c9b3c4',1.3),0,0,.95)),(268,452,G(V(mon(4),-60),0,0,.95,-1)),(292,424,G(fr(3),0,0,.9))):S.put(x,y,g,40,9)
    # ----- card game with a skeleton
    S.seat(604,350,1,G(kid('dance',seat=True,arm='desk',mood='sly',mouth='smirk',tx=.8,ty=.2),0,-10));S.seat(674,350,2,G(skel2("M-8 -61Q-20 -52 -14 -44","M8 -61Q20 -52 14 -44").replace('opacity=".2"','opacity="0"'),0,18))
    fan=lambda c:''.join(G(P("M-4 0V-13H4V0Z",'#f3ece0',K,1.2)+heart(0,-7,.35).replace('#111',c),0,0,1,1,q) for q in(-34,-12,10,32))
    S.table(560,380,[(38,16,G(fan('#a5606a'),0,-4)),(112,16,G(fan('#5b5965'),0,-4)),(76,34,G(bits(6),0,0)),(134,36,G(V(bt3(10),160,.05),0,0,.9,-1)),(24,42,cd(0))],tk=3)
    # ----- Ines improves a statue
    S.cbox(716,470,34,34,34);a,c=w.p(733,487,34);w.add(716,750,470,504,w.box(716,470,0,34,34,34,'#c9bfb8','#b5aaa6','#a1969b')+G(bust(),a,c,.95),120,2)
    S.put(690,506,kid('ines',arm='none',tx=.8,ty=-.1,mood='sly',mouth='tongue',view='f')+tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -58 30 -68",'#e6dcc8')+L("M27 -66L42 -82",K,4)+L("M27 -66L42 -82",'#c9a86f',1.8)+L("M42 -82l3 -4",'#5f64a6',4)+dot(30,-68,4.1,'#cfa184',K,1.8))
    # ----- in front of the low shelf: browsing from behind, Willow among them
    S.put(520,622,kid('locs',view='b',tx=.4,arm='wave'))
    S.put(640,250,kid('bob',view='b',tx=-.3,arm='up'))
    a,c=w.p(652,618);wl=tag('willow',WIL('back'));S.put(652,618,G(wl,0,0,.86),150,11)
    None
    def pile(x,y,n,ww=30,d=24,th=8,seed=0):
        o='';S.cbox(x,y,ww,d,n*th)
        for i in range(n):
            jx,jy=r.uniform(-3,3),r.uniform(-3,3);c_=r.choice(BC);o+=w.box(x+jx,y+jy,i*th,ww+r.uniform(-4,4),d,th,shade_(c_,.12),c_,'#efe6d6')
        return o
    w.add(664,696,628,654,pile(664,630,6,30,22,8)+G(G(V(fr(2),90),0,0,.8),*w.p(679,641,48)),80,1)
    w.add(604,632,634,656,pile(606,636,3,26,20,8)+G(V(cd(6),120),*w.p(619,646,24)),60,1)
    # ----- five carry one book, two of them do not help
    o='';bz=114;CX,CY=398,686
    for n_,x,y,k_ in(('snow',402,748,dict(mood='dizzy',mouth='wobble',tx=.35,ty=-.5)),('hood',496,738,dict(mood='shock',mouth='o',tx=-.4,ty=-.6))):
        g=kid(n_,arm='carry',walk=1,**k_);o+=G(g,*w.p(x,y));S.cast(g,*w.p(x,y))
    g=kid('bowl',arm='none',tx=.1,ty=-.9,mouth='tongue',mood='calm')+hangarms('#a595ab','#f3e6da',-97,17);o+=G(g,*w.p(452,746));S.cast(g,*w.p(452,746))
    S.FS.append(Polygon([S.pt(u,v,bz) for u,v in((CX,CY),(CX+124,CY),(CX+124,CY+70),(CX,CY+70))]))
    o+=w.box(CX,CY,bz,124,70,26,'#6f5a72','#5f4c62','#efe6d6')+w.fa(CX,CY+70,bz,D_("M4 -6H120M4 -20H120",1.2,'#c2a262'))+D_(''.join("M%.1f %.1fL%.1f %.1f"%(*w.p(CX+124,CY+68,bz+z),*w.p(CX+124,CY+2,bz+z)) for z in(6,11,16,21)),.9)
    o+=w.fl(CX,CY,P("M10 9H114V61H10Z",'none','#c2a262',1.8)+C(62,35,17,'none','#c2a262',1.8)+star(62,35,13,'#c2a262'),bz+26)+S.top([w.p(*q) for q in((CX,CY,bz+26),(CX+124,CY,bz+26),(CX+124,CY+70,bz+26),(CX,CY+70,bz+26))],[(*w.p(CX+66,CY+34,bz+26),cat_loaf('#d9c9ae','#b8a088'))])
    a,c=w.p(CX+126,CY+34,bz);o+=G(kid('cloud',arm='none',tx=-.2,ty=-.8,mood='shock',mouth='o',nosh=1)+hangarms('#efe8dc','#ab8a72',-101,13)+D_("M-22 -4l-5 6M22 -4l5 6M-20 -14l-7 2M20 -14l7 2",1.4),a-3,c+93);S.soft(CX+126,CY+34,30)
    w.add(CX-4,CX+134,CY,CY+74,o,230,2)
    # ----- staircase of books, one shelf too low
    for i in range(4):
        x=58+i*42;w.add(x,x+38,694,732,pile(x,696,(4-i)*3+1,36,32,9),130,0)
    a,c=w.p(76,712,117);pf=G(kid('puffs',arm='reach',tx=.6,ty=-.8,mouth='o',mood='happy',nosh=1),a,c);w.fg.append(pf);S.cast(kid('puffs',arm='reach'),*S.pt(76,712,117));USED.pop()
    # ----- Juniper searches the floor
    mag=dot(0,0,9,'#dfe6ee',K,2.4)+L("M6 7l9 11",K,5)+L("M6 7l9 11",'#b08e6f',2.4)+dot(-3,-3,2,'#fff')
    S.put(268,672,kid('juniper',arm='low',fx=['stitch','xeye'],mood='sad',mouth='wobble',tx=.45,ty=1)+G(mag,8,-28))
    S.put(566,742,tag('button',dot(0,-3,7,'#8d95a9',K,1.8,5)+dot(0,-3.4,4.4,'none',K,1,3)+''.join(dot(x,y,.9,K) for x in(-1.4,1.4) for y in(-4.2,-2.4))+D_("M7 -2q8 4 12 -1t9 2",1.1,'#5b5560')),12,6)
    # ----- Isolde knocks before she floats through
    S.put(356,214,kid('isolde',arm='pointl',tx=-.8,ty=.1,mood='calm',mouth='smile',ex='')+D_("M-40 -74l-6 -6M-44 -66l-8 -1M-41 -57l-6 4",1.6),150,12)
    # ----- book fort: Theo inside, Poe on guard
    x,y=664,682;o=pile(x,y,8,24,56,8)
    a,c=w.p(x+48,y+40);o+=P("M"+"L".join("%.1f %.1f"%w.p(*q) for q in((x+22,y+6,0),(x+80,y+6,0),(x+80,y+6,64),(x+22,y+6,64)))+"Z",'#5b5368',K,1.2,'data-f="1"')+G(kid('theo',seat=True,arm='read',bookc='#7a88a3',tx=-.2,ty=1,ex=''),a,c+18,.82)+pile(x+74,y,8,24,56,8)
    o+=w.box(x-6,y-4,64,112,64,9,'#8f7a9b','#7c6888','#efe6d6')+S.top([w.p(*q) for q in((x-6,y-4,73),(x+106,y-4,73),(x+106,y+60,73),(x-6,y+60,73))],[(*w.p(x+66,y+34,73),G(raven(0,-4,1.1),0,0))])
    a,c=w.p(x+98,y+10,73);o+=L(f"M{a} {c}v-44",K,4.6)+L(f"M{a} {c}v-44",'#b08e6f',2)+O(f"M{a} {c-44}q14 -8 30 2l-7 7l7 8q-16 -8 -30 0Z",'#a5707a',1.6)+star(a+12,c-36,4,'#efe4cf')
    w.add(x-6,x+106,y-4,y+60,o,170,2)
    S.put(48,236,tag('mousehouse',mousehouse()),60,12,1.32)
    # ----- trolley and the big globe
    S.cbox(262,722,58,26,40);tr=''
    for u,v in((266,725),(312,725),(266,744),(312,744)):a,c=w.p(u,v);tr+=dot(a,c-4,4.6,'#66636f',K,1.5)
    tr+=w.box(262,722,8,58,26,5,'#b89f88','#a48b75','#947c68');q=264
    for i in range(6):
        bw=8.4;h_=[20,25,17,23,26,19][i];c_=BC[(i*5+2)%len(BC)];tr+=w.box(q,726,13,bw,18,h_,'#efe6d6',c_,shade_(c_,-.2));q+=bw+.3
    for u,v in((262,722),(316,722),(262,744),(316,744)):tr+=w.box(u,v,8,4,4,40,'#b89f88','#a48b75','#947c68')
    tr+=w.box(262,722,48,58,26,5,'#c9b296','#a48b75','#947c68')+S.top([w.p(*t) for t in((262,722,53),(320,722,53),(320,748,53),(262,748,53))],[(*w.p(276,734,53),G(V(bk(1),90),0,-3,.8)),(*w.p(304,734,53),G(bt3(14),0,0,.9))])
    w.add(260,322,720,750,tr,90,2)
    gl=D_("M-14 0L0 -14L14 0M0 -14V-22",5)+D_("M-14 0L0 -14L14 0M0 -14V-22",2,'#b08e6f')+dot(0,-48,27,'#a9b8c9',K,2)+P("M-20 -62Q-8 -74 4 -66Q8 -54 -4 -50Q-10 -38 -18 -42Q-22 -52 -20 -62Z",'#98a791','none',0)+P("M6 -44Q20 -52 24 -42Q18 -28 8 -30Q2 -36 6 -44Z",'#98a791','none',0)+D_("M-24 -40q6 4 12 1M4 -68q8 2 12 8",1.2)+D_("M18 -74Q40 -46 12 -20",2.6,'#c2a262')+D_("M-3 -57l2 3l5 -7",1.5,'#a5606a')
    S.put(742,240,gl,90,14)
    # ----- small life
    spec=dot(-5.5,-19,6,'none','#c2a262',2)+dot(6.5,-19,6,'none','#c2a262',2)+D_("M-.5 -19h2",2,'#c2a262')
    S.put(548,668,tag('glasses',G(mon(4),0,0,1.05)+spec)+D_("M-22 -5h-13M-22 -13h-17M-20 -21h-10",1.5),50,8)
    prince=tint(frog(1),None,'#aebf9f')+tag('x','')+G(book2('#a5707a'),0,-10,.62)+heart(0,-1,.4).replace('#111','#f3eee5')
    S.put(742,346,G(tag('prince',prince),0,0,1.05),50,9)
    lb=[(70,470,G(bk(8),0,0,.95)),(438,520,G(pap(3),0,0)),(330,560,G(pap(12),0,0)),(300,610,cat_yarn()),(700,470,G(V(ow(1),160,.08),0,0)),(56,520,G(V(bk(3),150),0,0,.9,-1)),(470,240,G(bk(5),0,-14,.85)),(690,268,G(V(mon(0),60),0,0,.95)),(150,752,G(bits(5),0,0)),(356,752,G(bits(3),0,0)),(746,420,G(bt3(12),0,0)),(470,652,G(pap(5),0,0)),(610,700,G(bits(2),0,0)),(60,640,G(pap(11),0,0)),(120,300,G(V(bk(1),-140),0,-4,.9)),(96,200,G(pk(2),0,0)),(448,186,G(pap(2),0,0)),(700,440,G(bits(7),0,0)),(250,748,G(bits(11),0,0)),(446,560,G(pap(9),0,0)),(440,640,G(bits(12),0,0)),(744,560,G(V(bk(4),110,.05),0,-5,.95,-1)),(756,640,G(bits(8),0,0)),(182,640,G(pap(6),0,0)),(400,646,1),(320,166,G(cd(5),0,0)),(496,160,G(bits(0),0,0))]
    for x,y,g in lb:
        if g!=1 and w.free(x,y,6):S.put(x,y,g,60,6)
        elif g!=1:print('no room',x,y)
    # ----- the air
    f=''
    for k_,(x,y,c_) in enumerate(((560,300,'#7a88a3'),(905,330,'#a5707a'),(1040,470,'#7f8b78'),(330,470,'#8f7a9b'),(820,560,'#b59a6e'))):f+=G(bbird(c_,k_),x,y,.95,1,[-8,10,-4,6,-12][k_])
    for k_,(x,y) in enumerate(((455,420),(1000,360),(1120,560),(712,330),(250,600))):f+=G(V(fl_cd(k_),[70,150,-120,90,200][k_],.03),x,y,[1,.92,1.06,.95,1][k_])
    a,c=w.p(258,278);f+=G(P("M-52 -26Q-56 -50 0 -50Q56 -50 52 -26Q54 -6 14 -5L-18 14L-6 -5Q-54 -6 -52 -26Z",'#f6f0e5',K,2)+L("M-36 -18V-38Q-22 -40 -24 -30Q-26 -25 -36 -27M-6 -36Q-18 -40 -17 -31Q-6 -27 -7 -20Q-14 -14 -20 -20M16 -36Q4 -40 5 -31Q16 -27 15 -20Q8 -14 2 -20M22 -38H38M30 -38V-18",K,2.4),a+64,c-160,.86)
    f+=G(cloud('#8c8ba1'),110,1180)+G(cloud2('#7b7a92',2),1270,1190,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),70,170,.9)+G(tint(bat2(),'#484659'),340,130)+G(tint(bat(1.1),'#484659'),1030,90)
    f+=G(ow(2)+G(book2('#a5707a'),0,6,.7),170,330)+D_("M130 380q-12 6 -24 2t-22 5",1.1)
    f+=G(bbird('#6f8f94',2)+G(mon(3),2,-9,.8),1190,330,1.1,1,8)
    w.fg.append(f);crew();return S.finish('library')
