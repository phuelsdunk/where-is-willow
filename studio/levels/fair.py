from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,88,58);w,r=S.w,S.r;KK=S.K
    way=LineString([(400,770),(410,600),(440,470),(560,420),(770,410)]).buffer(40).union(LineString([(410,560),(280,480),(120,470),(0,500)]).buffer(34)).union(LineString([(440,470),(470,300),(560,200)]).buffer(34)).buffer(14).buffer(-14)
    S.land('#8f9f8c',('#84685a','#6e5950'),blobs=['#7f8f72','#a5b096','#8c9a86','#a09a82'],tuft='#65755a',lip='#74856c',moon=(1210,120,52),path=way,pc=('#cbb79c','#dccbb2','#b8a58a'),ntuft=210,
        side=[(110,G(bt3(10),0,40)),(300,D_("M0 8Q-6 20 2 30T-2 50M2 24q8 4 10 12",2.4,'#5f5049')),(470,G(skull3(),0,46,1.05,1,-14)),(640,G(bits(6),0,38))],side2=[(90,D_("M0 8Q8 18 0 30T4 52",2.4,'#5f5049')),(300,G(bits(4),0,42)),(520,G(boot2(0,0,'#8b7868'),0,40,1.4))],
        hang=[(3,D_("M0 -8V16",1.3)+G(balloon('#a5707a',1,0),0,52)),(8,D_("M0 -6Q-6 14 2 30",2.4,'#7d6a5e')),(12,lantern(0,40)+D_("M0 -8V24",1.4))])
    # ----- ferris wheel in the left corner
    cx,cy,R=0,-196,150;cl=['#a5707a','#7a88a3','#c2a262','#7e9181','#8f7a9b','#cf9468','#6f8f94','#b98b9c'];sp='';ri='';cab=''
    who={0:('locs',dict(arm='up',mood='joy',mouth='grin')),2:('bob',dict(arm='cheer',mood='shock',mouth='wobble')),6:('nova',dict(arm='show',mood='happy',mouth='o',ty=-.9,tx=.3)),5:('isolde',dict(arm='wave',mood='joy',mouth='smile',ex=''))}
    P8=[(R*math.cos(math.radians(22+i*45)),cy+R*math.sin(math.radians(22+i*45))) for i in range(8)]
    stn=L("M-6 -196L-74 14M6 -196L70 14",K,13)+L("M-6 -196L-74 14M6 -196L70 14",'#a08672',8)+L("M-52 -50H50",K,9)+L("M-52 -50H50",'#a08672',5)
    for off in(-9,7):ri+=C(off,cy,R,'none',K,8)+C(off,cy,R,'none','#d3c2ab' if off>0 else '#a08a6c',4)+''.join(D_(f"M{off} {cy}L{off+(x-cx):.0f} {y:.0f}",4)+D_(f"M{off} {cy}L{off+(x-cx):.0f} {y:.0f}",1.6,'#d3c2ab') for x,y in P8)
    for i,(x,y) in enumerate(P8):
        c=cl[i];p=''
        if i in who:n,k=who[i];p=G(kid(n,seat=True,nosh=1,**k),0,46,.78)
        cab+=G(D_("M0 0V8",3)+O("M-26 26Q0 -4 26 26Z",shade_(c,.2),1.8)+D_("M-22 24V42M22 24V42",2.4)+p+O("M-26 38H26Q26 62 12 64H-12Q-26 62 -26 38Z",c,2)+D_("M-24 46H24",2,shade_(c,.45))+[star(0,55,5,'#efe6cf'),heart(0,54,.8).replace('#111','#efe8dc'),dot(0,55,4,'#efe8dc'),flw(0,55,4.4,'#efe8dc',c)][i%4],x,y)
        ri+=dot(x,y,4,'#f0d79a',K,1.3)
    fw=stn+ri+dot(0,cy,15,'#c2a262',K,2)+star(0,cy,9,'#8a4f5c')+cab+O("M-86 16H82L76 4H-80Z",'#8b7868',2)
    a,c=w.p(92,254);S.cast(stn,a,c);w.add(40,120,190,330,G(fw,a,c,1.0),400,2)
    # ----- the carousel
    X,Y=250,96;a,c=w.p(X,Y+40);RX,RY=150,72;c1,c2='#a5606a','#efe4d0'
    pl=P(f"M{-RX} -16V0"+"".join(f"L{RX*math.cos(math.pi*(1-i/30)):.1f} {RY*math.sin(math.pi*i/30):.1f}" for i in range(31))+"V-16Z",'#8f7a9b',K,2.2)+dot(0,-16,RX,'#d9c9ae',K,2.2,RY)+dot(0,-16,RX*.86,'none','#b59f86',1.3,RY*.86)+''.join(dot(RX*math.cos(q),-7+RY*math.sin(q),3.6,'#f0d79a',K,1.1) for q in[math.radians(12+i*13) for i in range(13)])
    HS=[(200,'#efe4d8','#7a88a3',None),(250,'#c9a884','#8a4f5c',None),(318,'#8d8590','#d9b06a','W'),(20,'#d9b9b4','#6f8f94',None),(70,'#a9b8a4','#c2a262','puffs'),(128,'#cfd3da','#8f7a9b','dance'),(172,'#b98a6c','#5f6590',None)]
    pole=lambda x,y:L(f"M{x:.0f} {y:.0f}V-206",K,5.4)+L(f"M{x:.0f} {y:.0f}V-206",'#d9b06a',2.8)
    items=[(0,O("M-26 -10V-200H26V-10Q0 2 -26 -10Z",'#c9a3b0',2)+''.join(O(f"M{x} -60a9 14 0 1 1 18 0v16h-18Z",'#dfe9ee',1.4)+O(f"M{x} -130a9 14 0 1 1 18 0v20h-18Z",'#c2a262',1.4) for x in(-21,3))+D_("M-26 -90Q0 -80 26 -90M-26 -164Q0 -154 26 -164",3,'#c2a262'))]
    for i,(q,hc_,mc,rd) in enumerate(HS):
        x,y=RX*.74*math.cos(math.radians(q)),-16+RY*.74*math.sin(math.radians(q));h=[34,46,6,42,36,48,40][i];g=pole(x,y)+dot(x,y,5,'#c2a262',K,1.4,3)
        hs=carousel_horse(hc_,mc,-1 if q>180 else 1)
        if rd=='W':rg=tag('willow',G(WIL('walk'),0,38,.86));g+=G(rg+hs,x,y-h)
        elif rd:g+=G(hs+G(sitk(rd,ln=16,arm='up' if rd=='puffs' else 'wave',mood='joy',mouth='grin',tx=.5 if q<90 else -.5),-2,-20,.86),x,y-h)
        else:g+=G(hs,x,y-h)
        items.append((y+16,g))
    n=12;rf='';ed=[(RX*1.1*math.cos(math.radians(180-i*180/n)),-206+RY*.8*math.sin(math.radians(180-i*180/n))) for i in range(n+1)];bk_=[(RX*1.1*math.cos(math.radians(-i*180/n)),-206+RY*.8*math.sin(math.radians(-i*180/n))) for i in range(n+1)]
    for i in range(n):rf+=P(f"M0 -330L{ed[i][0]:.1f} {ed[i][1]:.1f}L{ed[i+1][0]:.1f} {ed[i+1][1]:.1f}Z",c1 if i%2 else c2,K,1.5,'data-f="1"')
    for i in range(n):rf+=P(f"M{ed[i][0]:.1f} {ed[i][1]:.1f}L{ed[i+1][0]:.1f} {ed[i+1][1]:.1f}v16Q{(ed[i][0]+ed[i+1][0])/2:.1f} {(ed[i][1]+ed[i+1][1])/2+32:.1f} {ed[i][0]:.1f} {ed[i][1]+16:.1f}Z",c2 if i%2 else c1,K,1.5)+dot((ed[i][0]+ed[i+1][0])/2,(ed[i][1]+ed[i+1][1])/2+11,3.4,'#f0d79a',K,1)
    rf+=D_("M0 -330V-352",2.4)+O("M0 -352Q14 -360 26 -350Q14 -346 0 -338Z",'#6f8f94',1.6)+dot(0,-332,6,'#c2a262',K,1.6)
    ur=dot(0,-206,RX*1.1,'#6f5a60',K,2,RY*.8);S.FS.append(translate(Point(0,0).buffer(1),a,c));S.FS.append(affine_transform(Point(0,0).buffer(RX),[1.1,0,0,.52,a-26,c+16]))
    w.add(X-128,X+128,Y-60,Y+150,G(pl+G(ur+''.join(g for _,g in sorted(items,key=lambda t:t[0]))+rf,0,0),a,c),360,2)
    # ----- ghost train on the right
    x0,y0,W_,H=566,26,176,170;S.cbox(x0,y0,W_,86,H);gt=w.box(x0,y0,0,W_,86,H,'#5b5063','#75657f','#5f5169')
    sh="M44 0V-50Q44 -96 88 -98Q132 -96 132 -50V0Z";te_=''.join(P(f"M{50+i*13} {-86+abs(i-3)*-0 + abs(i-2.7)*5:.0f}l6 18l6 -17Z",'#efe8dc',K,1.3) for i in range(6))
    fr_=recess(sh,'#8a4f5c',P("M-20 30V-160H190V30Z",'#3f3a48','none',0,'data-f="1"')+G(''.join(dot(x,y,5,'#f0dfa6',K,1)+dot(x+1,y,2,K) for x,y in((50,-60),(66,-60),(92,-42),(104,-42),(72,-28),(84,-28))),0,0),12)+te_+O("M30 -112Q40 -140 64 -128Q74 -108 58 -98Q36 -94 30 -112Z",'#efe8dc',1.9)+O("M112 -128Q136 -140 146 -112Q140 -94 118 -98Q102 -108 112 -128Z",'#efe8dc',1.9)+dot(50,-113,7,'#8a4f5c',K,1.6)+dot(126,-113,7,'#8a4f5c',K,1.6)+dot(50,-113,3,K)+dot(126,-113,3,K)+D_("M24 -136L66 -146M152 -136L110 -146",4)
    fr_+=''
    gt+=w.fa(x0,y0+86,0,fr_)+w.poly([(x0-8,y0+92,H),(x0+W_+8,y0+92,H),(x0+W_/2,y0+92,H+66)],'#6f5a72')+w.poly([(x0+W_+8,y0+92,H),(x0+W_+8,y0-4,H),(x0+W_/2,y0-4,H+66),(x0+W_/2,y0+92,H+66)],'#584a5e')
    a,c=w.p(x0+W_/2,y0+92,H+8);gt+=G(monster(0) and ghost_(0),a,c+4,.62)+G(tint(bat(1),'#484659'),a-54,c+34,.7)+w.fb(x0+W_,y0+86,0,G(O("M20 -60V-104H56V-60Z",'#8f9ac0',1.7)+D_("M38 -60V-104M20 -82H56",2)+D_("M28 -40q8 -8 14 0t14 0M20 -20h24",1.4),0,0))
    w.add(x0,x0+W_,y0,y0+92,gt,300,2)
    ra=''
    for u in(x0+66,x0+104):p,q=w.p(u,y0+90),w.p(u,y0+250);ra+=L(f"M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}",K,5)+L(f"M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}",'#b9bcc4',2.2)
    ti=''.join(w.poly([(x0+58,y0+100+i*24,1),(x0+112,y0+100+i*24,1),(x0+112,y0+108+i*24,1),(x0+58,y0+108+i*24,1)],'#8b7462',K,1.3) for i in range(6));w.bg.append(ti+ra)
    x,y=x0+52,y0+138;S.cbox(x,y,66,60,30);cart=w.box(x,y,8,66,60,24,'#5b4a52','#a5606a','#8a4f5c');a,c=w.p(x+20,y+24,14);a2,c2_=w.p(x+48,y+26,14)
    bk1=G(kid('yawn',seat=True,arm='sit',mood='sleep',mouth='o',tx=-.4,ty=.4,nosh=1),a,c+16,.96);bk2=G(kid('hood',seat=True,arm='up',mood='shock',mouth='wobble',tx=.3,ty=-.2,nosh=1),a2,c2_+12,.96)
    fro=w.poly([(x,y+60,8),(x+66,y+60,8),(x+66,y+60,36),(x,y+60,36)],'#a5606a')+w.fa(x,y+60,8,D_("M6 -14Q33 -4 60 -14",2.4,'#efe4d0')+dot(14,-1,8,'#5b5965',K,1.7)+dot(52,-1,8,'#5b5965',K,1.7)+star(33,-15,7,'#e8cf86'))+w.poly([(x+66,y,8),(x+66,y+60,8),(x+66,y+60,36),(x+66,y,32)],'#8a4f5c')
    w.add(x,x+66,y,y+60,cart+bk1+bk2+zzz(a-40,c-100)+fro,150,2)
    # ----- the prize booth with the hooked ducks
    x,y,W_,d=26,520,64,170;S.cbox(x,y,W_,d,150);bo=w.box(x,y,0,W_-6,6,140,W1,W2,W3)+w.poly([(x,y,0),(x,y+d,0),(x,y+d,150),(x,y,150)],'#a98f93')
    for z in(86,118):bo+=w.box(x,y+4,z,18,d-8,4,W1,W2,W3)
    pr=[(22,90,teddy('#b9987a')),(52,90,G(duck('#a9c0c9',.75),0,0)),(82,90,teddy('#6f8f94')),(114,90,teddy('#d9c9ae')),(144,90,G(tint(frog(1),None,'#a9b08c'),0,0,.8)),(20,122,G(pk(1),0,0,.8)),(50,122,teddy('#a9b08c')),(82,122,G(ow(1),0,0,.62)),(112,122,teddy('#cf9f9a')),(146,122,G(cat_curl('#7f7b88'),0,0,.8))]
    for v,z,g in pr:a,c=w.p(x+9,y+v,z);bo+=G(g,a,c)
    bo+=w.box(x+44,y,0,20,d,48,W1,'#a5606a','#c9707a')+w.fm(x+64,y,0,''.join(P(f"M{i*17} 0h17v-48h-17Z",'#a5606a' if i%2 else '#efe4d0',K,1.2,'data-f="1"') for i in range(10)))
    for v,g in((30,duck('#d9bf6a',.7)),(74,tag('teddy',teddy('#8f7a9b',P('M-4.5 -14.5l1.8 5l2 -4.4ZM1.5 -14l1.7 4.5l1.6 -5Z','#fff',K,.8)+D_('M-8 -27l6 3M8 -27l-6 3',1.6)))),(136,G(bk(8),0,-4,.7))):a,c=w.p(x+54,y+v,48);bo+=G(g,a,c)
    for v in(0,d-6):bo+=w.box(x+56,y+v,48,6,6,100,W1,W2,W3)
    q0=[w.p(x+76,y-8+i*(d+16)/10,138) for i in range(11)];q1=[w.p(x-6,y-8+i*(d+16)/10,172) for i in range(11)]
    for i in range(10):
        cc='#a5606a' if i%2 else '#efe4d0';p="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fZ"%(*q1[i],*q1[i+1],*q0[i+1],*q0[i]);bo+=P(p,cc,K,1.4,'data-f="1"')+P("M%.1f %.1fL%.1f %.1fv11Q%.1f %.1f %.1f %.1fZ"%(*q0[i],*q0[i+1],(q0[i][0]+q0[i+1][0])/2,(q0[i][1]+q0[i+1][1])/2+24,q0[i][0],q0[i][1]+11),shade_(cc,-.1),K,1.4)
    w.add(x,x+72,y,y+d,bo,190,2)
    # ----- fortune teller's tent
    x,y=130,430
    # ----- popcorn cart
    x,y=300,640;S.cbox(x,y,78,50,96);cc=w.box(x,y,12,78,50,38,'#c2a262','#a5606a','#8a4f5c')+w.fa(x,y+50,12,D_("M6 -30H72V-8H6Z",1.4,'#efe4d0')+star(39,-19,9,'#efe4d0'))
    pop=''.join(dot(x_,y_,q,c_,K,1.1) for x_,y_,q,c_ in[(*w.p(x+r.uniform(8,70),y+r.uniform(8,42),52+r.uniform(0,12)),r.uniform(4,6.5),r.choice(['#f6efe0','#efe0b8','#f3e6cc'])) for _ in range(34)])
    a,c=w.p(x+39,y+50,8);wh=lambda u,v:G(dot(0,0,14,'#5b5965',K,2)+dot(0,0,10,'#c2a262',K,1.4)+D_("M-10 0H10M0 -10V10M-7 -7L7 7M7 -7L-7 7",1.6)+dot(0,0,2.6,'#5b5965'),*w.p(u,v,12))
    ro=[w.p(*q) for q in((x-6,y+56,102),(x+84,y+56,102),(x+84,y-6,102),(x-6,y-6,102))];top_=w.p(x+39,y+25,132)
    cc+=glass(w,x+2,y+2,74,46,50,48).replace('<path','<path',1)+pop+D_("",1)+''.join(P("M%.0f %.0fL%.0f %.0fL%.0f %.0fZ"%(*ro[i],*ro[i+1],*top_),q_,K,1.8,'data-f="1"') for i,q_ in((0,'#efe4d0'),(1,'#a5606a')))+dot(*top_,5,'#c2a262',K,1.5)+wh(x+14,y+51)+wh(x+64,y+51)
    w.add(x-6,x+84,y-6,y+56,cc,150,2)
    S.K('snow',240,664,arm='present',mood='bored',mouth='flat',tx=.4,ty=.3,add=G(P("M-8 0L-11 -18H11L8 0Z",'#efe4d0',K,1.5)+D_("M-4 -1L-5 -17M4 -1L5 -17",2,'#a5606a')+''.join(dot(x_,y_,4,'#f6efe0',K,1) for x_,y_ in((-7,-20),(0,-22),(7,-20),(-3,-25),(4,-26))),32,-46))
    # popcorn: one bag is walking away with an owl
    S.put(334,744,tag('owl',G(ow(0),0,0,1.05)+G(P("M-8 0L-11 -18H11L8 0Z",'#efe4d0',K,1.5)+D_("M-4 -1L-5 -17M4 -1L5 -17",2,'#7a88a3')+''.join(dot(x_,y_,4,'#f6efe0',K,1) for x_,y_ in((-7,-20),(0,-22),(7,-20),(-3,-25),(4,-26))),22,0)+dot(6,-17,3.4,'#f6efe0',K,1)+dot(36,3,3,'#f6efe0',K,1)+dot(-20,4,3,'#f6efe0',K,1)),50,12)
    # ----- high striker
    X,Y=704,560;hsx=high_striker()
    S.put(X,Y,hsx,310,14);S.K('gus',650,612,arm='up',mood='joy',mouth='fang',tx=.5,ty=-.8,pre=L("M-46 -88L52 -96",K,6.4)+L("M-46 -88L52 -96",W1,3.4)+O("M46 -122H72V-72H46Z",'#8b7868',2)+D_("M52 -116V-78M66 -116V-78",1.5))
    S.K('spike',742,628,arm='up',mood='shock',mouth='o',tx=-.5,ty=-.9)
    # ----- balloons and their seller
    X,Y=470,560;T=stu(dict(of='gown',c=('#6f8f94','#8fa8a8','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='wave',tx=-.5,ty=.2,lash=1,fx=['cat'],ex=witchhat('#7a6f8c','#e8dfb9')))
    ba_=[(-34,-196,'#a5707a',0),(-6,-222,'#7a88a3',2),(28,-206,'#c2a262',1),(58,-190,'#8fa088',0),(12,-180,'#8f7a9b',3),(44,-236,'#cf9468',0),(-24,-240,'#b98b9c',1),(76,-216,'#6f8f94',2)]
    bl=''.join(D_(f"M{x_} {y_}Q{x_*.6+20:.0f} {y_*.6:.0f} 29 -86",1.1)+balloon(c_,k_,0) for x_,y_,c_,k_ in[]);bl=''.join(D_(f"M{x_} {y_}Q{x_*.6+14:.0f} {y_*.7:.0f} 29 -86",1.1) for x_,y_,_,_ in ba_)+''.join(G(balloon(c_,k_,1).split('/>',1)[1],x_,y_) for x_,y_,c_,k_ in ba_)
    S.put(X,Y,bl+T,290,14,1.1)
    KK('bun',530,600,view='b',tx=-.3,arm='wave');KK('cloud',430,640,arm='hip',mood='sad',mouth='wobble',tx=.3,ty=-.95,pre='')
    # ----- cotton candy, duck pond, ticket booth
    x,y=170,560;tb=duck_tub()
    S.put(x,y,tb,60,42);S.K('pony',214,488,arm='none',mood='calm',mouth='smirk',tx=-.5,ty=.6,add=tube("M11 -62Q20 -54 20 -40",'#efe8dc')+dot(20,-40,4,'#efe0d0',K,1.8)+tube("M-11 -62Q-26 -58 -30 -72",'#efe8dc')+L("M-26 -60L-66 -128",K,4)+L("M-26 -60L-66 -128",W1,2)+D_("M-66 -128V-52q0 6 -5 4",1.2)+dot(-29,-72,4,'#efe0d0',K,1.8))
    S.K('theo',116,540,arm='cross',tx=.6,ty=.4,ex='',mood='bored',mouth='flat')
    x,y=640,690;mt=mouse_booth()
    S.put(x,y,tag('mouse',mt),80,16)
    None
    S.K('juniper',560,690,arm='present',mood='joy',mouth='grin',tx=.6,ty=.4,add=G(L("M0 0V-28",K,3.6)+L("M0 0V-28",W1,1.6)+O("M-9 -28Q-12 -46 0 -48Q12 -46 9 -28Q0 -22 -9 -28Z",'#a5404f',1.7)+D_("M-5 -42q3 -3 6 -2",2,'#e9b9b4'),30,-46))
    # cat with candy floss, fish in a bag
    S.put(610,330,tag('cat',G(cat_walk(),0,0,1.1)+L("M-24 -18L-40 -34",K,3.4)+L("M-24 -18L-40 -34",W1,1.5)+G(O("M-14 0Q-26 -4 -20 -16Q-24 -30 -8 -30Q0 -40 10 -30Q26 -30 20 -14Q24 -2 10 0Q0 6 -14 0Z",'#d9a9b9',1.7)+crl(-6,-16,7,'#efd3da')+crl(8,-14,6,'#efd3da'),-44,-34)),80,16)
    None
    fish=fish_in_bag()
    None
    S.K('bowl',650,470,arm='point',mood='bored',mouth='flat',tx=.3,ty=.6,add=D_("M33 -47V-40",1.4)+tag('fish',G(fish,33,-6,.88)))
    # ----- climber on a lamp post
    X,Y=380,330;lp=street_lamp()
    S.put(X,Y,lp+G(kid('climb',view='b',arm='up',tx=.3,nosh=1),0,-46),240,11)
    # ----- people strolling
    KK('barty',470,372,arm='hip',tx=-.6,ty=-.1,mood='bored',mouth='fang',ex='',add=G(L("M0 6V-20",K,3.4)+L("M0 6V-20",W1,1.5)+dot(0,-28,10,'#c2734f',K,1.7)+leaf(0,-38,-20,'#8fa088',.8)+leaf(1,-38,40,'#8fa088',.8)+D_("M-5 -31q2 -4 5 -4",1.6,'#e9b9a0'),22,-46))
    KK('pippa',236,384,arm='nose',mood='sleep',mouth='o',tx=-.6,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((-34,-78,6),(-46,-70,4),(-48,-86,4))))
    KK('moss',300,520,arm='carry',mood='happy',mouth='smile',tx=.2,ty=.2,ex='',add=G(O("M-22 0L-26 -14Q0 -22 26 -14L22 0Q0 6 -22 0Z",'#b08e6f',1.7)+shroom(-10,-14,1,'#a5707a')+shroom(4,-16,1.2,'#c2a262')+shroom(15,-14,.9,'#7a88a3')+D_("M-24 -7Q0 -13 24 -7",1.2),0,-112))
    KK('otis',742,462,arm='cam',tx=-.7,ty=-.3)
    # ines paints faces: next customer is already a tiger
    X,Y=170,690;S.put(X,Y,L("M0 0L-12 -52M0 0L14 -50M0 -2V-50",K,5)*0+kid('ines',arm='none',tx=.6,ty=0,mood='sly',mouth='tongue')+tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q26 -62 34 -74",'#e6dcc8')+L("M31 -72L46 -84",K,4)+L("M31 -72L46 -84",'#c9a86f',1.8)+dot(34,-74,4.1,'#cfa184',K,1.8),150,13)
    # guitarist on a box
    S.solid(420,716,38,38,22,'#b59f8a','#a08a76','#8d7865',[(19,20,guitarist(tx=.4,ty=-.1,nosh=1))],hh=140,front=D_("M6 -11H32",1.3))
    # legs: headfirst in a bin of coloured balls
    USED.append('legs');x,y=540,130;bb=ball_bin()
    S.put(x,y,bb,110,24);S.bits_([(586,150,dot(0,-7,7,'#a5707a',K,1.4))])
    # ----- lights over everything
    LC=['#f0d79a','#d9a9b0','#a9c0c9','#c9cfa9']
    pA=w.p(380,330,214);pB=w.p(660,72,240);pC=w.p(92,254,50)
    f=string_lights(pA,pB,14,34,LC)+string_lights((pA[0],pA[1]),(w.p(60,520,170)),13,40,LC)
    f+=tag('balloon',G(balloon('#cf9468',0,50,1),1000,250,1.2))
    f+=G(cloud('#8c8ba1'),110,1200)+G(cloud2('#7b7a92',2),1270,1200,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),90,120,.9)+G(tint(bat2(),'#484659'),260,330)+G(tint(bat(1.1),'#484659'),960,110)+G(ow(2),1290,300)
    S.bits_([(740,400,G(bits(1),0,0)),(700,740,G(pap(3),0,0)),(500,660,G(pap(0),0,0)),(340,560,G(bits(6),0,0)),(480,260,G(fr(1),0,0)),(744,350,G(pk(0),0,0)),(750,310,G(pk(3),0,0)),(40,740,G(bits(11),0,0)),(560,560,P("M-6 0L-9 -13H9L6 0Z",'#efe4d0',K,1.3)),(330,370,G(bits(7),0,0)),(690,390,G(mon(1),0,0)),(60,470,G(shroom(0,0,1.4,'#a5707a'),0,0)),(600,744,G(bits(14),0,0))])
    w.fg.append(f);crew();return S.finish('fair')
