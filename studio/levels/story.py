from willow import *
from willow import people
SEP='<linearGradient id="{}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{}"/><stop offset="1" stop-color="{}"/></linearGradient>'
def rect(x,y,w_,h_,f,o=1,k='none',sw=0):return f'<path d="M{x} {y}H{x+w_}V{y+h_}H{x}Z" fill="{f}" stroke="{k}" stroke-width="{sw}" data-f="1" opacity="{o if o<1 else .999}"/>'
def flat_(d,f,o=1,k='none',sw=0):return P(d,f,k,sw,f'data-f="1" opacity="{o if o<1 else .999}"')
def shadow(g,x,y,s=1,fl=1,o=.24,k=1):
    a=affine_transform(sil(g),[s*fl,-LX*s*k,0,-LY*s*k,0,0]) if fl>0 else affine_transform(sil(g),[-s,-LX*s*k,0,-LY*s*k,0,0])
    return sh_path(translate(a,x,y).simplify(1),o)
def fig(g,x,y,s=2,fl=1,rot=0,sh=1):return (shadow(g,x,y,s,fl) if sh else '')+G(g,x,y,s,fl,rot)
def wil(p,shut=0,dn=0):
    if shut:people.eyes=lambda x,y,look=0,s=1,t=0,dn=0:''.join(L(f"M{x+d*8.6*s-4.4} {y+1}Q{x+d*8.6*s} {y+5} {x+d*8.6*s+4.4} {y+1}",K,2)+D_(f"M{x+d*8.6*s+d*3} {y+2.6}l{d*2} 2",1.2) for d in(-1,1))
    g=dye(willow(p),dict(k='#66636f',w='#f7eee3',z='#55525e'));people.eyes=eyes;return g
WIMS=dict(of='argyle',c=('#9a8a78','#c9b48c','#7f8b78'),hs='curl',hc='#55525e',sk='#f1e0cf',bt='small',lg='trouser',lc='#7d6f66',shoe='#5b5049',hl='#a09cab',mood='happy',mouth='smile')
def wim(**k):return stu({**WIMS,**k})
def willowtree(x,y,s,trunk='#8b7a6e',lf='#9aa27c',lf2='#7f8b6c',seed=3,bare=0,hollow=None):
    r=random.Random(seed);o=''
    def strand(x0,y0,l,c,sw):
        d=f"M{x0:.0f} {y0:.0f}Q{x0+sw*.5:.0f} {y0+l*.4:.0f} {x0+sw:.0f} {y0+l:.0f}"
        g=L(d,c,2.6 if not bare else 1.6)
        if not bare:
            q=''
            for i in range(1,int(l/11)):
                t=i*11/l;px=x0+sw*t*(1.6-.6*t)*.8;py=y0+l*t;q+=f"M{px:.0f} {py:.0f}q{-7 if i%2 else 7} 2 {-5 if i%2 else 5} 10q{6 if i%2 else -6} -3 {5 if i%2 else -5} -10Z"
            g+=P(q,c,K,.9)
        return g
    crown_="M-150 -300Q-190 -380 -110 -410Q-80 -470 0 -456Q80 -474 116 -410Q190 -384 152 -300Q80 -270 0 -280Q-80 -268 -150 -300Z"
    back=''.join(strand(r.uniform(-140,140),-330+r.uniform(-20,30),r.uniform(150,240),lf2,r.uniform(-14,14)) for _ in range(20 if not bare else 14))
    tr_=O("M-62 8Q-34 -20 -40 -90Q-46 -170 -62 -240Q-96 -300 -120 -330L-104 -340Q-60 -300 -36 -262Q-30 -320 -44 -380L-22 -384Q-8 -320 -4 -272Q14 -330 40 -372L58 -362Q36 -310 26 -258Q60 -300 104 -334L116 -320Q74 -276 50 -226Q36 -150 42 -90Q42 -26 74 6Q48 2 34 10Q20 4 6 14Q-10 4 -26 12Q-42 2 -62 8Z",trunk,2.6)+D_("M-26 -30Q-20 -90 -30 -160M20 -36Q14 -100 26 -170M2 -200Q-6 -160 2 -130M-40 -230Q-30 -200 -30 -180",1.8)
    top_=P(crown_,lf,K,2.6) if not bare else ''
    if not bare:top_+=D_("M-110 -380q20 -16 40 0M-40 -420q20 -16 40 0M40 -400q20 -16 40 0M80 -350q18 -14 34 0M-80 -330q18 -14 34 0M-10 -350q18 -14 34 0",1.8,lf2)
    front=''.join(strand(q+r.uniform(-9,9),-312+abs(q)*.04+r.uniform(-12,16),r.uniform(120,250) if abs(q)>60 else r.uniform(40,90),lf,r.uniform(-12,12)) for q in range(-146,150,13 if not bare else 26))
    if not bare:front+=''.join(strand(q+r.uniform(-8,8),-392+abs(q)*.42+r.uniform(-10,18),r.uniform(150,270) if abs(q)>70 else r.uniform(90,130),r.choice([lf,'#a9b08c',lf2]),r.uniform(-10,10)+q*.1) for q in range(-140,146,15))
    hl='' if hollow is None else P("M-22 -14Q-34 -60 -18 -96Q0 -122 18 -96Q34 -56 22 -14Q0 -2 -22 -14Z",'#4a4148',K,2.4)+D_("M-27 -20Q-40 -60 -22 -102Q0 -130 22 -102Q38 -58 27 -20",1.8)+hollow
    return G(back+tr_+hl+top_+front,x,y,s)
