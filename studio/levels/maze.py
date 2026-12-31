from willow import *
# M cells of size Q, hedges of width T and height H; the maze is a real one: it has exactly one way through
M,Q,T,H=7,108,20,56
HX,HY=4,2 # the hedge Willow ducks behind
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,117,58);w,r=S.w,S.r;KK=S.K;o0=(D-M*Q)/2
    ce=lambda i,j,a=0,b=0:(o0+(i+.5)*Q+a,o0+(j+.5)*Q+b)
    S.land('#c9bda6',('#857266','#6f5f58'),blobs=['#bfb299','#d6cbb5','#b8ab93'],tuft='#8f9a78',lip='#76846a',moon=(260,140,58),ntuft=60,
        side=[(110,G(bits(4),0,36)),(300,G(D_("M-16 6Q-8 -8 0 2T16 -4",5)+D_("M-16 6Q-8 -8 0 2T16 -4",2.6,'#c9a3ac'),0,34)),(640,G(skull3(),0,46,1,1,12))],side2=[(150,D_("M0 8Q8 18 0 30T4 52",2.4,'#5f5049')),(400,G(bt3(3),0,46,.9))],hang=[(4,D_('M0 -6Q-8 10 0 24T-2 52',2.4,'#7d6a5e')),(11,lantern(0,44)+D_("M0 -8V28",1.4))])
    # ----- grow the maze: walls between cells, then a walk that opens them
    rnd=random.Random(12);walls={('v',i,j) for i in range(M+1) for j in range(M)}|{('h',i,j) for i in range(M) for j in range(M+1)};seen={(0,0)};st=[(0,0)]
    while st:
        i,j=st[-1];nx=[(a,b,k) for a,b,k in((i+1,j,('v',i+1,j)),(i-1,j,('v',i,j)),(i,j+1,('h',i,j+1)),(i,j-1,('h',i,j))) if 0<=a<M and 0<=b<M and (a,b) not in seen]
        if not nx:st.pop();continue
        a,b,k=rnd.choice(nx);walls.discard(k);seen.add((a,b));st.append((a,b))
    walls-={('v',4,3),('v',4,4),('h',3,4),('h',4,4),('h',1,M),('v',M,2)}   # the square in the middle, the way in, the way out
    GR=['#7f9470','#76896a','#889a78']
    def leaves(ww,hh,n):return D_(''.join(f"M{r.uniform(3,ww-9):.0f} {-r.uniform(5,hh-3):.0f}q3 -5 7 0" for _ in range(n)),1.3,'#566650')+D_(''.join(f"M{r.uniform(3,ww-9):.0f} {-r.uniform(5,hh-3):.0f}q3 -4 6 0" for _ in range(n//2)),1.2,'#a9b996')
    def hedge(x,y,ww,d,h=H):
        c=r.choice(GR);S.cbox(x,y,ww,d,h);g=w.box(x,y,0,ww,d,h,shade_(c,.14),c,shade_(c,-.14))+w.fa(x,y+d,0,leaves(ww,h,int(ww/5)))+w.fb(x+ww,y+d,0,leaves(d,h,int(d/5)))
        t=''
        for _ in range(int(ww*d/150)):X,Y=w.p(x+r.uniform(5,ww-5),y+r.uniform(5,d-5),h);t+=f"M{X-3:.0f} {Y:.0f}q3 -5 6 0"
        g+=D_(t,1.2,'#5f7058')
        if r.random()<.25:a,c_=w.p(x+ww*.6,y+d,h*r.uniform(.4,.8));g+=flw(a,c_,4.4,r.choice(['#efe4e6','#d9b9c4','#c9b9d6']))
        w.add(x,x+ww,y,y+d,g,h+20,1)
    posts={}
    for k,i,j in walls:
        x,y=o0+i*Q,o0+j*Q
        if k=='v':hedge(x-T/2,y+T/2,T,Q-T);e=[(i,j),(i,j+1)]
        else:hedge(x+T/2,y-T/2,Q-T,T);e=[(i,j),(i+1,j)]
        for q in e:posts[q]=1
    top={(0,0):1,(7,0):1,(0,7):1,(7,7):1,(3,2):2,(5,6):3,(2,5):1,(6,4):2}
    for i,j in posts:
        x,y=o0+i*Q-T/2,o0+j*Q-T/2;hedge(x,y,T,T,H+3);k=top.get((i,j))
        if k:
            a,c=w.p(x+T/2,y+T/2,H+3);ball=lambda q,yy:dot(0,yy,q,'#7f9470',K,1.9)+D_(''.join(f"M{u} {yy+v}q3 -5 7 0" for u,v in((-10,-2),(2,-7),(3,5),(-7,8))),1.3,'#566650')
            g=[ball(17,-15),ball(15,-13)+ball(10,-35),G(tint(duck(),None).replace('#d9bf6a','#7f9470'),0,2,1.3)][k-1];w.add(x+2,x+T-2,y+2,y+T-2,G(g,a,c),130,0)
    # ----- the square in the middle: a tower, and a teacher who does not know the way either
    x,y=o0+4*Q-28,o0+4*Q-28;S.cbox(x,y,52,52,116);tw=''.join(w.box(x+u,y+v,0,7,7,108,W1,W2,W3) for u,v in((0,0),(45,0),(0,45),(45,45)))+w.poly([(x+4,y+52,8),(x+48,y+52,96)],'none',K,5)+w.poly([(x+4,y+52,8),(x+48,y+52,96)],'none',W1,2.4)+w.box(x-4,y-4,106,60,60,8,'#d3c2ab',W1,W2)
    te=stu(dict(of='gown',c=('#7a6f8c','#8f86a3','#e8cf86'),hs='longwave',hc='#cfcac6',sk='#e6cdb6',mood='shock',mouth='o',arm='chin',tx=-.5,ty=.4,lash=1,nosh=1,lg='stripe',lc='#efe6d8',lc2='#7a6f8c',shoe='#5b5560',ex=witchhat('#7a6f8c','#e8dfb9')))
    a,c=w.p(x+26,y+28,114);tw+=G(te,a,c,1.05)+G(D_("M0 0l4 -8q6 -8 -1 -12q-8 -2 -8 5M4 6h.1",3.4),a+44,c-120)
    ld=w.p(x+52,y+26,0);tw+=G(L("M-9 4V-108M9 -4V-116",K,5.4)+L("M-9 4V-108M9 -4V-116",W1,2.4)+''.join(L(f"M-9 {-8-i*17}L9 {-16-i*17}",K,4.4)+L(f"M-9 {-8-i*17}L9 {-16-i*17}",'#c9a884',2) for i in range(6)),ld[0]+3,ld[1]);w.add(x-4,x+58,y-4,y+56,tw,300,2)
    # ----- Willow, low behind a hedge
    x,y=o0+HX*Q+30,o0+HY*Q-T/2-9;assert ('h',HX,HY) in walls;S.put(x,y,G(only_top(tag('willow',WIL('crouch'))),0,47),70,7,shadow=0)
    # ----- lost, each in their own way
    def at(n,i,j,a=0,b=0,**k):KK(n,*ce(i,j,a,b),**k)
    mp=O("M-22 -58L-8 -62L8 -57L22 -61V-37L8 -33L-8 -38L-22 -34Z",'#e6d8b8',1.7)+D_("M-8 -62V-38M8 -57V-33M-18 -50h8v6h8v-8h10v10h9",1.3,'#8f6a72')
    at('locs',1,6,0,0,arm='present',mood='happy',mouth='smile',tx=.6,ty=.2,add=dot(30,-52,6,'#a5606a',K,1.5)+D_("M26 -54q4 -3 8 1M26 -50q4 2 8 0",1))
    at('bob',2,6,arm='up',mood='shock',mouth='wobble',tx=-.5,ty=-.2);at('spike',0,6,walk=1,arm='wave',mood='shock',mouth='o',tx=.6,ty=-.1)
    at('puffs',3,6,arm='chin',mood='bored',mouth='flat',tx=.5,ty=-.7);at('otis',6,6,arm='cam',tx=-.6,ty=.1);at('juniper',5,6,arm='pointl',mood='sly',mouth='grin',tx=-.7,ty=0)
    at('pippa',4,6,arm='nose',mood='sleep',mouth='o',tx=.6,ty=0,add=''.join(star(x_,y_,q,'#e3b96a') for x_,y_,q in((32,-78,6),(44,-70,4),(46,-86,4),(57,-78,3))))
    at('barty',0,4,arm='show',mood='bored',mouth='fang',tx=.5,ty=.1);at('moss',2,4,arm='hug',mood='happy',mouth='smile',tx=.7,ty=.3,ex='')
    at('isolde',4,1,arm='rail',mood='happy',mouth='o',tx=.5,ty=.1,ex='');at('nova',0,1,tx=.7,ty=-.8,mouth='o',mood='happy')
    at('theo',6,3,arm='read',bookc='#7e9181',tx=-.3,ty=.8,ex='',mood='calm',mouth='smile');at('ines',5,5,arm='hip',tx=-.6,ty=.2,mood='sly',mouth='tongue')
    at('yawn',6,0,arm='cheer',mood='sleep',mouth='o',tx=-.3,ty=-.4);at('bun',2,2,view='b',arm='wave',tx=.5);at('bowl',1,3,arm='up',mood='sad',mouth='wobble',tx=.6,ty=-.5)
    at('pony',5,2,view='b',tx=.4,arm='point');at('hood',3,0,arm='reach',mood='shock',mouth='o',tx=.6,ty=-.3);at('snow',1,1,walk=1,arm='point',tx=.8,ty=0,mood='happy',mouth='grin');at('dance',2,0,walk=1,arm='pointl',tx=-.8,ty=0,mood='happy',mouth='grin')
    S.put(*ce(1,5,-6,4),guitarist(tx=.4,ty=.1),150,13)
    x,y=ce(3,5,0,-8);S.put(x,y,kid('cloud',arm='up',mood='joy',mouth='grin',tx=.3,ty=-.3),130,12)
    # Gus sleeps on top of a hedge, somebody climbs over the outer one, legs in a hedge
    a,c=w.p(o0+1.5*Q,o0+4*Q,H);x=o0+1.5*Q;y=o0+4*Q;w.add(x-30,x+30,y-8,y+8,G(G(kid('gus',mood='sleep',mouth='o',arm='sit',nosh=1),0,0,1,1,-80),a+44,c+16)+zzz(a-46,c-34),150,0)
    USED.append('legs');a,c=w.p(o0+2.5*Q,o0+7*Q,H);w.fg.append(G(tag('legs',TIGHTS()),a,c-2,1.05)+D_(f"M{a-20} {c+3}q4 -8 9 -1M{a+8} {c+3}q4 -8 9 -1",2,'#566650'))
    x,y=ce(4,0,20,-14);S.put(x,y,G(kid('climb',view='b',arm='up',tx=.3,nosh=1),0,-18),180,10,shadow=0)
    # ----- who lives here
    S.put(*ce(2,3,0,0),tag('mino',minotaur(G(mp,0,-4,1.15)+dot(-25,-52,6,'#8b6f5e',K,1.8)+dot(25,-52,6,'#8b6f5e',K,1.8))),165,20)
    x,y=ce(6,4);S.put(x,y,tag('bones',G(skel2("M-8 -61Q-20 -50 -16 -36","M8 -61Q22 -56 12 -76"),0,14)+O("M-22 -16H22L18 -2H-18Z",'#efe4cf',1.5)+D_("M-15 -11h26M-14 -7h18",1.1)),130,14);S.bits_([(x-26,y+24,G(D_("M-12 0V-14M-7 0V-14M-2 0V-14M3 0V-14M-15 -3L7 -11",1.8),0,0))])
    S.put(*ce(6,2,34,0),tag('snail',G(snail(0,0,1.5),0,-4)+O("M-3 -30h2v24h-2Z",'#8b6f5e',1)+O("M-1 -30L17 -25L-1 -19Z",'#a5606a',1.4)),44,10)
    x,y=ce(0,5);S.put(x-26,y+20,tag('poe',G(raven(0,0,1.15),0,0)+dot(-22,2,4,'#d9b98c',K,1.3,3)),40,10);S.bits_([(ce(0,5)[0]+30-q*16,ce(0,5)[1]+38-q*2,dot(0,-2,3.4,'#d9b98c',K,1.2,2.6)) for q in range(4)])
    S.put(*ce(3,1,16,16),tag('gnome',gnome()),64,10);S.put(*ce(5,4,-8,10),tag('mole',mole(O("M-13 -30Q0 -46 13 -30Z",'#c2a262',1.6)+dot(0,-38,3,'#f3e3b4',K,1.2))),48,20)
    # the red thread, all the way to somebody who likes wool
    nb=lambda i,j:[(a,b) for a,b,k in((i+1,j,('v',i+1,j)),(i-1,j,('v',i,j)),(i,j+1,('h',i,j+1)),(i,j-1,('h',i,j))) if 0<=a<M and 0<=b<M and k not in walls]
    A_,Z_=(1,6),(4,3);frm={A_:None};qu=[A_]
    for c in qu:
        for q in nb(*c):
            if q not in frm:frm[q]=c;qu.append(q)
    way=[Z_]
    while way[-1]!=A_:way.append(frm[way[-1]])
    pt=[w.p(*ce(*c,r.uniform(-14,14),r.uniform(6,24))) for c in way];pt[0]=w.p(*ce(*Z_,24,8))
    d=f"M{pt[0][0]:.0f} {pt[0][1]:.0f}"+''.join(f"Q{a[0]:.0f} {a[1]:.0f} {(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2:.0f}" for a,b in zip(pt[1:],pt[2:]))+f"L{pt[-1][0]:.0f} {pt[-1][1]:.0f}";w.bg.append(L(d,K,4.4)+L(d,'#a5505c',2.2))
    # signs that do not help
    sg=lambda c:O("M-3 0V-88H3V0Z",'#8f7356',1.7)+O("M-30 -86H18L28 -78L18 -70H-30Z",c,1.6)+O("M30 -66H-16L-26 -58L-16 -50H30Z",shade_(c,-.1),1.6)+D_("M-20 -78h26M-8 -58h28",1.8,'#6a5a50')
    S.put(*ce(3,3,-22,-20),sg('#c9a884'),100,8);S.put(*ce(1,2,10,0),sg('#b9a58c'),100,8)
    S.put(*ce(1,0),fr(1),40,10);S.put(*ce(4,3,50,-26),tag('cat',cat_yarn()),40,18);S.put(*ce(4,2,-10,0),mon(1),50,10,1.3);S.put(*ce(5,0),fox(),40,16);S.put(*ce(6,1,0,8),ghost_(2),110,12);S.put(*ce(6,5,6,0),stone_lion(),110,20,.8);S.put(*ce(0,2),bigshroom(60,'#b0675c',1),90,12);S.put(*ce(0,3,-6,0),G(bust(),0,0,1),90,14);S.put(*ce(3,2),hedgehog(),40,10,1.2);S.put(*ce(0,0),mousehouse(),80,16);S.put(*ce(2,1),armour('#a9b0ba'),160,12,.92)
    S.bits_([(*ce(*q[:2],*q[2:4]),G(q[4],0,0)) for q in((5,3,20,-26,pk(1)),(3,4,-26,20,bk(3)),(4,4,30,30,bits(1)),(1,1,34,32,pap(9)),(5,5,34,30,bits(9)),(2,2,-30,28,ow(1)),(0,4,34,24,bits(0)),(6,0,-34,26,cd(5)),(3,6,34,10,pap(1)),(1,3,34,30,bt3(14)),(4,5,-8,0,mon(4)),(2,4,-32,24,shroom(0,0,1.5,'#8f7a9b')),(3,0,-32,26,bits(12)),(0,6,-26,30,fr(2)),(6,6,28,28,bits(13)),(5,6,-34,28,cd(1)),(2,5,20,14,cat_loaf()),(4,2,30,26,pap(6)),(0,1,32,30,mon(2)))])
    f=G(cloud('#8c8ba1'),110,1190,.9)+G(cloud2('#7b7a92',1),1270,1220,1.1)+G(cloud2('#7b7a92',2),330,1310,.9)+G(cloud2('#74748c',0),90,330,.9)+G(cloud2('#74748c',1),1290,250,1)+G(tint(bat2(),'#484659'),480,190)+G(tint(bat(1.1),'#484659'),1010,120)+G(ow(2)+G(mp,0,46,.7),1130,330)
    w.fg.append(f);crew();return S.finish('maze')
