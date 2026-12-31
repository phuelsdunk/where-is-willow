from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,31,58);w,r=S.w,S.r;KK=S.K
    way=LineString([(770,470),(560,440),(400,400),(300,440),(250,600),(260,770)]).buffer(40).union(Point(400,400).buffer(120)).union(LineString([(400,400),(400,190)]).buffer(32)).union(LineString([(400,400),(190,400)]).buffer(32)).buffer(12).buffer(-12)
    S.land('#8b8f76',('#75645c','#61544f'),blobs=['#7a7f68','#9a9a7e','#a08a6a','#8f7f62'],tuft='#5f6350',lip='#6c7259',moon=(1130,150,70),path=way,pc=('#b9ab9a','#cbbeae','#a5978a'),ntuft=170,
        side=[(120,G(skull3(),0,44)),(330,G(bits(4),0,38)),(520,G(D_("M-22 0H18M-16 -7v14M-8 -8v16M0 -8v16M8 -7v14",2.4,'#efe6d6')+dot(22,0,6,'#efe6d6',K,1.4),0,34)),(690,G(bt3(2),0,46,.9))],side2=[(160,G(skull3(),0,46,.9,1,18)),(420,D_("M0 8Q8 18 0 30T4 52",2.4,'#5f5049')),(610,G(bt3(9),0,46))],hang=[(3,G(tint(bat2(),'#484659'),0,26,.8,1,180)),(7,lantern(0,44)+D_("M0 -8V28",1.4)),(12,D_("M0 -8V26",1.2)+G(mon(3),0,42))])
    # ----- three houses at the back
    def win(x,y,lit=1,ins='',a=26,h=34):
        ci_[0]+=1;i=f'hw{ci_[0]}';return P(f"M{x-3} {y+3}V{-h+y-3}H{x+a+3}V{y+3}Z",'#d9cbb8',K,1.5,'data-f="1"')+P(f"M{x} {y}V{y-h}H{x+a}V{y}Z",'#e8c987' if lit else '#4f4a63',K,1.4,'data-f="1"')+f'<clipPath id="{i}"><path d="M{x} {y}V{y-h}H{x+a}V{y}Z"/></clipPath><g clip-path="url(#{i})">'+G(ins,x+a/2,y)+'</g>'+D_(f"M{x+a/2} {y}V{y-h}M{x} {y-h/2}H{x+a}",1.8)
    def house(x,y,ww,d,h,c,rc,front,side,top=''):
        S.cbox(x,y,ww,d,h+40);H_2=h+92;b=w.box(x,y,0,ww,d,h,c,c,shade_(c,-.12))+w.poly([(x+ww,y+d,h),(x+ww,y,h),(x+ww,y+d/2,H_2)],shade_(c,-.12))
        b+=w.fa(x,y+d,0,D_(''.join(f"M0 {-i*15}H{ww}" for i in range(1,int(h/15))),.9,shade_(c,-.25))+front)+w.fb(x+ww,y+d,0,D_(''.join(f"M0 {-i*15}H{d}" for i in range(1,int(h/15))),.9,shade_(c,-.3))+side)
        o=12;b+=w.poly([(x-o,y+d+o,h-10),(x+ww+o,y+d+o,h-10),(x+ww+o,y+d/2,H_2+4),(x-o,y+d/2,H_2+4)],rc)+w.poly([(x+ww+o,y+d+o,h-10),(x+ww+o,y+d/2,H_2+4),(x+ww+o,y-o,h-10),(x+ww+o,y-o+7,h-13),(x+ww+o,y+d/2,H_2-6),(x+ww+o,y+d+o-7,h-13)],shade_(rc,-.2))
        dd=''
        for i in range(1,6):
            t=i/6;dd+="M%.0f %.0fL%.0f %.0f"%(*w.p(x-o,y+d+o-(d/2+o)*t,h-10+(H_2-h+14)*t),*w.p(x+ww+o,y+d+o-(d/2+o)*t,h-10+(H_2-h+14)*t))
        for i in range(26):
            t=r.random()*.9;u=r.uniform(0,ww);a,c_=w.p(x+u,y+d+o-(d/2+o)*t,h-10+(H_2-h+14)*t);dd+=f"M{a:.0f} {c_:.0f}l0 -7"
        b+=D_(dd,1.2,shade_(rc,-.3));a,c_=w.p(x+ww*.5,y+d/2,H_2+4);b+=G(top,a,c_)
        w.add(x-4,x+ww+4,y-4,y+d+4,b,H_2+70,2)
    door=lambda x,c:P(f"M{x-4} 0V-66Q{x+18} -84 {x+40} -66V0Z",'#d9cbb8',K,1.6,'data-f="1"')+P(f"M{x} 0V-62Q{x+18} -78 {x+36} -62V0Z",c,K,1.7,'data-f="1"')+D_(f"M{x+12} 0V-68M{x+24} 0V-68",1)+dot(x+31,-30,2.4,'#c2a262',K,1)
    ey=''.join(dot(x,y,4.2,'#f3eee5',K,1)+dot(x+1,y,1.7,K) for x,y in((-6,-16),(6,-16)))
    chim=O("M-11 14V-34H11V10Z",'#8f6f66',1.8)+D_("M-11 -22H11M-11 -10H11M0 -34v12M-5 -22v12",1.1)
    hatc=G(tint(cat_curl('#5f5c69'),None),0,0)
    house(270,30,180,96,128,'#8f7a94','#5f5a70',door(74,'#a5606a')+win(20,-34)+win(130,-34,1,G(tint(bat2(),'#484659'),0,-22,.6))+win(30,-88,0,ey,24,26)+win(128,-88,1,'',24,26),win(36,-40,1,G(cat_arch('#5f5c69'),0,0,.55)),G(chim,54,34)+G(tag('witchcat',cat_loaf('#66636f','#55515f')+G(witchhat('#6f5a72','#c2a262'),17,32,.56)),-34,26,1.05))
    house(560,36,150,92,112,'#a59078','#7d5a58',door(54,'#6f7f96')+win(12,-30,1,G(bust(),0,8,.5))+win(108,-30),win(34,-34,0,ey))
    house(30,250,96,170,122,'#7f8f8a','#5b5f6e',win(34,-36,1,G(mon(1),0,2,.8)),door(70,'#8f7a9b')+win(22,-34)+win(128,-34,1,G(skull3(),0,-2))+win(34,-86,1,'',24,24)+win(112,-86,0,ey,24,24),G(chim,-20,40))
    # ----- the heap of leaves with somebody in it
    LV=['#b9794f','#c9994f','#a5604f','#9c7a4a','#c28a5a']
    def leavesheap(a,h,n,seed):
        q=random.Random(seed);o=O(f"M{-a} 6Q{-a*.9:.0f} {-h*.5:.0f} {-a*.4:.0f} {-h*.86:.0f}Q0 {-h*1.15:.0f} {a*.42:.0f} {-h*.84:.0f}Q{a*.92:.0f} {-h*.45:.0f} {a} 6Q0 22 {-a} 6Z",'#a87750',2)
        for _ in range(n):
            u=q.uniform(-.95,.95);y=6-q.random()*h*(1-u*u)**.6;o+=G(O("M0 6Q-7 2 -6 -4L-3 -3L0 -9L3 -3L6 -4Q7 2 0 6Z",q.choice(LV),1.1)+D_("M0 8V-3",.9),u*a,y,q.uniform(.8,1.25),1,q.uniform(-90,90))
        return o
    x,y=150,560;S.put(x,y-14,G(only_top(tag('willow',WIL('crouch'))),4,58,1,1,14),90,9,shadow=0);S.put(x+8,y+10,leavesheap(70,66,130,5),80,26)
    rk=L("M0 0L-26 -92",K,5)+L("M0 0L-26 -92",W1,2.4)+D_("M-12 6L14 -2M-12 6l-2 9M-5 4l-1 9M2 2v9M8 0l2 8M14 -2l3 8",2.2);S.put(236,596,rk,95,8)
    S.put(690,250,leavesheap(46,38,60,8)+G(TIGHTS(),4,-34),80,24);USED.append('legs')
    # ----- the pumpkin patch
    pks=[(560,640,0,1.5),(620,620,2,1.3),(680,640,1,1.4),(600,690,3,1.35),(670,700,0,1.1),(728,690,2,1),(560,730,1,1),(640,744,0,.9)]
    for i,(x,y,k,s_) in enumerate(pks):S.put(x,y,G(V(pk(k),(i*37)%24-12,0),0,0,s_),50,14)
    fr_=O("M-24 0Q-32 -24 -14 -30Q0 -36 14 -30Q32 -24 24 0Q0 8 -24 0Z",'#c98a55',1.9)+D_("M-12 -30Q-20 -14 -11 3M0 -33V5M12 -30Q20 -14 11 3",1.2)+O("M-3 -32Q-5 -42 4 -44L7 -39Q2 -38 4 -32Z",'#7f9073',1.4)+dot(-9,-17,5.6,W,K,1.5)+dot(9,-17,5.6,W,K,1.5)+dot(-9,-16,2,K)+dot(9,-16,2,K)+dot(0,-5,3.4,'#5f4d45',K,1.4,4.4)+D_("M-15 -27l8 -3M15 -27l-8 -3M-32 -30l-5 -5M32 -30l5 -5M-34 -18h-7M34 -18h7",1.6)
    S.put(500,680,tag('scared',G(fr_,0,0,1.15)),56,16)
    # scarecrow
    sc=L("M0 0V-104M-34 -78H34",K,6)+L("M0 0V-104M-34 -78H34",W1,3)+O("M-34 -86L-12 -88Q0 -84 12 -88L34 -86V-70L16 -70L18 -34Q0 -28 -18 -34L-16 -70L-34 -70Z",'#7a88a3',1.9)+O("M-6 -58h12v12h-12Z",'#a5606a',1.3)+D_("M-34 -78l-9 4M-34 -74l-7 7M34 -78l9 4M34 -74l7 7M-12 -32l-3 9M0 -30v9M10 -32l3 9",2,'#c9a85f')+O("M-16 -100Q-18 -122 0 -122Q18 -122 16 -100Q0 -88 -16 -100Z",'#d9c39c',1.8)+D_("M-9 -108l6 5M-3 -108l-6 5M4 -108l6 5M10 -108l-6 5M-7 -98Q0 -94 7 -98",1.6)+G(tophat('#6f5a72','#c2a262'),0,-12)+G(raven(0,0,.9),34,-90)
    S.put(716,590,sc,150,12)
    # ----- punch, apples and a mountain of sweets
    x,y=400,390;S.put(x,y,G(cauldron(),0,0)+'',70,24,1.25);
    ap=O("M-34 -8Q-32 14 0 16Q32 14 34 -8Z",'#a08672',2)+dot(0,-9,34,'#a9c0c9',K,1.8,11)+''.join(dot(a,b,5.4,c_,K,1.4)+D_(f"M{a} {b-5}l2 -5",1.4) for a,b,c_ in((-16,-12,'#a5606a'),(2,-7,'#b58a5a'),(16,-13,'#a5606a')));S.put(330,520,ap,40,22)
    S.put(306,484,G(kid('hood',arm='desk',mood='joy',mouth='o',tx=.6,ty=.95),0,0),150,12)
    cn=''
    q=random.Random(4)
    for i in range(46):
        u=q.uniform(-1,1);yy=q.random()*34*(1-u*u);c_=q.choice(['#a5606a','#c2a262','#8f7a9b','#7a88a3','#8fa088','#d9b9c4','#cf9468']);cn+=G([dot(0,0,4.6,c_,K,1.2)+crl(0,0,4,'#f3eee5'),O("M-5 -3H5V3H-5Z",c_,1.2)+O("M-5 0l-5 -4v8ZM5 0l5 -4v8Z",c_,1.1),D_("M0 8V-3",1.4)+dot(0,-5,4.4,c_,K,1.2)][i%3],u*34,-yy,1.1,1,q.uniform(-50,50))
    table3(S,470,300,96,60,48,W1,W2,W3,[(48,30,cn),(12,50,G(cd(3),0,0,.9)),(86,14,cd(5))])
    # ----- the costumes
    B2=lambda c:O("M-10 -44H10L8 -26Q0 -22 -8 -26Z",c,1.6)+D_("M-9 -44Q0 -62 9 -44",1.8)
    bag=lambda x,c:G(B2(c),x,6)
    KK('dance',450,470,arm='down',mood='joy',mouth='grin',tx=-.4,ty=0,add='')

    fake=stu({**CAST['dance'],**dict(of='pinafore',c=('#5b5965','','#66636f'),mood='joy',mouth='grin',arm='wave',tx=.35,ty=0,lg='stripe',lc='#f3eee5',lc2='#66636f',shoe='#4a4753')})+tint(bow(0,-112,.17,6),'#66636f','#f7eee3')
    w.it=[q_ for q_ in w.it if not (q_[0]==450-13 and q_[2]==470-13)]
    S.put(450,470,tag('fake',fake),150,13)
    sheet=lambda eyes,sh:O("M-26 -4Q-30 -60 -22 -92Q0 -118 22 -92Q30 -60 26 -4L17 -10L9 -3L0 -10L-9 -3L-17 -10Z",'#eceaf0',2)+eyes+D_("M-12 -50Q-15 -30 -13 -18M10 -60Q14 -36 12 -20",1.3,'#b9b4c4')+sh
    shoes=lambda c:O("M-17 4v-9h13v9ZM4 4v-9h13v9Z",c,1.6)
    S.put(330,256,shoes('#5b5560')+sheet(dot(-8,-78,4.6,K,None or K,0,6)+dot(9,-78,4.6,K,K,0,6),'')+bag(26,'#c98a55'),130,13);USED.append('bob')
    S.put(500,400,shoes('#a5606a')+sheet(dot(-7,-76,5,K,K,0,5)+dot(9,-80,4,K,K,0,7)+O("M-16 -60h9v9h-9Z",'#a5606a',1.2),'')+bag(-26,'#8f7a9b'),130,13);USED.append('spike')
    KK('isolde',560,480,tx=-.5,ty=.1,arm='rail',mood='happy',mouth='smile',ex='',pre='')
    w.it=w.it[:-1];S.put(745,470,G(tag('ghost',O("M-24 -8Q-30 -60 -20 -88Q0 -112 20 -88Q30 -60 24 -8L16 -20L8 -6L0 -20L-8 -6L-16 -20Z",'#dfe3ef',2)+dot(-7,-74,4.6,K,K,0,6)+dot(9,-74,4.6,K,K,0,6)+D_("M-3 -60q4 4 8 0",1.6)+D_("M-34 -30q-6 -8 0 -16M34 -36q6 -8 0 -16",1.4,'#dfe3ef')),0,-22),140,12)
    KK('barty',620,420,arm='down',mood='happy',mouth='fang',tx=-.4,ty=.5,ex='',add='');a,c=w.p(638,440);S.put(642,442,tag('carrots',O("M-15 0L-18 -20H18L15 0Q0 6 -15 0Z",'#c98a55',1.8)+dot(-6,-10,2.4,K)+dot(6,-10,2.4,K)+D_("M-7 -4q7 4 14 0",1.4)+''.join(carrot(x_,-24+abs(x_)*.3,q_) for x_,q_ in((-12,-20),(-4,8),(5,-8),(12,22)))+D_("M-18 -20Q0 -48 18 -20",1.8)),50,11)
    KK('gus',250,330,arm='hip',mood='bored',mouth='fang',tx=.4,ty=-.3)
    w.it=w.it[:-1];S.put(250,340,tag('gus',kid('gus',arm='hip',mood='bored',mouth='fang',tx=.4,ty=-.3)+dot(-6,-40,6.5,'#c2a262',K,1.4)+O("M-9 -36l-3 12l5 -3l3 -8ZM-3 -36l3 12l-5 -3Z",'#a5606a',1.2)+D_("M-7 -42l2 -1v6",1.3)),130,12);USED.remove('gus')
    KK('pippa',180,460,arm='up',mood='happy',mouth='grin',tx=.6,ty=0,add=G(witchhat('#7d5a58','#c2a262'),0,0))
    KK('puffs',500,140,arm='present',mood='happy',mouth='smile',tx=-.4,ty=.3,add=bag(28,'#8fa088')+headfit('puffs',crown(['#c2a262'],-106)))
    KK('otis',210,700,arm='cam',tx=.6,ty=0);KK('nova',470,570,mouth='o',tx=.6,ty=-.8,mood='happy',add='')
    KK('locs',380,600,arm='wave',tx=-.5,ty=-.1,mood='joy',mouth='grin',add=headfit('locs',tophat('#5b5965','#a5606a'))+bag(-20,'#c2a262'))
    KK('bowl',420,656,arm='low',tx=.4,ty=.8,mood='shock',mouth='o',add=bag(0,'#c98a55'))
    KK('pony',300,640,walk=1,arm='point',mood='joy',mouth='grin',tx=.7,ty=0,add=headfit('pony',sombrero('#c9a97c','#a5606a')))
    KK('snow',340,712,walk=1,arm='cheer',mood='happy',mouth='fang',tx=.5,ty=-.1,pre=O("M-12 -70Q-40 -40 -30 -8L0 -16L30 -8Q40 -40 12 -70Z",'#8a4f5c',1.9),add='')
    KK('cloud',470,740,arm='up',mood='joy',mouth='tongue',tx=.3,ty=-.2,pre=O("M-30 -34Q-32 -62 0 -62Q32 -62 30 -34Q28 -10 0 -10Q-28 -10 -30 -34Z",'#c98a55',1.9)+D_("M-14 -60Q-20 -36 -12 -12M14 -60Q20 -36 12 -12",1.2))
    KK('ines',90,650,arm='none',tx=.7,ty=.1,mood='sly',mouth='tongue',add=tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -60 30 -72",'#e6dcc8')+L("M28 -70L46 -78",K,4)+L("M28 -70L46 -78",'#c9a86f',1.8)+dot(30,-72,4.1,'#cfa184',K,1.8))
    S.put(140,672,G(pk(2),0,0,1.5)+D_("M-8 -14l5 4M8 -14l-5 4M-6 -5q6 5 12 0",1.8,'#5f64a6'),50,14)
    KK('juniper',560,560,arm='show',mood='happy',mouth='grin',tx=.6,ty=.4,add='');KK('yawn',52,470,mood='sleep',mouth='o',arm='sit',tx=.4,ty=.6)
    KK('theo',720,360,arm='read',bookc='#6f5a72',tx=-.4,ty=.7,ex='',add=headfit('theo',witchhat('#5b5965','#8f7a9b')))
    KK('bun',400,250,view='b',arm='wave',tx=-.2,add='');KK('moss',620,190,arm='present',mood='happy',mouth='smile',tx=-.5,ty=.3,ex='',add=bag(28,'#a5707a'))
    a,c=w.p(150,335,122);KK('climb',134,374,view='b',arm='up',tx=-.3)
    S.put(150,180,guitarist(tx=-.5,ty=0,hat=headfit('locs',witchhat('#6f7f70','#c98a55'),dict(tx=-.5))),150,13)
    # the teacher at the door, handing out homework instead of sweets
    te=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='present',tx=.1,ty=.3,lash=1,lg='stripe',lc='#efe6d8',lc2='#7a6f8c',shoe='#5b5560',ex=witchhat('#7a6f8c','#e8dfb9')))
    S.put(362,176,te+G(pap(7),30,-50),180,14,1.08)
    S.put(170,104,mummy(),130,14);S.put(230,120,G(pk(0),0,0,1.2),40,12)
    # Poe with a sweet, a spider and her masterpiece, lights
    X,Y=88,130;tr,tp=tree(r,215,'#6d5e5a');wb=G(D_(''.join(f"M0 0L{34*math.cos(i*math.pi/4):.0f} {34*math.sin(i*math.pi/4):.0f}" for i in range(8))+''.join("M"+"L".join(f"{z*math.cos(i*math.pi/4):.0f} {z*math.sin(i*math.pi/4):.0f}" for i in range(9)) for z in(9,18,27)),1.3,'#eceaf0')+G(mon(3),0,8,.8),0,0)
    S.put(60,150,tr,240,14);S.put(700,470-0,D_("M0 0",1),5,3,shadow=0)
    fx,fy=640,320;fe=''
    for i in range(3):fe+=O(f"M{-34+i*34-3} 0V-70L{-34+i*34} -78L{-34+i*34+3} -70V0Z",'#8b7868',1.6)
    S.put(fx,fy,fe+D_("M-34 -56H34M-34 -20H34",3.4)+tag('web',G(wb,-16,-40,1)),90,14)
    lt=O("M-5 2V-150H5V2Q0 6 -5 2Z",'#6f7480',1.9)+C(0,-168,60,'url(#glow)','none',0)+G(pk(0),0,-150,1.05);S.put(270,400,lt,210,10)
    S.put(40,740,G(raven(0,0,1.2),0,0)+dot(24,-18,4.6,'#a5606a',K,1.3)+D_("M28 -20l6 -4M28 -16l6 4",1.8),40,10)
    S.bits_([(740,740,G(ow(1),0,0)),(60,560,G(mon(0),0,0)),(560,770-30,G(bits(6),0,0)),(400,744,G(bits(11),0,0)),(600,560,G(pk(1),0,0)),(200,250,G(cat_arch(),0,0)),(480,230,G(pk(0),0,0)),(250,180,G(pk(3),0,0)),(740,220,G(pk(1),0,0)),(740,310,G(bk(4),0,0)),(500,200,G(cd(3),0,0)),(210,440,G(bits(7),0,0)),(360,460,G(mon(4),0,0)),(420,540,G(bits(14),0,0)),(560,390,G(bits(2),0,0)),(300,560,G(bits(12),0,0)),(200,760,G(bits(0),0,0)),(100,740,G(pk(0),0,0)),(530,610,G(bits(9),0,0)),(150,740,G(mon(2),0,0)),(420,310,G(hedgehog(),0,0)),(690,430,G(bits(1),0,0)),(180,620,G(bits(3),0,0))])
    f=G(cloud('#8c8ba1'),110,1190,.9)+G(cloud2('#7b7a92',1),1270,1220,1.1)+G(cloud2('#7b7a92',2),330,1310,.9)+G(cloud2('#74748c',0),90,330,.9)+''.join(G(tint(bat2() if i%2 else bat(1),'#484659'),x,y,s_,1,q) for i,(x,y,s_,q) in enumerate(((420,120,1,0),(980,90,1.1,8),(240,200,.8,-10),(1300,330,.9,12),(820,150,.7,0))))

    w.fg.append(f);crew();return S.finish('halloween')