def house(lit=1,ruin=0):
    w_='#c9bdb0' if not ruin else '#a9a5ad';rf='#8a5f5a' if not ruin else '#77727f';o=''
    o+=O("M-70 0V-70H70V0Z",w_,2.4)+O("M-84 -66L-52 -124H52L84 -66Z" if not ruin else "M-84 -66L-52 -124H-14L-6 -108L4 -118L10 -96L26 -90L30 -74L44 -80L84 -66Z",rf,2.4)+O("M26 -120V-146H44V-112Z" if not ruin else "M26 -90V-126L32 -120L36 -128L44 -122V-80Z",'#a59a92',2.2)
    g_='#f0d79a' if lit else '#4f4b5b'
    o+=O("M-14 0V-42Q0 -56 14 -42V0Z" if not ruin else "M-14 0V-42Q0 -56 14 -42V0L4 -4L0 -30L-6 -2Z",'#7d6a5e' if not ruin else '#4f4b5b',2)+''.join(O(f"M{x} -28V-52H{x+26}V-28Z",g_,2)+D_(f"M{x+13} -28V-52M{x} -40H{x+26}",1.6) for x in(-56,30))
    if lit:o+=C(-43,-40,46,'url(#glow)','none',0)+C(43,-40,46,'url(#glow)','none',0)+D_("M36 -150q-8 -10 0 -20t0 -22",2,'#d9d3cf')
    if ruin:o+=D_("M-60 -62l12 14l-6 10l10 12M52 -66l-8 12l6 10",1.6)+L("M-70 0Q-78 -30 -66 -56M-70 -20q10 -4 8 -14M66 0Q76 -24 64 -44",'#7f8b6c',3)+''.join(leaf(x,y,q,'#8f9a84',.9) for x,y,q in((-72,-14,-60),(-74,-34,40),(-68,-50,-50),(70,-14,60),(72,-30,-40)))
    return o
def school(): # a crooked castle on its own rock
    st_,s2,rf='#a59cab','#8d8496','#6f6484';win=lambda x,y,c='#f0d79a':O(f"M{x-6} {y}V{y-13}Q{x} {y-21} {x+6} {y-13}V{y}Z",c,1.7)
    o=O("M-150 0L-120 34L-92 28L-66 74L-30 66L-6 112L26 70L60 78L88 34L122 36L152 0Z",'#9c938f',2.6)+D_("M-90 24l10 -16M-40 60l8 -20M20 66l8 -22M80 36l8 -18",1.5)+P("M-6 112L26 70L60 78L88 34L122 36L152 0H20Z",SHC,'none',0,'opacity=".18"')+O("M-152 4Q-150 -10 -100 -8H100Q150 -10 152 4Q60 14 -152 4Z",'#8f9a84',2.2)
    tw=lambda x,w_,h,q,c=st_:G(O(f"M{-w_/2} 0V-{h}H{w_/2}V0Z",c,2.4)+O(f"M{-w_/2-8} -{h}L{-w_*.1} -{h+w_*1.3:.0f}L{w_*.12} -{h+w_*1.55:.0f}L{w_/2+8} -{h}Q0 -{h-8} {-w_/2-8} -{h}Z",rf,2.4)+D_(f"M{-w_/2+4} -{h*.3:.0f}h8M{w_/2-14} -{h*.55:.0f}h9M{-w_/2+6} -{h*.75:.0f}h7",1.3)+win(0,-h+36)+win(0,-h*.38),x,-4,1,1,q)
    o+=tw(-104,42,120,-4,s2)+tw(104,38,96,5,s2)+tw(-46,46,176,3)+O("M-70 -4V-92H72V-4Z",st_,2.4)+O("M-80 -88L-50 -128H54L82 -88Z",rf,2.4)+tw(50,44,150,-3)+D_("M-60 -30h12M30 -60h14M-20 -76h12M46 -20h12",1.4)+O("M-18 -4V-40Q0 -62 18 -40V-4Z",'#6a5a50',2.2)+D_("M0 -52V-4",1.6)+dot(5,-24,2,'#c2a262',K,1)
    o+=''.join(win(x,-52) for x in(-46,48))+G(dot(0,0,15,'#efe4d2',K,2)+D_("M0 0V-9M0 0L6 3",1.8),0,-92)
    a=O("M4 -16A13 13 0 1 0 12 6A10 10 0 0 1 4 -16Z",'#e8cf86',1.8);o+=D_("M-42 -240v-34",2.4)+G(a,-44,-286,1.1,1,-24)
    return o+C(0,-60,150,'url(#glow)','none',0).replace('/>',' opacity=".5"/>')
