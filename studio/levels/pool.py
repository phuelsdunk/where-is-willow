from willow import *
WT='#a9cbd0'
def armr_():return O('M-22 2Q-30 -22 -16 -26Q-8 -30 0 -26Q10 -32 18 -24Q30 -18 22 2Q0 10 -22 2Z','#a9c0c9',1.8)+O('M-6 -26Q-14 -52 -2 -62Q10 -68 14 -56Q14 -48 6 -48Q-2 -46 4 -26Z','#d9a3b0',1.8)+dot(8,-57,1.6,K)+O('M13 -58L22 -54L14 -51Z','#5f5c69',1.2)+O('M-20 -20Q-12 -34 0 -28Q14 -34 20 -20Q0 -10 -20 -20Z','#d9a3b0',1.7)
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,52);w,r=S.w,S.r;KK=S.K;WZ=14
    ba=lambda n,**k:kid(n,**bath(n,**k))
    def wl(w,r,D):return tiles('#e3ddd6','#a9b9bd','#7f9096',crack=((90,520),(650,640),(300,690)))(w,r,D)
    S.room(wl,'#a7b5b6','#c3cfcd',edge=('#a3a9ad','#8c939b'),rock='#98a0a4',beam=('#c9c3b9','#aeb1ae','#989c9c'),lip='#e4e6e2',moon=(1290,150,50),hang=[(4,D_("M0 -8V20",1.3)+G(ringf('#a5606a','#efe8dc')+ringf('#a5606a','#efe8dc',0),0,26,.8)),(9,D_('M0 -6Q-8 10 0 24T-2 52',2)+''.join(leaf(px,py,q,'#8fa088',.8) for px,py,q in((-4,6,-70),(-1,18,60),(0,30,-60),(-2,42,70)))),(12,lantern(0,40)+D_("M0 -8V24",1.4))])
    b=''
    # tiled lower walls with a border of little waves
    for F,c in((lambda u,z,g:w.fa(u,0,z,g),'#8fadb2'),(lambda u,z,g:w.fm(0,u,z,g),'#7b999f')):
        b+=F(0,0,P(f"M0 0H{D}V-104H0Z",c,K,1.5,'data-f="1"')+D_(''.join(f"M0 -{q*26}H{D}" for q in range(1,4))+''.join(f"M{i*26} 0V-104" for i in range(1,30)),.8,shade_(c,-.22))+''.join(P(f"M{r.randrange(29)*26} -{r.randrange(4)*26}h26v-26h-26Z",shade_(c,q),'none',0,'data-f="1" opacity=".5"') for q in(.3,-.2)*13)+P(f"M0 -104H{D}V-122H0Z",'#e4ddd0',K,1.4,'data-f="1"')+D_("M0 -110"+''.join(f"q9.600 -10 19.250 0".replace('.600','.6') for _ in range(40)),2,'#6f8f94'))
    w.bg.append(b)
    # right wall: three round-topped windows, a clock, a rule board
    A_="M0 -140V-226Q38 -276 76 -226V-140Z"
    for q,u in enumerate((60,210,360)):
        sk=P("M-20 -120V-290H100V-120Z",'url(#night)','none',0,'data-f="1"')+star(16,-226,5,'#efe6cf')+star(56,-238,4,'#efe6cf')+star(40,-206,3,'#efe6cf')+[P("M-20 -140Q10 -176 40 -150T100 -160V-120H-20Z",'#565870','none',0),G(cloud('#7b7a92'),40,-176,.5),G(tint(bat(1),'#484659'),44,-196,.8)][q]
        bars=lambda c,z:L("M38 -130V-270M0 -182H76",c,z)
        w.bg.append(w.fa(u,0,0,P("M-8 -136V-228Q38 -288 84 -228V-136Z",'#c9c3b9',K,2,'data-f="1"')+recess(A_,'#93a3a6',sk+bars(K,5.4)+bars('#e4e6e2',3))))
    w.bg.append(w.fa(500,0,0,G(C(0,-206,26,'#8b9ca0',K,2)+G(C(0,-206,26,'#efe8dc',K,2)+D_("M0 -206V-222M0 -206L10 -200M0 -228v3M0 -184v-3M22 -206h-3M-22 -206h3",2),-5,5),0,0)))
    w.bg.append(w.fa(560,0,0,slab(0,-250,104,-146,4,'#efe8dc',D_("M14 -232H70M14 -214H84M14 -196H60M14 -178H88M14 -160H74",2.6,'#7a88a3')+dot(92,-232,5,'#a5606a',K,1.2)+dot(92,-196,5,'#8fa088',K,1.2)+G(tent(20),94,-154,.8),sh=1)))
    S.shadeup()
    # ----- the pool
    hole=Polygon([(200,214),(676,214),(676,470),(560,600),(200,600)]).buffer(16).buffer(-6);hp=S.proj(hole).simplify(.8);wa=translate(hp,0,WZ).intersection(hp)
    b=P(geo(hp.buffer(9)),'#efe8dc',K,2,'data-f="1"')+P(geo(hp),'#7f9ea6',K,2,'data-f="1"')+D_(''.join("M%.1f %.1fv14"%w.p(200+i*26,208) for i in range(1,19))+''.join("M%.1f %.1fv14"%w.p(194,214+i*26) for i in range(15)),.9,'#5f7f88')
    b+=P(geo(wa),WT,K,1.4,'data-f="1"')+P(geo(wa.difference(translate(wa,14,10))),'#6f98a4','none',0,'data-f="1" opacity=".5"')
    for _ in range(64):
        x,y=r.uniform(215,660),r.uniform(228,590)
        if hole.contains(Point(x,y).buffer(24)):X,Y=w.p(x,y,-WZ);q=r.uniform(9,22);b+=D_(f"M{X-q:.0f} {Y:.0f}q{q/2:.0f} -5 {q:.0f} 0t{q:.0f} 0",1.5,r.choice(['#d3e6e8','#d3e6e8','#86b0b8']))
    # something large rests on the ground
    X,Y=w.p(330,420,-WZ);b+=P(f"M{X-120} {Y+6}Q{X-60} {Y-44} {X+40} {Y-34}Q{X+130} {Y-30} {X+150} {Y+8}Q{X+190} {Y-14} {X+206} {Y+10}Q{X+176} {Y+16} {X+160} {Y+22}Q{X+80} {Y+54} {X-20} {Y+48}Q{X-110} {Y+40} {X-120} {Y+6}Z",'#6f98a4','none',0,'opacity=".42"')+dot(X-70,Y+2,9,'#e6efe9','none',0,6).replace('/>',' opacity=".6"/>')+dot(X-68,Y+3,3,'#55717c')
    w.bg.append(b)
    def sw(n,x,y,cut,add='',pre='',sc=1,h=130,raw=None,wd=24,**k):
        g=pre+(raw or ba(n,nosh=1,**k))+add;S.put(x,y,G(cutw(g,cut,wd,'#dceaec'),0,cut+WZ),h,12,sc,shadow=0)
    def fl_(x,y,g,h=60,rr=14,sc=1):S.put(x,y,G(D_("M-30 4Q0 16 30 4",1.6,'#dceaec')+g,0,WZ),h,rr,sc,shadow=0)
    # ----- bathing cabins on the left wall
    cc=[('#a5707a','#efe4d8'),('#7a88a3','#efe8dc'),('#c2a262','#f3ece0'),('#8f7a9b','#efe4d8'),('#7f9470','#f0ead8')]
    for i in range(5):
        y0=44+i*74;c1,c2=cc[i];S.cbox(0,y0,48,68,120);g=w.box(0,y0,0,48,68,118,c1,shade_(c1,-.12),c2)
        st=''.join(P(f"M{q*13.6+.1:.1f} 0h6.8v-118h-6.8Z",c1,'none',0,'data-f="1"') for q in range(5));dr=[P("M14 0V-88Q34 -102 54 -88V0Z",'#c9a884',K,1.7,'data-f="1"')+dot(48,-44,2.2,'#c2a262',K,1)+[star(34,-72,6,'#8b6f5e'),heart(34,-72,.8).replace('#111','#a5606a'),dot(34,-72,6,'#e6efe9',K,1.4),P("M37 -80A8 8 0 1 0 41 -66A9 9 0 0 1 37 -80Z",'#8b6f5e','none',0),flw(34,-72,7,'#b98b9c')][i]]
        if i==1:dr=[recess("M14 0V-88Q34 -102 54 -88V0Z",'#8d7564',P("M-20 30V-130H90V30Z",'#5b5368','none',0)+G(''.join(dot(x,y,4.4,'#f0dfa6',K,1)+dot(x+1,y,1.7,K) for x,y in((14,-52),(27,-52),(18,-26),(30,-26))),0,0),8)]
        if i==3:dr+=[G(tube("M0 0V14",'#8fa088',8)+tube("M14 0V14",'#8fa088',8),24,-8)*0]
        g+=w.fm(48,y0,0,st+dr[0]+L("M0 0H68V-118H0Z",K,2))
        rt=w.p(24,y0+34,146);qs=[w.p(*q) for q in((52,y0-4,116),(52,y0+72,116),(-2,y0+72,116),(-2,y0-4,116))]
        g+=P(f"M{qs[1][0]:.0f} {qs[1][1]:.0f}L{rt[0]:.0f} {rt[1]:.0f}L{qs[2][0]:.0f} {qs[2][1]:.0f}Z",shade_(c1,.1),K,2)+P(f"M{qs[0][0]:.0f} {qs[0][1]:.0f}L{rt[0]:.0f} {rt[1]:.0f}L{qs[1][0]:.0f} {qs[1][1]:.0f}Z",c1,K,2)+G([dot(0,-5,5,'#c2a262',K,1.4),O("M0 0V-22L16 -16L0 -10Z",'#c2a262',1.5),star(0,-7,8,'#e8dfb9'),dot(0,-5,5,'#efe4d8',K,1.4),O("M0 0V-22L-16 -16L0 -10Z",'#a5606a',1.5)][i],*rt)
        w.add(0,48,y0,y0+68,g,190,1)
    a,c=w.p(48,44+3*74+34,0);w.add(50,60,300,304,G(O("M-16 6q-6 -3 0 -8l8 -3l3 9Z",'#8fa088',1.5)+O("M8 11q-6 -3 0 -8l8 -3l3 9Z",'#8fa088',1.5),a+6,c+1)*0+'<g/>',10,0)
    # ----- slide with a queue
    sx,sy=632,30;S.cbox(sx,sy,54,64,130);tw=''
    for u,v in((sx,sy),(sx+48,sy),(sx,sy+58),(sx+48,sy+58)):tw+=w.box(u,v,0,6,6,126,'#c9b79f',W1,W2)
    tw+=w.poly([(sx+54,sy+62,20),(sx+54,sy+2,110)],'none',K,5)+w.poly([(sx+54,sy+62,20),(sx+54,sy+2,110)],'none',W1,2.4)+w.box(sx-3,sy-3,126,60,70,7,'#d3c2ab',W1,W2)
    a,c=w.p(sx+27,sy+34,133);tw+=G(ba('gus',arm='up',mood='joy',mouth='grin',nosh=1,tx=-.3,ty=.4),a,c)
    w.add(sx-3,sx+57,sy-3,sy+67,tw,300,2)
    n=14;pr=[(sy+66+i*(236-sy-66)/n,128*(1-(i/n))**1.5-WZ*(i/n)) for i in range(n+1)];x0,x1=sx+6,sx+48;q=lambda u,j,dz=0:w.p(u,pr[j][0],pr[j][1]+dz);ln=lambda pts:"M"+"L".join("%.1f %.1f"%p for p in pts)
    R_=range(n+1);sl=P(ln([q(x1,j) for j in R_]+[q(x1,j,-9) for j in reversed(R_)])+"Z",'#7a6f8c',K,1.8,'data-f="1"')+P(ln([q(x0,j) for j in R_]+[q(x1,j) for j in reversed(R_)])+"Z",'#b3a2c0',K,2,'data-f="1"')+P(ln([q(x0+14,j) for j in R_]+[q(x1-12,j) for j in reversed(R_)])+"Z",'#cfe2e6','none',0,'data-f="1" opacity=".8"')
    rail=lambda u:L(ln([q(u,j,12) for j in R_]),K,6)+L(ln([q(u,j,12) for j in R_]),'#8f7a9b',3)+D_(''.join("M%.1f %.1fL%.1f %.1f"%(*q(u,j),*q(u,j,12)) for j in range(0,n+1,2)),1.6)
    a,c=q((x0+x1)/2,6);pu=G(sitk('puffs',ln=10,arm='up',mood='joy',mouth='grin',tx=-.35,ty=.5,**bath('puffs')),a,c+2)
    w.add(sx+4,sx+52,sy+68,236,sl+rail(x0)+pu+rail(x1),200,1);S.FS.append(Polygon([w.p(sx,100),w.p(sx+48,100),w.p(sx+48,208),w.p(sx,208)]))
    a,c=w.p(712,60);S.cbox(706,50,6,24,10);ld=L("M-12 0V-134M12 0V-134",K,5.6)+L("M-12 0V-134M12 0V-134",W1,2.6)+''.join(L(f"M-12 {-14-i*18}H12",K,4.6)+L(f"M-12 {-14-i*18}H12",'#c9a884',2) for i in range(7));S.put(712,62,ld+G(ba('climb',view='b',arm='up',tx=-.3,nosh=1),0,-34,.94),190,9)
    # ----- in the water
    sw('willow',556,316,74,raw=tag('willow',WIL('walk')),wd=30)
    sw('pippa',616,404,56,arm='down',mood='calm',mouth='o',tx=.5,ty=.3,fx=['freckles','round'],add=''.join(dot(x,y,q,'#e6eef0',K,1.2) for x,y,q in((-30,-62,4),(34,-60,5),(26,-52,3),(-24,-50,3)))+''.join(D_(f"M{x} {y}q-6 -8 0 -16t0 -14",2,'#e6eef0') for x,y in((-36,-78),(38,-82),(0,-138))))
    fl_(268,376,lily('#8fa088',1));fl_(236,440,lily('#9fb08d'));sw('moss',252,404,50,arm='show',mood='calm',mouth='smile',tx=.6,ty=.5,ex='',add=G(tint(frog(),None,'#aebf9f'),30,-60,.8))
    j=ringf('#c2a262','#efe8dc',0);S.put(262,268,G(j,0,WZ-2,1.35)+G(cutw(ba('juniper',arm='rail',nosh=1,mood='happy',mouth='grin',tx=.6,ty=-.1),46,1,'#dceaec'),0,46+WZ-4)+G(ringf('#c2a262','#efe8dc'),0,WZ-2,1.35)+D_("M-40 22Q0 38 40 22",1.6,'#dceaec'),130,16,shadow=0)
    stf=O(''.join(f"{'M' if i==0 else 'L'}{(62 if i%2==0 else 30)*math.sin(i*.6283):.1f} {-(62 if i%2==0 else 30)*.5*math.cos(i*.6283):.1f}" for i in range(10))+"Z",'#d9c48e',2.2)
    fl_(530,424,stf+G(sitk('nova',ln=6,sp=5,arm='down',ex='',mouth='o',tx=.4,ty=-.95,nosh=1,**bath('nova')),0,-3),130,24)
    sw('otis',346,552,58,arm='up',tx=.3,ty=.1,add=L("M27 -96V-138Q27 -146 36 -146",K,8)+L("M27 -96V-138Q27 -146 36 -146",'#a5606a',4.4))
    X=G(tent(150,'#7a6f8c',1),0,8)+G(G(ba('spike',arm='up',mood='shock',mouth='o',nosh=1,tx=.2),0,0,.94,1,152),-2,-184)+L("M-22 -128Q-6 -114 8 -126",K,14)+L("M-22 -128Q-6 -114 8 -126",'#7a6f8c',10)
    fl_(420,470,X+D_("M-20 10Q0 20 22 10",2,'#dceaec'),240,14);fl_(372,440,G(tent(70,'#8a7a92',1,-1),0,6),90,10);fl_(478,520,G(tent(56,'#7a6f8c'),0,6),80,10)
    fl_(262,528,G(duck('#d9bf6a',2.1),0,4)+G(sitk('cloud',ln=8,sp=6,arm='cheer',mood='joy',mouth='grin',tx=-.5,ty=0,**bath('cloud')),-10,-28),150,26)
    ball=dot(0,0,15,'#efe8dc',K,2)+P("M0 -15Q-14 0 0 15Q-6 0 0 -15Z",'#a5606a',K,1.2)+P("M0 -15Q14 0 0 15Q20 8 13 -8Z",'#7a88a3',K,1.2)
    sw('hood',372,352,50,arm='up',tx=.8,ty=-.55,mood='happy',mouth='o');sw('snow',444,392,50,arm='up',tx=-.7,ty=-.5,mood='joy',mouth='grin');w.fg.append(G(ball,*w.p(400,360,132)))
    S.put(334,256,G(kid('isolde',arm='up',mood='happy',mouth='smile',tx=-.6,ty=.3,ex='')+D_("M-20 6Q0 14 20 6M-28 9Q0 24 28 9",1.6,'#dceaec'),0,WZ-2),150,12,shadow=0)
    USED.append('legs');fl_(350,500,G(tag('legs0',TIGHTS()),0,2,1.05)+D_("M-24 2Q0 16 24 2M-32 6Q0 26 32 6",1.8,'#dceaec')+D_("M-24 -10l-8 -8M24 -12l8 -8M-4 -30l-2 -8",1.8,'#e6eef0'),60,12)
    isl=O("M-52 0Q-50 -16 0 -18Q50 -16 52 0Q46 14 0 16Q-46 14 -52 0Z",'#d9b9a0',2)+O("M-46 -3Q-40 -17 0 -18Q42 -17 46 -3Q38 3 28 -1Q16 6 6 1Q-8 8 -18 1Q-32 5 -46 -3Z",'#c9a3b0',1.6)+''.join(D_(f"M{x} {y}l4 2",2.4,c) for x,y,c in((-30,-9,'#efe4d8'),(-16,-13,'#c2a262'),(20,-12,'#8fa088'),(32,-7,'#efe4d8'),(-34,-2,'#8fa3c4'),(16,-3,'#a5606a')))
    fl_(560,520,isl+G(guitarist(tx=-.3,ty=.1,nosh=1,**bath('hood',c=('#66708a','#efe8dc',''),lc='#ab8a72',shoe='#ab8a72')),0,-4),150,24)
    for i,(x,y) in enumerate(((282,470),)):pass
    sw('dance',308,456,42,arm='up',tx=-.4,ty=-.7,mood='joy',mouth='grin',pre='');S.put(222,500,G(cutw(skel2("M-8 -61Q-24 -68 -26 -88","M8 -61Q24 -68 26 -88"),42,22,'#dceaec'),0,42+WZ),130,11,shadow=0)
    S.put(652,306,G(G(sitk('bowl',ln=8,arm='cross',mood='joy',mouth='grin',tx=.3,**bath('bowl')),0,0,1,1,-14),0,-128)+D_("M-26 -66l-4 12M0 -60v12M24 -66l4 12",1.8),240,10,shadow=1)
    # ----- riddle things in the water
    fin=O("M-15 4Q-10 -30 12 -38Q6 -16 17 4Z",'#8b98a6',1.9)+D_("M6 -26q-4 10 -2 18",1.2);fl_(562,244,tag('fin',G(mon(4),0,3,1.0)+G(fin,0,-19,.86)+D_("M-18 -14Q0 -8 18 -14",2,'#a5606a')),60,10)
    fl_(616,330,tag('bottle',G(bottle_msg(),0,0,1.15)),30,9)
    # ----- on the edge
    S.put(238,206,sitk('bun',ln=20,arm='read',bookc='#c2a262',mood='calm',mouth='o',tx=.1,ty=.9,**bath('bun')),130,9,shadow=0)
    KK('pony',156,330,arm='hip',mood='sad',mouth='wobble',tx=-.3,ty=.9,fn=ba);KK('theo',116,432,arm='down',tx=-.6,ty=.7,ex='',mood='calm',mouth='flat',fn=ba,add=O("M-17 -72Q0 -60 17 -72L20 -62Q0 -48 -20 -62Z",'#a9b3c8',1.6)+O("M10 -62L19 -64L22 -38L12 -36Z",'#a9b3c8',1.6)+D_("M12 -42l9 -2",1.4,'#efe8dc'))
    # ----- diving board: Barty and gravity
    S.cbox(444,118,40,36,58);bd=w.box(444,118,0,40,36,54,'#b9c3c4','#9aa7aa','#86949a')+w.box(454,122,56,20,200,5,'#efe4d8','#c9b79f',W2);a,c=w.p(464,300,61)
    par=L("M24 -72L30 -150",K,4)+L("M24 -72L30 -150",'#b08e6f',1.8)+O("M-20 -134Q-10 -172 32 -172Q74 -170 80 -132Q66 -140 56 -133Q44 -142 31 -134Q18 -142 6 -135Q-6 -142 -20 -134Z",'#5f5c69',2)+D_("M32 -172Q14 -156 6 -135M32 -172Q50 -156 56 -133M32 -172v-7",1.4)
    bd+=G(ba('barty',arm='wave',mood='shock',mouth='wobble',nosh=1,tx=-.4,ty=.9,ex='')+G(par,0,-16),a,c)+D_(f"M{a-16} {c+8}q3 5 0 9M{a+14} {c+9}q3 5 0 9",1.5);w.add(444,484,118,322,bd,320,1);S.FS.append(Polygon([S.pt(u,v,56) for u,v in((454,122),(474,122),(474,206),(454,206))]))
    # ----- the corner with balls and a bench
    bb=lambda a,b,s_:G(ball.replace('#a5606a',a).replace('#7a88a3',b),0,-14,s_)
    S.put(112,96,bb('#c2a262','#8f7a9b',1.1)+bb('#7f9470','#b98b9c',.9).join(['<g transform="translate(26 6)">','</g>'])+bb('#6f8f94','#cf9468',.7).join(['<g transform="translate(-20 9)">','</g>']),50,16)
    S.solid(98,196,30,96,20,W1,W1,W2,[(14,22,G(P("M-14 0V-8Q0 -14 14 -8V0Q0 5 -14 0Z",'#efe8dc',K,1.5)+P("M-14 -6V-14Q0 -20 14 -14V-6Q0 -1 -14 -6Z",'#a9c0c9',K,1.5)+P("M-14 -12V-20Q0 -26 14 -20V-12Q0 -7 -14 -12Z",'#c9a3b0',K,1.5),0,0)),(16,74,G(bt3(15),0,0))],hh=60)
    S.put(566,96,G(armr_(),0,0),60,14)
    # ----- lifeguard
    x,y=104,560;ch=''
    for u,v in((x,y),(x+40,y),(x,y+36),(x+40,y+36)):ch+=w.box(u,v,0,6,6,96,W1,W1,W2)
    ch+=w.box(x-4,y-4,92,54,50,7,'#efe4d8','#a5707a','#8f5e68')+w.poly([(x+46,y+42,24),(x+46,y+2,24)],'none',K,4)+w.poly([(x+46,y+42,54),(x+46,y+2,54)],'none',K,4)
    T=''
    tg=stu(dict(of='bath',c=('#7a6f8c','#efe8dc',''),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='bored',mouth='o',arm='nose',fx=['cateye'],tx=.8,ty=.3,lash=1,ex=''))
    a,c=w.p(x+20,y+20,103);ch+=dot(a,c-1,19,SHC,'none',0,7).replace('/>',' opacity=".34"/>')
    ch+=G(tg,a,c)+G(witchhat('#7a6f8c','#e8dfb9'),a+2,c)+G(dot(0,0,4,'#c2a262',K,1.4)+O("M0 -3h9v5h-9Z",'#c2a262',1.3),a+12,c-74)
    S.cbox(x,y,46,42,96,legs=1);w.add(x-4,x+50,y-4,y+46,ch,260,2);a,c=w.p(x+48,y+40,30)
    # ----- front deck
    def lounger(x,y,c1,items=''):
        S.cbox(x,y,96,40,16);g=''
        for u,v in((x+4,y+2),(x+84,y+2),(x+4,y+32),(x+84,y+32)):g+=w.box(u,v,0,6,6,14,W1,W1,W2)
        g+=w.box(x+28,y,14,68,40,5,c1,shade_(c1,-.15),shade_(c1,-.25))+w.poly([(x+28,y,19),(x+28,y+40,19),(x-8,y+40,50),(x-8,y,50)],shade_(c1,.12))+D_(''.join("M%.0f %.0fL%.0f %.0f"%(*w.p(x+u,y+1,19),*w.p(x+u,y+39,19)) for u in(42,58,74,88)),2.4,'#efe8dc');return g+items
    a,c=w.p(300,686,24);w.add(262,362,662,706,lounger(264,664,'#8fa3c4',G(G(ba('yawn',mood='sleep',mouth='o',arm='sit',nosh=1),0,0,.94,1,-62),a+62,c+26)+zzz(a+4,c-48)),100,2)
    S.put(388,694,tag('crab',G(crab(),0,0,1.05))+D_("M-26 -20l-6 -5M-28 -12h-8",1.6),40,8)
    tw_=lambda x,y,c1:w.fl(x,y,P("M-44 -24H44V24H-44Z",c1,K,1.7,'data-f="1"')+D_("M-30 -24V24M30 -24V24",3.4,'#efe8dc')+D_("M-44 -18h-5M-44 -8h-5M-44 2h-5M-44 12h-5M44 -18h5M44 -8h5M44 2h5M44 12h5",1.3))
    w.bg.append(tw_(480,690,'#a5838f')+tw_(720,280,'#8fa088')+tw_(150,470,'#c2a262'))
    S.put(468,684,G(O("M-18 0Q-22 -20 0 -22Q22 -20 18 0Q0 6 -18 0Z",'#c9a86f',1.7)+D_("M-12 -20Q0 -40 12 -20",2.4)+O("M-8 -20l3 -9l7 2l1 8Z",'#a5707a',1.4)+D_("M-16 -10Q0 -4 16 -10",1.4),0,0),50,9)
    # skeleton sells eyeball ice cream
    x,y=536,676;S.cbox(x,y,76,40,60);ct=''.join(G(dot(0,0,15,'#66636f',K,2.2)+dot(0,0,9,'#a9a6ad',K,1.4)+D_("M0 -9V9M-9 0H9",1.4),*w.p(x+u,y+42,14)) for u in(16,62))
    ice=lambda c1,c2='':O("M-5 -8L0 6L5 -8Z",'#d9b98a',1.4)+dot(0,-12,6.6,c1,K,1.5)+(dot(0,-21,5.6,c2,K,1.4) if c2 else '')
    ctg=w.box(x,y,16,76,40,44,'#e4ddd0','#b98b9c','#a5788a')+ct+w.fa(x,y+40,16,D_("M0 -12H76",5,'#efe8dc')+dot(38,-28,8,'#efe8dc',K,1.5)+dot(38,-28,3.6,'#7a88a3',K,1)+dot(38,-28,1.4,K))+S.top(S.quad(x,y,76,40,60),[(*w.p(x+16,y+20,60),G(ice('#dfe6da'),0,-4)),(*w.p(x+34,y+22,60),G(bt3(5),0,0,.9)),(*w.p(x+60,y+18,60),G(ice('#c9a3b0','#b9c9a4'),0,-4))])
    pl_=w.p(x+68,y+6,60);ctg+=L(f"M{pl_[0]} {pl_[1]}v-92",K,5)+L(f"M{pl_[0]} {pl_[1]}v-92",'#efe8dc',2.4)+G(O("M-52 0Q-44 -34 0 -36Q44 -34 52 0Q42 -7 34 0Q25 -8 17 0Q8 -8 0 0Q-8 -8 -17 0Q-25 -8 -34 0Q-42 -7 -52 0Z",'#efe4d8',2)+P("M0 -36Q-26 -26 -34 0Q-25 -8 -17 0Q-12 -24 0 -36ZM0 -36Q10 -22 17 0Q25 -8 34 0Q26 -26 0 -36Z",'#b98b9c',K,1.3),pl_[0],pl_[1]-88)
    S.put(582,660,G(skel2("M-8 -61Q-20 -52 -14 -44","M8 -61Q24 -60 28 -74")+G(ice('#8fa3c4'),28,-78),0,0),140,10);w.add(x,x+76,y,y+40,ctg,170,2)
    KK('locs',522,748,view='b',tx=.4,arm='wave',fn=ba);KK('bob',586,752,view='b',tx=-.2,arm='down',fn=ba)
    S.put(652,738,tag('poe',raven(0,-4,1.15)+G(ice('#c9a3b0','#efe4cf'),30,-16,.95,1,24)),40,9)
    # Ines improves the stone lion
    li=stone_lion()
    S.solid(716,520,36,36,30,'#c3bcb8','#aea4a4','#948b92',[(18,18,li)],hh=110)
    KK('ines',692,572,arm='none',tx=.6,ty=-.35,mood='sly',mouth='tongue',fn=ba,add=tube("M-11 -62Q-20 -54 -20 -40",spec('ines')['c'][0])+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -62 32 -78",spec('ines')['c'][0])+L("M29 -76L42 -90",K,4)+L("M29 -76L42 -90",'#c9a86f',1.8)+L("M42 -90l3 -4",'#5f64a6',4)+dot(32,-78,4.1,'#cfa184',K,1.8))
    # the cat that did not want to swim
    X,Y=549,888;cc='#c9a07c';ct=O("M-19 -6Q-24 -30 -8 -33H8Q24 -30 19 -6Z",cc,1.9)+O("M-10 -4Q-11 -22 0 -24Q11 -22 10 -4Z",'#efe0cc',1.3)+D_("M-20 -24l7 2M-21 -17l7 1M20 -24l-7 2M21 -17l-7 1",2,'#a87c58')
    ct+=O("M-21 -44L-23 -66L-9 -58H9L23 -66L21 -44Q21 -28 0 -28Q-21 -28 -21 -44Z",cc,2)+P("M-19 -57L-19.500 -61L-13 -57ZM19 -57L19.500 -61L13 -57Z",'#d9a3b0','none',0)+D_("M-5 -57v6M0 -58v7M5 -57v6",2,'#a87c58')
    ct+=dot(-8.5,-43,4.4,'#e8dc9a',K,1.4)+dot(8.5,-43,4.4,'#e8dc9a',K,1.4)+dot(-9.5,-41.500,2,K)+dot(7.500,-41.500,2,K)+P("M-14 -49.500L-4 -46V-45.500L-13.500 -44ZM14 -49.500L4 -46V-45.500L13.500 -44Z",cc,'none',0)+D_("M-14 -49L-4 -45M14 -49L4 -45",2)+O("M-2.500 -38h5l-2.500 3Z",'#a5606a',1)+D_("M-5 -31q5 -4 10 0M-12 -37l-11 -2M-12 -34l-11 1M12 -37l11 -2M12 -34l11 1",1.4)
    ct+=tube("M-15 -20Q-24 -16 -23 -7",cc,8)+tube("M15 -20Q24 -16 23 -7",cc,8)
    cr=ringf('#8f7a9b','#efe8dc',0);cf=ringf('#8f7a9b','#efe8dc')
    w.fg.append(D_(f"M{X-38} {Y+4}q8 15 36 16M{X+38} {Y+5}q-5 11 -20 14M{X-43} {Y-3}q-3 4 0 8",1.8,'#e3f0f2')+tag('cat',G(cr,X,Y,1.3)+G(ct,X,Y+5,.72)+G(cf,X,Y,1.3)))
    S.put(176,602,tag('duck',G(duck('#d9bf6a',.78),0,0)+G(O("M-9 0Q0 4 9 0L8 -6Q0 -10 -8 -6Z",'#efe8dc',1.4)+O("M-8 -1Q2 4 12 1L9 -2Z",'#5f6590',1.2)+star(0,-4,2.4,'#c2a262'),4,-23)),40,8)
    S.put(116,470,G(bt3(14),0,0),30,7)
    st5=starfish()
    w.bg.append(w.fm(0,520,150,tag('starfish',G(st5,0,0,1.35))));w.bg.append(w.fm(0,600,0,G(ringf('#a5606a','#efe8dc',0)+ringf('#a5606a','#efe8dc'),0,-176,1.5)*0+C(0,-176,30,'#a5606a',K,2)+C(0,-176,15,'#a7b5b6',K,2)+''.join(P(f"M{30*math.cos(a-.25):.1f} {-176+30*math.sin(a-.25):.1f}L{30*math.cos(a+.25):.1f} {-176+30*math.sin(a+.25):.1f}L{15*math.cos(a+.25):.1f} {-176+15*math.sin(a+.25):.1f}L{15*math.cos(a-.25):.1f} {-176+15*math.sin(a-.25):.1f}Z",'#efe8dc',K,1.2) for a in(.78,2.35,3.93,5.5))))
    for u,g in((470,G(O("M-14 0Q-18 -34 0 -40Q18 -34 14 0Q0 6 -14 0Z",'#8fa3c4',1.7)+D_("M-12 -10H12M0 -40v-8",1.6),0,0)),(680,G(O("M-13 2V-50H13V2Q0 8 -13 2Z",'#c9a3b0',1.7)+D_("M-13 -40H13M-13 -6H13",2.6,'#efe8dc')+D_("M0 -50v-8",1.6),0,0)),(724,G(O("M-14 0V-56H14V0Q0 6 -14 0Z",'#d9c48e',1.7)+star(0,-28,7,'#efe8dc')+D_("M0 -56v-8",1.6),0,0))):w.bg.append(w.fm(0,u,130,g+dot(0,-62 if u>470 else -48,2.6,'#77737f',K,1.2)))
    S.bits_([(70,430,G(bits(11),0,0)),(90,700,G(cat_loaf('#5f5c69','#4a4753'),0,0)),(200,740,G(pk(2),0,0)),(740,330,G(bk(3),0,0)),(744,120,G(bt3(3),0,0)),(580,110,G(bits(6),0,0)),(740,470,G(fr(1),0,0)),(560,150,G(bits(3),0,0)),(400,748,G(mon(3),0,-2)),(736,744,G(V(ow(0),30,-.05),0,0)),(744,640,G(bits(7),0,0)),(150,130,G(mon(0),0,0)),(400,130,G(fr(0),0,0)),(250,110,G(cat_yarn(),0,0)),(180,690,G(bits(1),0,0)),(500,752,G(mon(2),0,0)),(36,740,G(bt3(8),0,0)),(330,740,G(pap(6),0,0))])
    f=G(cloud('#8c8ba1'),110,1180)+G(cloud2('#7b7a92',2),1270,1190,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),70,170,.9)+G(tint(bat2(),'#484659'),340,130)+G(tint(bat(1.1),'#484659'),1030,90)+G(ow(2),180,340)
    for i,(x,y) in enumerate(((560,420),(840,430),(1080,560),(110,470))):f+=G(V(fl_cd(i),[40,160,-90,80][i],.03),x,y)
    w.fg.append(f);crew();return S.finish('pool')
