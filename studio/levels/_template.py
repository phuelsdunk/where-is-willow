from willow import *
def scene():
    USED.clear();N[0]=0;D=770;S=Lv(D,11);w,r=S.w,S.r;KK=S.K   # 11 = random seed, any number
    # 1 ---- the place: S.room(...) for indoors, S.land(...) for outdoors
    S.room(tiles('#d8d2cc','#9a8f9e'),'#a7b5b6','#c3cfcd');S.shadeup()
    # 2 ---- furniture: solid boxes and tables with things on top (u,v = place on the top)
    S.solid(60,300,60,120,50,W1,W2,W3,[(20,30,bk(2)),(30,90,cd(1))])
    table3(S,300,260,160,60,50,W1,W2,W3,[(30,30,bt3(8)),(110,24,G(cat_curl(),0,-2))])
    # 3 ---- Willow, partly covered by something with a bigger x+y
    S.put(520,150,tag('willow',WIL('walk')),150,12);S.solid(530,190,50,40,60,W1,W2,W3)
    # 4 ---- the same 25 kids as everywhere, all busy (crew() tells who is missing), one adult, Theo's raven Poe
    KK('pippa',420,420,arm='nose',mood='sleep',mouth='o',tx=.6,ty=0)
    KK('barty',200,520,arm='hip',mood='bored',mouth='fang',tx=-.6,ty=.2)
    # 5 ---- seven riddle objects, each in a tag()
    S.put(600,600,tag('duck',duck()),40,10)
    # 6 ---- small life on the floor, bats and clouds in front
    S.bits_([(700,700,G(ow(1),0,0)),(100,700,G(bits(4),0,0))])
    w.fg.append(G(tint(bat2(),'#484659'),340,130));crew();return S.finish('NAME')