def falling(seed,n,fn,x0=20,x1=580,y0=20,y1=780):
    r=random.Random(seed);return ''.join(fn(r,r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(n))
lv=lambda cs:(lambda r,x,y:leaf(x,y,r.uniform(0,360),r.choice(cs),r.uniform(.9,1.5)))
snow=lambda r,x,y:dot(x,y,r.uniform(2,5),'#eef0f6')
DF=DEFS+SEP.format('s1','#8f8a92','#d9bfa3')+SEP.format('s2','#6d6a80','#c49a86')+SEP.format('s3','#4d5068','#8c8aa3')+SEP.format('s4','#45475f','#77778f')+SEP.format('s5','#5a5870','#9a8aa0')+'<radialGradient id="vig" cx=".5" cy=".46" r=".78"><stop offset=".55" stop-color="#2f2b42" stop-opacity="0"/><stop offset="1" stop-color="#2f2b42" stop-opacity=".5"/></radialGradient>'
def stars(n,seed,y1=420):
    r=random.Random(seed);return ''.join(star(r.uniform(0,600),r.uniform(0,y1),r.choice([2.5,3.5,5]),'#efe6cf') for _ in range(n))
def moon_(x,y,r_):return C(x,y,r_*2.6,'url(#glow)','none',0)+dot(x,y,r_,'#efe3c4',K,2)+dot(x-r_*.3,y-r_*.3,r_*.16,'#e2d3ae')+dot(x+r_*.3,y+r_*.25,r_*.22,'#e2d3ae')
def emit(n,g,labels=''):
    act_.clear();d,b=vectorize('<svg>'+dye(g,dict(k='#6c6a78',w='#f3eee5',z='#77707f'))+flat_("M0 0H600V800H0Z",'url(#vig)')+'</svg>',600,800,DF)
    d=re.sub(r'id="(\w+)"',rf'id="p{n}\1"',d);d=re.sub(r'url\(#(\w+)\)',rf'url(#p{n}\1)',d);b=re.sub(r'url\(#(\w+)\)',rf'url(#p{n}\1)',b)
    f=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="6 6 588 788">{d}<g stroke-linecap="round" stroke-linejoin="round">{b}</g>{labels}</svg>';write(f'story/s{n}.svg',f)
def lab(x,y,n_,t,anchor='middle'):
    sty='paint-order="stroke" stroke="#f6f0e5" stroke-width="7" stroke-linejoin="round"'
    tw=max(len(n_)*12.4,max(len(q) for q in t)*9.2)+22;h=34+len(t)*20
    return f'<g font-family="\'Patrick Hand\',\'Comic Neue\',sans-serif" text-anchor="middle" fill="#403d4a"><rect x="{x-tw/2:.0f}" y="{y-26}" width="{tw:.0f}" height="{h}" rx="13" fill="#f6f0e5" stroke="#403d4a" stroke-width="2.2"/><text x="{x}" y="{y}" font-size="25">{n_}</text>'+''.join(f'<text x="{x}" y="{y+22+i*20}" font-size="18.500" fill="#5b5767">{q}</text>'.replace('.500','.5') for i,q in enumerate(t))+'</g>'
hill=lambda y,c,d:flat_(f"M-10 {y}{d}V810H-10Z",c,1,K,2.4)
def tuft(seed,n,y0,y1,c='#6f7a64'):
    r=random.Random(seed);d=''
    for _ in range(n):x,y=r.uniform(10,590),r.uniform(y0,y1);d+=f"M{x-6:.0f} {y:.0f}l-4 -13M{x:.0f} {y:.0f}v-17M{x+6:.0f} {y:.0f}l4 -13"
    return D_(d,1.8,c)
def p1():
    g=rect(0,0,600,800,'url(#s1)')+dot(470,120,44,'#f0dcc0',K,2)+C(470,120,130,'url(#glow)','none',0)+G(cloud('#c9b8b4'),150,130,1.3)+G(cloud2('#c9b8b4',1),420,230,1)
    g+=hill(440,'#a9a58c',"Q150 380 320 430T610 400")+G(house(),462,424,.95)+D_("M452 428Q420 480 470 540T430 640",13,'#cdbda4')
    g+=hill(560,'#98a07e',"Q200 500 360 560T610 540")+tuft(1,26,600,780)
    g+=shadow(willowtree(0,0,1),215,640,1.12,1,.18,.35)+willowtree(215,640,1.15,seed=5)
    g+=fig(wim(view='b',arm='up',tx=.1),228,672,1.9)+O("M330 690Q322 640 362 632Q384 600 420 622Q456 606 470 640Q500 656 488 694Q410 712 330 690Z",'#7f8b6c',2.4)
    g=g[:g.rindex(O("M330 690Q322",'#7f8b6c',2.4)[:20])]+fig(wil('crouch'),412,700,1.75,sh=0)+O("M322 706Q314 662 352 658Q372 636 402 654Q440 640 462 660Q500 664 494 710Q410 726 322 706Z",'#7f8b6c',2.4)+D_("M346 684q10 -10 20 0M392 676q12 -10 24 0M440 690q10 -10 20 0M372 700q10 -8 20 0",1.8,'#a9b08c')
    return emit(1,g+falling(2,9,lv(['#c97f5e','#cf9468','#b59a6e']),30,570,300,760)+''.join(G(L("M0 0h9M0 6h9M0 12h6",'#5b5767',2),0,0) for _ in()))
def p2():
    g=rect(0,0,600,800,'#c9b7a4')+rect(0,0,600,560,'#cdbba8')+''.join(D_(f"M{x} 0V556",1.4,'#b8a590') for x in range(30,600,54))+rect(0,556,600,244,'#a88f7a')+D_("M0 556H600M0 616H600M0 684H600M0 760H600M90 556V616M320 556V616M500 616V684M200 616V684M400 684V760M120 684V760",1.8)+rect(0,540,600,18,'#b59d88',1,K,2)
    g+=O("M388 96H548V326H388Z",'#a48b75',2.6)+O("M400 108H536V314H400Z",'url(#s2)',2.2)+dot(500,160,20,'#f0dcc0',K,1.8)+flat_("M400 280Q440 244 480 272T536 258V314H400Z",'#8f8a70',1,K,1.6)+L("M468 108V314M400 210H536",K,8)+L("M468 108V314M400 210H536",'#c9b79f',4.5)+O("M378 326H558V340H378Z",WD1,2.2)+G(bt3(14),520,326,1.7)+G(cat_curl('#cbbfae'),428,326,1.25)
    g+=O("M40 170H150V290H40Z",'#c2a262',2.4)+O("M50 180H140V280H50Z",'#e6ddd0',1.6)+'<clipPath id="fr1"><path d="M50 180H140V280H50Z"/></clipPath><g clip-path="url(#fr1)">'+G(stu(dict(of='pinafore',c=('#7c8b99','','#b98b9c'),hs='bunhi',hc='#66636f',hc2='#a5606a',sk='#f1e0cf',seat=True,tx=.2),noex=1),78,303,.72)+G(stu(dict(of='waistcoat',c=('#7a6f8c','#8f6a72','#a5606a'),hs='slick',hc='#55525e',sk='#e6cdb6',seat=True,tx=-.2,blush=0),noex=1),114,303,.72)+'</g>'+D_("M95 170L120 140L146 170",2)
    g+=C(300,690,230,'#8f7a90',K,2.4,62)+C(300,690,200,'#b3a2b0',K,1.8,50)
    g+=fig(wil('walk'),248,706,3.1)
    cr=lambda c:O("M-44 0V-62H44V0Z",c,2)+D_("M-44 -42H44M-44 -20H44M-34 -62V0M34 -62V0",1.5)
    g+=fig(cr('#b59a78'),414,730,1.7)+fig(cr('#a58a6e'),420,624,1.25,1,0,0)+G(bk(2),418,540,1.55)+G(bk(1),420,494,1.5)
    g+=G(wim(arm='none',tx=-.75,ty=.1,mood='happy',mouth='tongue')+tube("M10 -42Q-8 -54 -36 -50",'#efe8dc')+dot(-36,-50,4.2,'#f1e0cf',K,1.8)+tube("M-9 -42Q-20 -46 -39 -38",'#efe8dc')+dot(-39,-38,4.2,'#f1e0cf',K,1.8),420,470,2.35)
    g+=G(O("M-12 0V-12Q0 -16 12 -12V0Q0 4 -12 0Z",'#f3eee5',1.6)+D_("M-12 -8h24M-12 -4h24",2.4,'#66636f')+D_("M12 0Q30 6 44 -2T70 4",3,'#f3eee5'),512,748,1.5)
    return emit(2,g)
def p3():
    g=rect(0,0,600,800,'url(#s2)')+stars(16,4,240)+moon_(500,110,32)+G(cloud('#8f7f8c'),420,200,1)
    g+=hill(430,'#8b8478',"Q120 390 300 430T610 410")+G(house(),520,430,.6)+hill(520,'#7d7d6a',"Q200 470 380 530T610 510")+fig(wim(view='b',arm='up'),506,590,1.0)+D_("M500 480l-6 -9M508 476v-11M516 480l6 -9",2)
    g+=O("M536 596Q532 520 540 470L566 470Q572 520 572 596Z",'#7d6f66',2.2)+dot(552,440,44,'#a5745a',K,2.2)+D_("M530 430q12 -10 24 0M548 452q12 -10 24 0",1.8,'#c97f5e')
    tr_=O("M20 812Q86 730 84 560Q80 300 30 -20H440Q392 280 398 540Q402 730 480 812Z",'#85736a',3)+D_("M120 60Q136 240 118 420M360 40Q340 200 352 330M150 620Q140 700 100 780M350 640Q366 720 410 786M210 30Q216 110 206 180M290 40Q280 120 290 190",2.6)
    hol="M136 690Q104 520 150 400Q236 300 326 400Q374 520 340 690Q236 740 136 690Z"
    g+=tr_+P(hol,'#5b4a48',K,3)+P("M150 690Q122 530 164 420Q236 340 312 420Q352 530 326 690Q236 726 150 690Z",'#453b42','none',0)+D_("M122 700Q88 520 138 390Q236 280 338 390Q392 520 354 700",2.4)+C(236,600,120,'url(#glow)','none',0).replace('/>',' opacity=".45"/>')
    g+=P("M160 690Q236 660 316 690Q236 726 160 690Z",'#b0785c',K,1.8)+falling(8,16,lv(['#c97f5e','#b0785c','#cf9468']),180,300,672,704)
    g+=G(wil('crouch'),238,694,2.3)+hill(740,'#6d6f5c',"Q200 720 360 744T610 730")+tuft(5,16,770,800,'#565a4a')
    g+=''.join(L(d,'#9aa27c',3) for d in())+falling(3,24,lv(['#c97f5e','#cf9468','#b59a6e','#a5606a']),10,590,40,780)
    return emit(3,g)
def p4():
    g=rect(0,0,600,800,'url(#s3)')+stars(20,9,260)
    # four winters pass over one sleeping girl
    for i,(x,c) in enumerate(((90,'#cf9468'),(230,'#eef0f6'),(370,'#98a791'),(510,'#c2a262'))):
        y=110+[14,-8,-8,14][i];g+=C(x,y,80,'url(#glow)','none',0).replace('/>',' opacity=".5"/>')+dot(x,y,38,'#efe3c4',K,2)
        if i<3:g+=dot(x+[18,4,-20][i],y-3,[34,0,34][i] or .1,'#5a5d76')
        g+=[leaf(x,y+76,30,c,1.7),''.join(D_("M0 -12V12M-10 -6L10 6M10 -6L-10 6",2.4,c).join([f'<g transform="translate({x} {y+66})">','</g>']) for _ in(1,)),leaf(x-4,y+78,-30,c,1.4)+leaf(x+5,y+78,30,c,1.4),flw(x,y+66,11,c)][i]
    g+=flat_("M-10 250Q160 200 300 226T610 236V810H-10Z",'#6d5f5e',1,K,3)+D_("M40 290Q60 420 40 560M560 280Q536 420 562 580M100 262Q110 300 100 340M500 262Q492 300 504 350",2.4)
    hol="M66 640Q34 430 130 330Q300 226 470 330Q566 430 534 640Q300 740 66 640Z"
    g+=P(hol,'#4a3f45',K,3)+P("M92 634Q64 440 150 354Q300 262 450 354Q538 440 508 634Q300 716 92 634Z",'#393440','none',0)+C(300,540,210,'url(#glow)','none',0).replace('/>',' opacity=".4"/>')
    g+=P("M96 640Q180 590 300 604Q430 590 506 640Q300 716 96 640Z",'#eef0f6',K,2)+falling(8,12,lv(['#a5745a','#b59a6e']),150,450,622,668)
    g+=shadow(wil('crouch',1),300,652,2.9,1,.2,.5)+G(wil('crouch',1),300,652,2.9)
    # roots hold her like a blanket
    for d in("M92 660Q170 600 224 640Q262 668 300 640","M508 660Q440 606 384 640Q340 668 310 650"):g+=L(d,K,17)+L(d,'#7d6a5e',12)
    g+=''.join(leaf(x,y,q,'#8fa088',1.2) for x,y,q in((176,612,-30),(436,616,30)))+zzz(392,392).replace('stroke="#111"','stroke="#d9d3e2"')
    g+=flat_("M-10 700Q160 670 300 704T610 690V810H-10Z",'#dfe2ec',1,K,2.6)+falling(11,46,snow)
    return emit(4,g)
def p5():
    g=rect(0,0,600,800,'url(#s4)')+stars(40,13,360)+moon_(140,130,50)
    g+=hill(430,'#8d90a6',"Q150 380 320 430T610 400")+G(house(0,1),430,424,1.25)+C(430,440,1,'#fff','none',0)
    g+=G(tree(random.Random(5),150,'#5f5b69')[0],90,470)+G(tree(random.Random(9),110,'#5f5b69')[0],560,470)
    g+=hill(520,'#b3b7c9',"Q200 470 380 520T610 500")+hill(610,'#d3d7e4',"Q160 570 330 610T610 590")
    foot=''.join(C(x,y,7,'#a9aec2','none',0,3.4) for x,y in((300,790),(322,776),(296,764),(318,752),(298,742),(318,732)))
    g+=foot+fig(wil('back'),308,716,1.75)
    g+=G(O("M-20 0V-24M0 0V-26M20 0V-22M40 0V-26",'none',4)+L("M-20 0V-24M0 0V-26M20 0V-22M40 0V-26M-26 -16H46",'#8b7a74',3.4),120,560,1.3)+tint(G(raven(0,0,1.0),160,522,1.3),None)
    return emit(5,g+falling(17,60,snow))
def lett(x,y,s,c):
    D={'W':"M0 -20L4 0L8 -13L12 0L16 -20",'I':"M0 -20V0",'L':"M0 -20V0H10",'O':"M8 -20A8 10 0 1 0 8 0A8 10 0 1 0 8 -20"};q=0;o=''
    for ch,wd in(('W',22),('I',7),('L',16),('L',16),('O',21),('W',18)):
        d=D[ch] if ch!='O' else "M8 -20Q-1 -20 -1 -10Q-1 0 8 0Q17 0 17 -10Q17 -20 8 -20Z";o+=G(L(d,c,3.2),q+(1 if ch=='O' else 0),0);q+=wd
    return G(o,x,y,s)
def p6():
    g=rect(0,0,600,800,'url(#s4)')+stars(26,21,260)+hill(330,'#8d90a6',"Q200 280 360 330T610 310")+hill(430,'#b3b7c9',"Q180 390 330 430T610 410")
    g+=''.join(L(f"M{x} -10Q{x+q*.5} {l*.5} {x+q} {l}",'#5f5b69',3) for x,q,l in((20,10,300),(60,-12,240),(104,8,330),(150,-8,200),(200,10,150),(250,-6,110),(420,8,130),(470,-10,190),(520,10,280),(560,-8,230),(590,6,340)))
    g+=hill(600,'#d3d7e4',"Q160 570 330 600T610 580")
    M=lambda k:'@';fr_="M-120 0V-230Q-120 -340 0 -340Q120 -340 120 -230V0Z";sd=unary_union([translate(sil(P(fr_,W,'none',0)),i*2.6,-i*1.5) for i in range(11)])
    st=P(geo(sd.simplify(.6)),'#7f8594',K,2.8,'data-f="1"')+P(fr_,'#a9adb9',K,2.6)+P("M-104 -8V-228Q-104 -324 0 -324Q104 -324 104 -228V-8Z",'none',K,1.4)+D_("M-90 -60l14 10l-4 16M84 -290l-10 18l8 12M96 -120l-14 8",1.8)
    st+=lett(-61,-190,1.22,'#4b4858')+D_("M-66 -156H-30M-20 -156H28M38 -156H68M-54 -134H-8M2 -134H56",3.4,'#6b6777')
    st+=G(D_("M0 0V-52M0 -52Q-26 -62 -28 -10M0 -52Q-14 -56 -15 -8M0 -52Q26 -62 28 -10M0 -52Q14 -56 15 -8M-10 2H10",3,'#5f5b69'),0,-226,1.15)
    st+=G(O("M-6 0Q-10 -9 -2 -10Q6 -11 8 -4Q9 2 0 2Z",'#8f9a84',1.6),-100,-4,2)+G(O("M-6 0Q-10 -9 -2 -10Q6 -11 8 -4Q9 2 0 2Z",'#8f9a84',1.6),96,-30,1.6)+O("M-124 6Q-126 -16 -90 -12Q-40 -24 0 -12Q50 -22 90 -12Q130 -14 124 8Q0 24 -124 6Z",'#eef0f6',2.2)+O("M-112 -262Q-90 -346 0 -348Q92 -346 114 -262Q94 -300 60 -314Q30 -300 0 -318Q-40 -300 -62 -312Q-92 -298 -112 -262Z",'#eef0f6',2.2)
    # a small striped bow and a wooden toy, left long ago
    g+=shadow(st,350,600,1.05,1,.2,.6)+G(st,350,600,1.05)
    g+=fig(O("M-20 0V-16Q-20 -22 -10 -22L-6 -36L8 -38L12 -24L20 -20V0H12V-10H-10V0Z",'#b59a78',2)+dot(4,-31,1.6,K)+D_("M-24 2Q0 12 26 2",3)+D_("M-20 -16l-8 8",2.4),496,650,1.5)
    g+=shadow(wil('walk',0),142,744,2.5,1,.22)+G(wil('walk'),142,744,2.5)
    g+=P("M197 556q-5 9 0 13q6 -4 0 -13Z",'#a9c4dc',K,1.3)
    return emit(6,g+falling(23,48,snow))
def p7():
    g=rect(0,0,600,800,'url(#s3)')+stars(44,31,520)+moon_(120,120,36)+G(cloud('#77758c'),110,330,1.2)+G(cloud2('#77758c',2),500,420,1.1)
    g+=G(school(),398,330,.98)+D_("M398 456Q360 520 420 560T380 640",2,'#efe6cf').replace('/>',' stroke-dasharray="2 12"/>')
    g+=hill(640,'#b3b7c9',"Q160 600 330 640T610 620")+hill(700,'#d3d7e4',"Q200 680 360 704T610 690")
    g+=fig(wil('walk'),250,772,2.7)
    g+=G(raven(0,0,1),388,462,2.7,-1)+O('M334 414l-26 10l4 12l26 -14Z','#f3eee5',1.8)+D_('M430 428l16 -8M436 448h18M430 468l14 8',2.6)
    g+=D_('M322 396l8 -12M336 398l12 -8',2)
    return emit(7,g+falling(33,30,snow))
def rows(n,names,bg,texts,pos,dc=''):
    g=bg;labs=''
    for (k_,kw,x,y,s,f_),(nm,tx) in zip(names,texts):
        g+=fig(hero(k_,**kw),x,y,s,f_)
    for (x,y),(nm,tx) in zip(pos,texts):labs+=lab(x,y,nm,tx)
    return emit(n,g+dc,labs)
def bgroom(c1,c2,fl_,arch):
    g=rect(0,0,600,800,c1)+flat_("M0 0H600V60H0Z",SHC,.12)
    for x in(40,230,420):g+=O(f"M{x} 340V130Q{x+70} 30 {x+140} 130V340Z",c2,2.4)+O(f"M{x+12} 340V136Q{x+70} 52 {x+128} 136V340Z",'url(#night)',2)+star(x+46,150,6,'#efe6cf')+star(x+94,200,5,'#efe6cf')+star(x+80,116,4,'#efe6cf')+L(f"M{x+70} 100V340M{x+12} 210H{x+128}",K,7)+L(f"M{x+70} 100V340M{x+12} 210H{x+128}",'#d9cdc4',3.6)
    g+=rect(0,340,600,16,WD1,1,K,2.2)+rect(0,356,600,444,fl_)+''.join(D_(f"M0 {y}H600",1.6,'#7f7280') for y in(356,392,440,500,574,664,770))+D_("M80 356L40 392M300 356V392M520 356L560 392M180 392L150 440M420 392L450 440M60 440L10 500M300 440V500M540 440L590 500M200 500L170 574M420 500L450 574M90 574L40 664M310 574V664M520 574L570 664M200 664L160 770M430 664L470 770",1.6,'#7f7280')
    return g+flat_("M0 356H600V420H0Z",SHC,.14)
T8=[('Pippa',['sneezes sparks']),('Barty',['a vampire who','eats carrots']),('Moss',['mushrooms and','one snail']),('Juniper',['loses her','button eye']),('Gus',['tiny werewolf,','always sleepy'])]
def p8():
    N8=[('pippa',dict(mood='happy',tx=.5,ty=.1),110,352,2.0,1),('barty',dict(tx=-.5,ty=.2),300,356,1.85,1),('moss',dict(tx=-.6,ty=.1),490,352,2.0,1),('juniper',dict(tx=.5,ty=0),180,712,2.02,1),('gus',dict(tx=-.6,mood='sleep',mouth='fang'),420,712,2.3,1)]
    return rows(8,N8,bgroom('#b9aeb9','#a48b75','#c2b2ae',0),T8,[(110,386),(300,386),(490,386),(180,744),(420,744)],G(cd(1),40,340,1.6)+G(bk(2),565,340,1.3))
T9=[('Isolde',['a shy ghost,','always knocks']),('Otis',['sees everything','with one eye']),('Nova',['lost in','the stars']),('Theo',['says little. His','raven says more']),('Ines',['paints on','everything'])]
def p9():
    N9=[('isolde',dict(tx=.5,ty=0),110,352,2.0,1),('otis',dict(tx=.5,ty=0),300,356,1.95,1),('nova',dict(tx=.6,ty=-.6),466,352,2.0,1),('theo',dict(tx=.5,ty=.1),180,712,2.02,1),('ines',dict(tx=-.7),420,712,2.02,1)]
    return rows(9,N9,bgroom('#a9b2a9','#94826f','#c4bba9',0),T9,[(110,386),(300,386),(490,386),(180,744),(420,744)],G(ow(1),50,340,1.4)+G(bt3(4),560,340,1.7))
def p10():
    g=rect(0,0,600,800,'#a99aac')+''.join(D_(f"M{x} 0V470",1.4,'#97889b') for x in range(20,600,46))+O("M176 470V210Q300 40 424 210V470Z",'#a48b75',3)+O("M196 470V216Q300 74 404 216V470Z",'#f0dcae',2.4)+C(300,300,230,'url(#glow)','none',0)+rect(0,462,600,16,'#8d7564',1,K,2.2)+rect(0,478,600,322,'#c9b9b6')+''.join(D_(f"M0 {y}H600",1.6,'#8f7f8c') for y in(520,580,660,760))+C(300,690,270,'#8f7a90',K,2.4,84)+C(300,690,236,'#b9a8b6',K,1.8,68)
    F=lambda n,x,y,s,**k:fig(hero(n,**k),x,y,s)
    g+=F('theo',96,548,1.62,tx=.6,ty=.2)+F('barty',206,552,1.6,tx=.4,ty=.3,arm='wave',ex='',mood='calm')+F('otis',398,548,1.6,tx=-.5,ty=.3)+F('nova',506,548,1.62,tx=-.5,ty=.2,arm='down',ex='')
    g+=F('pippa',66,664,1.8,tx=.7,ty=0,mood='happy',arm='cheer')+F('isolde',166,652,1.75,tx=.7,ty=.2,mood='happy',ex='')+F('ines',430,656,1.75,tx=-.8,mood='happy',mouth='smile',arm='down')+F('moss',534,664,1.8,tx=-.7,ty=-.1)
    g+=fig(wil('walk'),296,724,2.35)
    g+=F('juniper',140,782,1.95,tx=.6,ty=-.2,mouth='grin',arm='present')+F('gus',462,782,2.2,tx=-.6,ty=-.3,mouth='grin',mood='joy',arm='wave')
    return emit(10,g)
def p11():
    g=rect(0,0,600,800,'#8d7f94')+rect(0,0,600,800,'url(#s5)',.6)
    # a very tidy cupboard with one thing that does not belong
    g+=O("M50 60H550V700H50Z",'#8d7564',3)+O("M34 40H566V66H34Z",'#a08672',2.8)+O("M34 694H566V730H34Z",'#a08672',2.8)
    for y in(92,300,508):g+=O(f"M72 {y}H528V{y+176}H72Z",'#5b4d55',2.4)+flat_(f"M72 {y}H528V{y+26}H72Z",SHC,.4)
    r=random.Random(8)
    def rowb(x0,x1,y,h):
        o='';x=x0
        while x<x1-14:
            bw=r.uniform(18,34);bh=h*r.uniform(.62,.9)
            if x+bw>x1:break
            c=r.choice(BC);ic='#efe4cf';o+=O(f"M{x:.0f} {y}V{y-bh:.0f}H{x+bw:.0f}V{y}Z",c,2)+D_(f"M{x+4:.0f} {y-bh*.84:.0f}h{bw-8:.0f}M{x+4:.0f} {y-bh*.74:.0f}h{bw-8:.0f}",2,ic)+(star(x+bw/2,y-bh*.4,6,ic) if r.random()<.35 else '');x+=bw+1
        return o
    g+=rowb(76,250,266,170)+G(skull3(),292,266,2.5)+rowb(330,470,266,170)+G(cd(1),500,266,1.9)
    g+=rowb(76,190,474,170)
    g+=G(wil('crouch'),296,560,2.5).join(['<clipPath id="cb"><path d="M72 300H528V474H72Z"/></clipPath><g clip-path="url(#cb)">','</g>'])
    g+=rowb(196,404,474,96)+rowb(406,526,474,170)
    g+=rowb(76,160,682,170)+G(cat_loaf('#66636f','#55515f'),230,682,2.0)+rowb(300,420,682,170)+G(mon(4),462,682,2.2)+G(bt3(2),508,682,1.5)
    g+=rect(0,730,600,70,'#a88f8c',1,K,2.2)+C(300,200,1,'#fff','none',0)
    return emit(11,g)
def p12():
    g=rect(0,0,600,800,'#5b566f')+O("M330 640V190Q440 90 550 190V640Z",'#6f6484',3)+O("M348 640V196Q440 116 532 196V640Z",'#f0dcae',2.4)+C(440,380,300,'url(#glow)','none',0)
    g+=flat_("M0 640H600V810H0Z",'#77708a',1,K,2.4)+flat_("M348 640H532L470 810H60Z",'#f0dcae',.5)
    for n,x,y,s,k_ in(('theo',500,618,1.15,dict(tx=-.5)),('nova',420,626,1.2,dict(tx=.4,arm='down',ex='')),('gus',444,690,1.5,dict(tx=-.7,mood='happy',arm='wave')),('pippa',500,668,1.35,dict(tx=-.6,mood='happy',arm='down')),('otis',372,664,1.3,dict(tx=.5))):g+=fig(hero(n,**k_),x,y,s)
    g+=G(lantern(0,0),406,598,1.5)
    cu_=O("M-10 -10H250Q262 160 236 330Q226 520 262 810H-10Z",'#7a6f8c',3)+D_("M40 0Q56 300 40 800M96 0Q116 300 100 800M150 0Q172 280 156 800M206 0Q222 200 206 420",2.4)
    g+=shadow(wil('walk'),236,770,2.9,1,.2)+G(wil('walk'),236,770,2.9)+cu_.replace('M-10 -10H250Q262 160 236 330Q226 520 262 810','M-10 -10H214Q226 160 196 330Q176 520 206 810').replace("M206 0Q222 200 206 420","M196 0Q210 200 190 420")+O("M-10 0H600V34H-10Z",'#8b7868',2.6)+''.join(dot(x,40,9,'#c2a262',K,2) for x in(20,70,120,170,210))
    return emit(12,g)
PAGES=[p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12]
def scene():
    for p in PAGES:p()
    d,b=vectorize('<svg>'+dye(G(willow('walk'),60,140),dict(k='#66636f',w='#f7eee3',z='#55525e'))+'</svg>',400,400)
    write('img/willow.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="24 -2 76 92">{CSS}{d}{b}</svg>')
    return {}
