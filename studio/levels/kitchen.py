from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,74);w,r=S.w,S.r;KK=S.K
    def ck(n,x,y,j,add='',pre='',hat=0,**k):
        KK(n,x,y,add=add,pre=pre,fn=lambda n,**q:kid(n,**q),**k)
    S.room(tiles('#dfd3c0','#b48f80','#7a6a5c',T=48,crack=((160,620),(520,430),(690,640))),'#8e9a86','#abb59f',edge=('#a89f92','#93897f'),rock='#a39a8e',beam=(W1,W2,W3),lip='#e9e2d2',moon=(1290,150,50),hang=[(2,D_("M0 -8V20",1.3)+G(carrot(0,0,90),0,30)),(5,D_('M0 -6Q-8 10 0 24T-2 52',2)+''.join(leaf(px,py,q,'#8fa088',.8) for px,py,q in((-4,6,-70),(-1,18,60),(0,30,-60),(-2,42,70)))),(9,D_("M0 -8V20",1.3)+G(pot('#a5707a',12,11),0,34)),(12,lantern(0,40)+D_("M0 -8V24",1.4))])
    b=''
    for F,c in((lambda u,z,g:w.fa(u,0,z,g),'#d9cdb6'),(lambda u,z,g:w.fm(0,u,z,g),'#bcb098')):
        b+=F(0,0,P(f"M0 0H{D}V-112H0Z",c,K,1.5,'data-f="1"')+D_(''.join(f"M0 -{q*22}H{D}" for q in range(1,5))+''.join(f"M{i*32+(16 if q%2 else 0)} -{q*22}v-22" for q in range(5) for i in range(1,24)),.8,shade_(c,-.22))+''.join(P(f"M{r.randrange(23)*32} -{r.randrange(3)*44}h32v-22h-32Z",q,'none',0,'data-f="1" opacity=".5"') for q in('#8fa088','#a5707a','#7a88a3')*6)+P(f"M0 -112H{D}V-120H0Z",W1,K,1.5,'data-f="1"'))
    w.bg.append(b)
    # ----- right wall: brick oven, window, plates, door of the dumb waiter
    def bricks(w_,h_,c='#a87f70'):
        o=P(f"M0 0H{w_}V-{h_}H0Z",c,K,2,'data-f="1"');q=0
        for z in range(0,h_,15):
            o+=D_(f"M0 -{z}H{w_}"+''.join(f"M{x} -{z}v-15" for x in range(12 if q else 26,w_,28)),1)+''.join(P(f"M{x} -{z}h26v-15h-26Z",shade_(c,r.choice([.16,-.14])),'none',0,'data-f="1" opacity=".6"') for x in range(12 if q else 26,w_-28,28) if r.random()<.3);q^=1
        return o
    ox=250;S.cbox(ox,0,150,50,230)
    ov=w.box(ox,0,0,150,50,170,'#b99484','#a87f70','#8d6a5e')+w.fa(ox,50,0,bricks(150,170)+recess("M34 -52V-94Q75 -138 116 -94V-52Z",'#6f5650',P("M0 0H160V-160H0Z",'#4f3f42','none',0,'data-f="1"')+C(68,-64,70,'url(#glow)','none',0)+G(O("M-26 0Q-34 -20 -20 -32Q-20 -20 -12 -20Q-16 -42 2 -54Q0 -36 12 -32Q18 -40 14 -48Q32 -32 24 -14Q28 -6 20 0Z",'#cf9468',1.7)+P("M-12 0Q-16 -12 -6 -22Q-2 -10 6 -20Q16 -10 10 0Z",'#f0d79a','none',0),70,-50),11)+O("M26 -52H124V-44H26Z",'#c9b49c',1.7)+P("M28 -92Q75 -146 122 -92L112 -88Q75 -130 38 -88Z",'#c4a08e',K,1.6)+recess("M46 -6V-34H104V-6Z",'#6f5650',P("M0 20V-60H160V20Z",'#4f3f42','none',0,'data-f="1"')+''.join(dot(x,y,6,'#a08a6c',K,1.4)+dot(x,y,2.6,'none',K,.8) for x,y in((50,-10),(63,-10),(76,-10),(89,-10),(57,-20),(70,-20),(83,-20))),7))
    ov+=w.poly([(ox,50,170),(ox+150,50,170),(ox+110,30,286),(ox+40,30,286)],'#b99484')+w.poly([(ox+150,50,170),(ox+150,0,170),(ox+110,0,286),(ox+110,30,286)],'#8d6a5e')+w.box(ox-5,0,168,160,56,8,'#d3c2ab',W1,W2)
    for u,g in((ox+16,bt3(5)),(ox+42,bt3(7)),(ox+76,G(fbook('k'),0,0,.01)+book2('#7e9181')),(ox+118,pot('#b0875f',13,13,1)),(ox+142,cd(3))):a,c=w.p(u,44,176);ov+=G(g,a,c)
    w.add(ox-5,ox+155,0,56,ov,290,1)
    A_="M0 -140V-214Q44 -254 88 -214V-140Z";bars=lambda c,z:L("M44 -130V-260M0 -180H88",c,z)
    w.bg.append(w.fa(470,0,0,P("M-8 -136V-216Q44 -266 96 -216V-136Z",W1,K,2,'data-f="1"')+recess(A_,'#8f9a86',P("M-20 -120V-290H120V-120Z",'url(#night)','none',0,'data-f="1"')+star(18,-206,5,'#efe6cf')+star(66,-216,4,'#efe6cf')+G(tint(bat(1),'#484659'),60,-190,.8)+P("M-20 -130Q20 -170 50 -146T120 -156V-120H-20Z",'#565870','none',0)+bars(K,5.4)+bars(W1,3))+O("M-14 -136H102V-128H-14Z",W1,1.7)))
    w.bg.append(w.fa(470,0,0,G(G(bt3(14),0,0),16,-128)+G(pk(1),52,-126,.8)+G(cd(8),84,-128,.9)))
    w.bg.append(w.fa(596,0,0,slab(0,-252,80,-150,4,'#5f6a62',D_("M10 -238h34M10 -226h50M10 -214h40M10 -202h54M10 -190h30M10 -178h46",2,'#e6e2d2')+D_("M8 -227h54",2.4,'#c98f86')+dot(64,-178,5,'#e6e2d2')+dot(62,-179,1.2,K)+dot(66,-179,1.2,K),sh=1)))
    w.bg.append(w.fa(700,0,0,''.join(dot(x,y,q,c,K,1.7)+dot(x,y,q*.62,'none',shade_(c,-.3),1.2) for x,y,q,c in((8,-226,17,'#efe8dc'),(44,-206,14,'#a9c0c9'),(12,-178,14,'#d9b9b4'),(46,-168,11,'#c9cfa9')))+D_("M2 -232l6 8l-3 6l7 6",1.3)))
    # garlic and herbs on a string
    w.bg.append(w.fa(410,0,0,D_("M0 -250Q24 -226 54 -250",2)+''.join(D_(f"M{x} {y}v8",1.2)+O(f"M{x-6} {y+20}Q{x-9} {y+10} {x} {y+6}Q{x+9} {y+10} {x+6} {y+20}Q{x} {y+24} {x-6} {y+20}Z",'#efe8dc',1.4)+D_(f"M{x} {y+8}v13",.9) for x,y in((10,-244),(26,-238),(43,-243)))+O("M18 -200Q8 -190 10 -176L16 -182L22 -174L28 -183L34 -176Q38 -190 28 -200Z",'#8fa088',1.4)+D_("M23 -200v-14",1.4)))
    # ----- shelves on the left wall
    def shelf(y,l,z,items,c=(W1,W2,W3)):
        g=w.box(0,y,z,28,l,6,*c)+S.top([w.p(*q) for q in((0,y,z+6),(28,y,z+6),(28,y+l,z+6),(0,y+l,z+6))],[(*w.p(14,y+v,z+6),q) for v,q in items]);w.bg.append(w.fm(0,y,z,P(f"M-6 -4H{l-8}V12H-6Z",SHC,'none',0,'data-f="1" opacity=".22"')))
        w.bg.append(g)
    mouse=mouse_chef()
    shelf(300,170,190,[(14,bt3(0)),(38,bt3(12)),(66,tag('mousechef',G(mouse,0,0,1.15))),(98,bt3(17)),(124,bt3(5)),(152,bt3(10))],('#c9b79f','#b3a088','#9f8c76'))
    shelf(330,150,140,[(14,pot('#8f9aa8',14,12)),(48,bk(2)),(80,G(teapot('#a5707a'),0,0)),(116,bt3(13)),(138,bt3(1))])
    # ----- the stove with a hood
    y0=70;S.cbox(0,y0,66,190,92);st=w.box(0,y0,0,66,190,78,'#6f7480','#5f6470','#787d8a')
    st+=w.fm(66,y0,0,''.join(P(f"M{8+i*60} -8h52v-44h-52Z",'#686d7a',K,1.6,'data-f="1"')+P(f"M{14+i*60} -14h40v-26h-40Z",'#4c4550',K,1.4,'data-f="1"')+P(f"M{18+i*60} -14q4 -14 9 -8q3 -14 9 -4q4 -10 9 2q3 4 3 10Z",'#cf9468','none',0) for i in range(3))+''.join(dot(22+i*24,-64,5.4,'#c2a262',K,1.5)+D_(f"M{22+i*24} -64v-4",1.4) for i in range(7)))
    P0=[(20,28,pot('#a08672',20,24)+''.join(dot(x,y,q,'#cfd8dc','none',0).replace('/>',' opacity=".55"/>') for x,y,q in((-4,-40,9),(6,-54,7),(-2,-68,5)))),(44,76,pot('#7e9181',18,16,1)),(24,128,G(teapot('#7a88a3',1),0,0,1.25)),(44,166,pot('#8f7a9b',16,18)+''.join(L(f"M{x*.3} -18L{x} -50",K,3)+L(f"M{x*.3} -18L{x} -50",'#e0cfa9',1.2) for x in(-12,-7,-2,4,9,14)))]
    st+=S.top(S.quad(0,y0,66,190,78),[(*w.p(u,y0+v,78),g) for u,v,g in P0])
    w.add(0,66,y0,y0+190,st,200,1)
    hz=196;w.bg.append(w.poly([(56,y0,hz),(56,y0+190,hz),(24,y0+140,286),(24,y0+50,286)],'#a08672')+w.poly([(56,y0+190,hz),(0,y0+190,hz),(0,y0+140,286),(24,y0+140,286)],'#8b7462')+w.box(0,y0-2,hz-12,60,194,13,'#c2a262','#a3863f','#b8975a'))
    # ----- sink with a mountain of dishes
    y0=316;S.cbox(0,y0,56,150,74);sk=w.box(0,y0,0,56,150,70,'#d9d6cf','#b9b4ac','#c9c4ba')+w.fm(56,y0,0,P("M6 -4h66v-46h-66ZM78 -4h66v-46h-66Z",'#a9b8a4',K,1.5,'data-f="1"')+dot(64,-28,2.6,'#c2a262',K,1)+dot(86,-28,2.6,'#c2a262',K,1))+w.poly([(8,y0+12,70),(46,y0+12,70),(46,y0+94,70),(8,y0+94,70)],'#8fa9b3')
    fo=''.join(dot(a_,b_,q,'#eef0f2',K,1.3) for a_,b_,q in[(*w.p(r.uniform(12,42),y0+r.uniform(18,88),70),r.uniform(5,11)) for _ in range(16)])
    pl=''.join(dot(0+[0,2,-2,1,-1,3,0][i],-i*5,20-i%3*3,['#efe8dc','#a9c0c9','#d9b9b4','#efe4d0','#c9cfa9','#c9b9d0','#efe8dc'][i],K,1.6,7) for i in range(7))+G(pot('#c2a262',9,10),2,-36)
    sk+=S.top(S.quad(0,y0,56,150,70),[(*w.p(26,y0+122,70),pl)])+fo+G(L("M0 0V-34Q0 -44 12 -42Q20 -40 18 -30",K,7)+L("M0 0V-34Q0 -44 12 -42Q20 -40 18 -30",'#b9bcc4',3.6),*w.p(8,y0+52,70))
    a,c=w.p(30,y0+40,70);sk+=G(duck('#d9bf6a',.6),a,c)
    w.add(0,56,y0,y0+150,sk,150,1)
    # ----- fridge with a lodger
    y0=560;S.cbox(0,y0,60,86,170);fg=w.box(0,y0,0,60,86,164,'#dfe6e3','#a9bcb9','#c3d2ce')
    ins=P("M-10 30V-190H110V30Z",'#8fa3ad','none',0,'data-f="1"')+''.join(P(f"M-10 {z}H110V{z+5}H-10Z",'#dfe9ee',K,1.2,'data-f="1"') for z in(-52,-104))+G(bt3(13),14,-52)+G(cat_yarn(),0,0,.01)+G(bits(0),44,-54)+G(bt3(5),62,-52,.9)+G(bt3(10),20,-104,.9)+G(jelly(),50,-104)
    fg+=w.fm(60,y0,0,recess("M8 -8V-154H78V-8Z",'#a9bcb9',ins,9)+tag('penguin',G(penguin(P("M-9 -27Q2 -22 13 -27L12 -22Q2 -17 -9 -22Z",'#a5606a',K,1.3)+O("M-8 -23l-6 14l7 1Z",'#a5606a',1.2)+G(O("M-3 0L-6 -11Q0 -14 6 -11L3 0Z",'#cfa27c',1.2)+dot(0,-14,5.6,'#e9cfd2',K,1.3),22,-12)),42,-10,1.02,-1)))
    dq=[w.p(60,y0,4),w.p(122,y0-14,4),w.p(122,y0-14,162),w.p(60,y0,162)];fg+=P("M"+"L".join("%.1f %.1f"%q for q in dq)+"Z",'#c3d2ce',K,2,'data-f="1"')+D_("M%.0f %.0fv-24"%(dq[1][0]-8,dq[1][1]-70),4)+G(heart(0,0,.8).replace('#111','#a5606a'),dq[0][0]+22,dq[0][1]-70)+G(pap(4),dq[0][0]+30,dq[0][1]-104,.8)
    w.add(0,116,y0-14,y0+86,fg,190,1)
    # ----- pantry shelf in the right corner
    x0=88;S.cbox(x0,0,120,34,210);pa=w.box(x0,0,0,120,34,208,'#a08672','#8d7564','#7b6558')+w.fa(x0,34,0,''.join(recess(f"M8 {z}V{z-44}H112V{z}Z",'#8d7564',P("M-10 60V-260H140V60Z",'#5f4f4c','none',0,'data-f="1"')+''.join(G(g,14+i*27-6,z+7,.86) for i,g in enumerate(gs)),8) for z,gs in((-6,(pot('#7f8b78',13,14,1),sack('#d9c9ae')and G(sack('#d9c9ae'),4,0,.6),bt3(2),pk(3))),(-56,(bt3(6),bt3(19),bt3(4),bt3(8))),(-106,(bt3(9),bt3(16),pap(7),bt3(18))),(-156,(cd(9),bt3(15),bk(4),bt3(11))))))
    a,c=w.p(x0+62,44,60);cl=G(kid('climb',view='b',tx=.4,arm='up',nosh=1),a,c);w.add(x0,x0+120,0,46,pa+sh_path(translate(sil(cl),-7,9),.24)+cl,230,1)
    # ----- rack above the table
    rk='';pp=lambda v:w.p(60,70+v,186)
    for v,g in((14,pan('#8f9aa8')),(50,pan('#b0875f',40,13)),(84,G(O("M-2 0V26H2V0Z",W1,1.3)+O("M-9 26Q-10 50 0 52Q10 50 9 26Q0 30 -9 26Z",'#b9bcc4',1.6)+D_("M-5 33v11M0 34v13M5 33v11",1.2),0,0)),(118,D_("M0 0V22",1.4)+O("M-14 40Q-18 24 0 22Q18 24 14 40Q0 46 -14 40Z",'#a5707a',1.7)+D_("M-14 40Q0 34 14 40",1.2)),(152,pan('#5f6470',44,15))):a,c=pp(v);rk+=G(g,a,c-2,.92)
    w.bg.append(rk);rk=''
    a,c=724,262;rk+=tag('spider',D_(f"M{a:.0f} {c-150:.0f}v284",1.2,'#e6e0d6')+G(tint(mon(3),None),a,c+150)+G(D_("M0 0Q4 -12 12 -16M12 0Q10 -10 12 -16",1.6)+dot(0,3,5.4,'#a5404f',K,1.5)+dot(12,3,5.4,'#a5404f',K,1.5)+leaf(12,-16,60,'#8fa088',.6),a-6,c+172))
    # ----- the worktop
    ginger=gingerbread()
    dough=O("M-34 0Q-38 -10 -16 -12Q8 -16 28 -9Q42 -2 24 6Q-4 12 -34 0Z",'#efe0c4',1.7)+D_("M-18 -4q4 -4 7 0t6 1M2 -6q4 -4 7 0M10 2q4 -3 7 0",1.2)
    table3(S,266,268,250,74,56,'#cbb59b','#a88f78','#937b67',[(26,30,O("M-22 -14Q-22 6 0 7Q22 6 22 -14Z",'#a9c0c9',1.8)+dot(0,-14,22,'#efe4d0',K,1.8,8)+L("M4 -14L20 -46",K,5)+L("M4 -14L20 -46",W1,2.4)),(84,44,dough),(140,28,G(O("M-6 0Q-8 -8 0 -9Q8 -8 6 0Z",'#efe0c4',1.4),0,0)+G(O("M-16 0L-13 -16Q0 -20 13 -16L16 0Q0 6 -16 0Z",'#d9c9ae',1.6),20,6)),(172,52,D_("M-14 0L10 -12",7)+L("M-14 0L10 -12",'#b9bcc4',4)+G(carrot(0,0,20),8,4,.9)),(214,34,G(bk(7),0,-6,1.05)),(196,16,bt3(1)),(236,58,G(bits(13),0,0)),(52,58,O("M-8 0Q-12 -12 0 -16Q12 -12 8 0Q0 4 -8 0Z",'#efe4d8',1.5)+G(O("M-8 0Q-12 -12 0 -16Q12 -12 8 0Q0 4 -8 0Z",'#d9c3a4',1.5),15,4))],hh=60)
    ck('bun',300,226,0,arm='low',tx=.2,ty=.8,mood='happy',mouth='tongue');ck('puffs',372,226,1,arm='low',tx=.2,ty=.8,mood='joy',mouth='grin')
    KK('pony',150,276,arm='cross',tx=.2,ty=.2,mood='bored',mouth='flat',add=headfit('pony',muffs('#7a88a3')))
    S.K('nova',330,388,view='b',tx=.4,arm='wave')
    # ----- the great cake and the decoration that is not a decoration
    bw=G(P("M0 0L-20 -13Q-24 0 -20 13ZM0 0L20 -13Q24 0 20 13Z",'#f3eee5',K,1.8)+D_("M-15 -9v18M-9 -6v12M9 -6v12M15 -9v18",3)+dot(0,0,5,'#f3eee5',K,1.6),0,-12)
    ca=dot(0,8,92,'#c3b6a8',K,2.2,44)+dot(0,3,92,'#efe8dc',K,2,44)+cake([(78,50),(60,44),(44,40),(29,34)],bw)
    x,y=596,246;a,c=w.p(x,y);S.cast(ca,a,c);w.add(x-56,x+56,y-40,y+60,G(ca,a,c),250,2)
    ld=L("M-14 0L-10 -120M14 0L12 -120",K,6)+L("M-14 0L-10 -120M14 0L12 -120",W1,2.8)+''.join(L(f"M-13 {-14-i*19}H13",K,5)+L(f"M-13 {-14-i*19}H13",'#c9a884',2.3) for i in range(6))
    a,c=w.p(548,316);ig=G(kid('ines',arm='none',tx=.75,ty=-.15,mood='sly',mouth='tongue',nosh=1)+tube("M-11 -62Q-20 -54 -20 -40",'#e6dcc8')+dot(-20,-40,4.1,'#cfa184',K,1.8)+tube("M11 -62Q24 -60 32 -72",'#e6dcc8')+O("M30 -84L38 -64L20 -70Z",'#efe8dc',1.6)+O("M37 -78l9 -5l-5 9Z",'#c2a262',1.3)+dot(32,-72,4.1,'#cfa184',K,1.8),0,-62)
    S.put(548,316,ld+ig,210,12)
    S.K('hood',722,266,arm='present',tx=-.4,ty=.4,mood='sly',mouth='smirk',add=G(O("M-16 0L-18 -12L6 -20L16 -8V4Z",'#e9d3cf',1.6)+D_("M-17 -6L16 -2",1.6)+dot(-2,-18,3.6,'#a5404f',K,1.2),30,-48))
    # ----- the broom corner: a curtain, a bow and two boots
    S.put(716,14,tag('willow',WIL('walk')),150,12)
    w.bg.append(w.fa(676,0,0,P("M0 0V-122H92V0Z",'#5f5650','none',0,'data-f="1" opacity=".45"')))
    cu=P("M0 -122"+"".join(f"Q{i*15.3+7.6:.1f} {-116 if i%2==0 else -124} {i*15.3+15.3:.1f} -122" for i in range(6))+"L94 -29"+"".join(f"Q{94-i*16-8} {-24 if i%2==0 else -31} {94-i*16-16} -29" for i in range(6))+"Z",'#8f7f6c',K,2)+D_("M14 -116Q18 -60 10 -29M31 -118Q27 -60 34 -28M50 -116Q56 -60 50 -29M70 -118Q66 -60 74 -29M83 -116Q86 -60 82 -28",1.4,'#6f6152')+P("M54 -66h15v-14h-15Z",'#a5707a',K,1.4)+D_("M54 -73h-3M69 -72h3M61 -80v-3M62 -66v3",1.4)+L("M-6 -124H93",K,6)+L("M-6 -124H93",'#c2a262',3)+dot(-6,-124,3.6,'#c2a262',K,1.4)+dot(93,-124,3.6,'#c2a262',K,1.4)+''.join(dot(x_,-123,3.4,'none',K,1.6) for x_ in(5,22,40,58,74,87))
    w.add(676,768,30,34,w.fa(676,34,0,cu),130,1)
    S.put(654,16,L("M4 0L-6 -104",K,5)+L("M4 0L-6 -104",W1,2.5)+O("M-8 -2Q-4 -22 4 -20Q12 -18 16 0Q4 6 -8 -2Z",'#d9b06a',1.6)+D_("M-2 0l4 -14M5 2l1 -14M11 0l-4 -13",1.1),110,8)
    # ----- cauldron of the day
    x,y=386,486;sock=G(O("M-6 -22H6V-6L16 0Q18 8 8 8H-2Q-7 6 -6 0Z",'#efe8dc',1.6)+D_("M-6 -17H6M-6 -11H6M-5 -5H6M0 2l3 6",2.6),0,0)
    cz=G(fire(.9),0,8)+O("M-30 -8L-36 8M30 -8L36 8",'none',5)+O("M-54 -58Q-62 -18 -34 -4Q0 8 34 -4Q62 -18 54 -58Z",'#6a6876',2.3)+dot(0,-58,56,'#777585',K,2.3,21)+dot(0,-57,48,'#9fae7c',K,1.8,16.500)+D_("M-30 -58q8 -5 15 0M8 -50q8 -4 15 0",1.6,'#c9d3a6')+dot(-12,-66,5,'#c3cf9c',K,1.3)+dot(24,-62,3.6,'#c3cf9c',K,1.2)+dot(-34,-54,3,'#c3cf9c',K,1.1)+G(dot(0,0,6,W,K,1.5)+dot(1.4,.4,2.6,'#7e9a86')+dot(1.8,.4,1.2,K),2,-52)+tag('sock',G(cutw(sock,-2,10,'#c9d3a6'),30,-60,1.05))+G(carrot(0,0,40),-24,-60,.8)+D_("M-46 -30Q-30 -12 -6 -8",1.8,'#8b8998')+''.join(dot(x_,y_,q,'#cfd8dc','none',0).replace('/>',' opacity=".4"/>') for x_,y_,q in((-22,-88,12),(-8,-106,9),(-20,-122,6)))
    S.put(x,y,cz,130,34)
    T=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='happy',mouth='smile',arm='none',tx=.6,ty=.5,lash=1,fx=['cat']))
    T+=headfit('ines',chef(),dict(tx=.6))+tube("M-11 -62Q-20 -54 -20 -40",'#7a6f8c')+dot(-20,-40,4.1,'#e6cdb6',K,1.8)+L("M30 -92L62 -34",K,5.4)+L("M30 -92L62 -34",W1,2.8)+tube("M11 -62Q28 -58 38 -76",'#7a6f8c')+dot(38,-78,4.1,'#e6cdb6',K,1.8)
    S.put(316,512,T,180,14,1.12)
    S.K('bowl',482,496,arm='show',tx=-.6,ty=.1,mood='shock',mouth='wobble',add=dot(33,-62,7,'#b9bcc4',K,1.5,4)+L("M36 -62L50 -78",K,3.6)+L("M36 -62L50 -78",'#b9bcc4',1.6)+dot(33,-63,4,'#9fae7c'))
    # ----- the rest of the kitchen brigade
    S.K('locs',106,356,view='b',tx=-.4,arm='desk');S.K('bob',106,430,view='b',tx=.4,arm='wave')
    S.K('spike',116,166,arm='present',mood='shock',mouth='o',tx=.6,ty=.2,add=dot(36,-48,15,'#5f6470',K,1.9,6)+L("M22 -48H12",K,4)+G(fire(.62),36,-50))
    S.K('pippa',232,112,arm='nose',mood='sleep',mouth='o',tx=.6,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((32,-78,6),(44,-70,4),(46,-86,4))))
    x,y=478,66;toast=lambda c,f_:O("M-9 0V-12Q-13 -20 -4 -21H6Q14 -20 10 -12V0Z",c,1.5)+f_
    table3(S,452,20,130,40,52,'#b9a48c','#98826c','#846f5c',[(30,20,O("M-18 0V-16Q-18 -22 -10 -22H10Q18 -22 18 -16V0Q0 5 -18 0Z",'#c98f86',1.8)+D_("M-10 -20H10",2.4)+dot(12,-8,2.6,'#efe8dc',K,1.2)+tag('toast',G(toast('#6f5a50',dot(-3,-12,1.6,'#f0d79a')+dot(5,-12,1.6,'#f0d79a')+D_("M-4 -7q5 5 9 0",1.7,'#f0d79a')),1,-36,1,1,-10)+D_("M-14 -40l-6 -3M-10 -62l-3 -6M12 -64l3 -6M17 -42l6 -2",1.5))),(74,20,pot('#c2a262',12,12,1)),(108,22,G(cat_curl('#c9b79f'),0,-2))],hh=80)
    S.K('barty',346,84,walk=1,arm='up',mood='shock',mouth='fang',tx=.5,ty=-.2,ex='')
    S.K('snow',284,548,arm='wave',mood='shut',mouth='o',tx=-.4,ty=-.3,add=''.join(dot(x_,y_,q,'#f6f2ea','none',0).replace('/>',' opacity=".85"/>') for x_,y_,q in((-26,-70,9),(-38,-78,6),(24,-40,7),(-8,-42,6),(8,-118,8),(-14,-112,6),(20,-104,5))))
    S.put(182,694,sack('#d9c9ae',D_("M-8 -20h16M-6 -14h12",1.6)),70,16);S.bits_([(236,676,P("M-24 0Q-14 -12 4 -10Q26 -10 24 0Q14 8 -4 7Q-20 8 -24 0Z",'#f6f2ea',K,1.4))])
    S.K('cloud',566,440,arm='up',mood='shock',mouth='o',tx=.1,ty=-.9,add=''.join(G(O("M-5 0Q-8 -10 0 -13Q8 -10 5 0Q0 3 -5 0Z",c_,1.4),x_,y_,1,1,q) for x_,y_,q,c_ in((-36,-112,20,'#efe4d8'),(-18,-138,-30,'#d9c3a4'),(12,-142,50,'#efe4d8'),(36,-118,-10,'#c9d3c9'))))
    S.K('dance',560,560,arm='none',mood='joy',mouth='grin',tx=.6,ty=-.1,add=L("M26 0L18 -104",K,5)+L("M26 0L18 -104",W1,2.5)+O("M16 -2Q22 -22 28 -20Q36 -18 40 0Q28 6 16 -2Z",'#d9b06a',1.6)+D_("M22 0l5 -14M30 2l0 -14M36 0l-5 -13",1.1)+tube("M-11 -62Q2 -50 18 -64",'#efe8dc')+tube("M11 -62Q26 -66 21 -80",'#efe8dc')+dot(20,-64,4,'#cfae92',K,1.8)+dot(20,-82,4,'#cfae92',K,1.8)+note2(-34,-112,'#8f7a9b'))
    S.K('gus',156,616,arm='up',mood='joy',mouth='none',tx=.3,ty=0,add=G(O("M-14 2Q-24 -4 -18 -16Q-6 -26 10 -18Q20 -12 16 -2Q4 10 -14 2Z",'#b07a5c',1.7)+O("M-18 -4l-14 6l-4 -5l-2 9l9 3l1 -5l13 -4Z",'#efe8dc',1.4)+D_("M-8 -14q6 -4 12 -1",1.6,'#d3a07c'),6,-66,.95))
    S.K('isolde',256,330,arm='rail',tx=.5,ty=.2,mood='happy',mouth='smile',ex='')
    S.put(330,662,G(kid('otis',arm='cam',tx=.5,ty=.8,ex=''),0,0),150,13);x,y=386,672;S.solid(x,y,44,44,30,'#c9a884','#b08e6f','#9a7b60',[(22,24,dot(0,0,19,'#efe8dc',K,1.7,8)+O("M-10 -1Q-12 -14 0 -16Q12 -14 10 -1Q0 4 -10 -1Z",'#a9b08c',1.5)+dot(-3,-9,2.4,W,K,1)+dot(4,-9,2.4,W,K,1)+dot(-2.4,-9,1,K)+dot(4.6,-9,1,K)+D_("M-3 -4q3 2 6 0",1.1)+G(leaf(0,0,20,'#8fa088'),6,-16))],front=D_("M4 -10H40M4 -20H40",1.3),hh=40)
    S.K('moss',676,470,seat=False,arm='hug',mood='sad',mouth='wobble',tx=.3,ty=.2,ex='',add=G(carrot(0,0,-10),-8,-54,1.1)+G(O("M-8 0Q-12 -14 0 -16Q12 -14 8 0Q0 4 -8 0Z",'#a5606a',1.5)+leaf(0,-16,30,'#8fa088',.6),10,-44))
    x,y=700,520;S.solid(x,y,56,44,26,'#c9a884','#b08e6f','#9a7b60',[(14,16,pk(2)),(38,18,G(pk(0),0,0,.8)),(20,32,G(carrot(0,0,-60),0,-6,1.1)+G(carrot(0,0,-80),12,-2,1.1)),(42,32,O("M-12 0Q-16 -12 -6 -14Q0 -20 6 -14Q16 -12 12 0Q0 6 -12 0Z",'#a9b98c',1.5)+D_("M0 -14V0M-8 -10q4 4 4 9M8 -10q-4 4 -4 9",1.1))],front=D_("M4 -9H52M4 -18H52",1.3),side=D_("M4 -9H40M4 -18H40",1.3),hh=50)
    S.K('juniper',704,604,arm='none',tx=-.5,ty=.5,mood='happy',mouth='smirk',add=tube("M-11 -62Q-26 -54 -30 -44",'#a595ab')+tube("M11 -62Q18 -44 0 -42",'#a595ab')+G(O("M-20 0Q-24 -14 -8 -18Q14 -20 18 -6Q16 6 0 6Q-14 8 -20 0Z",'#d9b08c',1.7)+D_("M-6 -16l3 5M0 -17l1 5M6 -16l0 5",1.5)+O("M14 -4l12 4l2 -4l3 6l-5 3l-13 -4Z",'#efe8dc',1.2),-14,-34)+dot(-32,-42,4.1,'#e9dfe6',K,1.8)+dot(1,-42,4.1,'#e9dfe6',K,1.8)+D_("M2 -44L-10 -56",1.6)+D_("M-10 -56q-14 0 -10 8",1,'#a5606a'))
    S.seat(640,744,5,G(kid('theo',seat=True,arm='chin',tx=.4,ty=.7,ex='',nosh=1),0,-10));S.bits_([(600,752,D_("M-10 0q4 -8 9 -2t9 -2",3.4)+D_("M-10 0q4 -8 9 -2t9 -2",1.6,'#d9c3a4')),(676,752,O("M-9 0Q-10 -9 0 -9Q10 -9 9 0Q0 5 -9 0Z",'#d9c3a4',1.4)+dot(-3,-5,1,K)+dot(4,-4,1,K))])
    # guitarist stirring up the soup, yawner on the flour sacks, legs in the barrel
    S.solid(520,664,34,34,26,'#b9a48c','#98826c','#846f5c',[(18,18,G(guitarist(tx=-.3,ty=.1,nosh=1),0,0))],hh=140)
    for u,v,c_ in((640,84,'#d9c9ae'),(700,70,'#cfbfae'),(676,120,'#e0d3bd')):S.put(u,v,sack(c_,D_("M-7 -18h14M-5 -12h10",1.4)),60,14,.96)
    a,c=w.p(700,120,34);S.put(706,122,G(kid('yawn',mood='sleep',mouth='o',arm='sit',nosh=1),36,-26,.92,1,-68)+zzz(-22,-90),110,10,shadow=0)
    USED.append('legs');brl=O("M-26 -52Q-34 -24 -25 0Q0 12 25 0Q34 -24 26 -52Z",'#a98a6e',2)+dot(0,-52,26,'#6a5a50',K,2,9)+D_("M-30 -36Q0 -24 30 -36M-30 -14Q0 -2 30 -14",3.4)+D_("M-30 -36Q0 -24 30 -36M-30 -14Q0 -2 30 -14",1.4,'#b9bcc4')+D_("M-12 -44V4M12 -44V4",1.1)
    S.put(60,712,brl+G(TIGHTS(),0,-46,1.05)+P("M-26 -52Q0 -36 26 -52L25 -44Q0 -28 -27 -44Z",'#a98a6e',K,1.8),120,20)
    # ----- small runaways
    S.put(716,700,tag('ginger',G(ginger,0,-12,1.15)+D_("M-26 -20h-12M-26 -10h-16M-24 0h-10",1.5)),46,10)
    S.put(290,738,tag('egg',O("M-9 -8Q-14 -24 0 -30Q14 -24 9 -8Q0 -4 -9 -8Z",'#efe4d8',1.7)+D_("M-4 -7L-10 2h-5M4 -7L10 0l5 -2",2.2)+dot(-3,-19,2.6,W,K,1.1)+dot(4,-19,2.6,W,K,1.1)+dot(-3.6,-19,1.1,K)+dot(3.4,-19,1.1,K)+dot(0,-12.5,1.8,'#a5606a',K,1)+D_("M17 -18h9M17 -10h12",1.4)),46,9,1.12)
    S.bits_([(110,560,G(cat_loaf('#7f7b88','#5f5c69'),0,0)),(150,240,G(mon(2),0,0)),(420,612,G(bits(1),0,0)),(634,650,G(fr(1),0,0)),(744,640,G(ow(1),0,0)),(240,500,G(bits(2),0,0)),(440,744,G(pap(5),0,0)),(560,752,G(bits(8),0,0)),(620,400,G(mon(1),0,0)),(744,400,G(bits(9),0,0)),(530,130,G(bits(11),0,0)),(190,300,G(pap(3),0,0)),(660,360,O("M-6 0Q-10 -10 0 -13Q10 -10 6 0Q0 3 -6 0Z",'#d9b06a',1.4)),(90,300,G(bits(0),0,0))])
    f=rk+G(cloud('#8c8ba1'),110,1180)+G(cloud2('#7b7a92',2),1270,1190,1.1)+G(cloud2('#7b7a92',0),300,1290,.9)+G(cloud2('#74748c',1),70,170,.9)+G(tint(bat2(),'#484659'),340,130)+G(tint(bat(1.1),'#484659'),1030,90)+G(ow(2)+G(carrot(0,0,0),-4,10),170,330)
    w.fg.append(f);crew();return S.finish('kitchen')
