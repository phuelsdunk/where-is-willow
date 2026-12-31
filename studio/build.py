#!/usr/bin/env python3
"""Where is Willow? The workshop.

  build.py woods pool          draw levels, update web/data/riddles.json
  build.py all                 draw every level and the story
  build.py look woods 700 600 300   zoom into a picture: middle x y, width -> out/look.png  (several spots: repeat x y w)
  build.py find woods          list the riddles of one picture (compact)
  build.py check               are all riddles, files and targets fine?
  build.py sheet               contact sheets of all kids and things -> docs/img/
  build.py catalog             rewrite the function list in docs/catalog.md
  build.py thumb woods 430 180 560  menu picture from x y width
  build.py hidden              how much of Willow can one see? Measures all pictures, sorts them from easy to hard
  build.py solo woods          one picture as its own small game in out/solo/woods, to publish as an artifact and test
  build.py new attic "The attic"    start a new level from the template
"""
import sys,os,json,ast,subprocess,importlib,shutil
from concurrent.futures import ProcessPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);WEB=ROOT+'/web/';OUT=ROOT+'/out/'
sys.path.insert(0,HERE);os.makedirs(OUT,exist_ok=True)
RID,PIC=WEB+'data/riddles.json',WEB+'data/pictures.json'
read=lambda p:json.load(open(p,encoding='utf8'))
line=lambda r:json.dumps(r,ensure_ascii=False,separators=(',',':'))
rows=lambda L:'[\n'+',\n'.join(map(line,L))+'\n]'
def write_riddles(R):open(RID,'w',encoding='utf8').write(rows(R)+'\n')
def write_pictures(d):open(PIC,'w',encoding='utf8').write('{\n"story":'+rows(d['story'])+',\n"pictures":'+rows(d['pictures'])+'\n}\n')
def ids():return [p['id'] for p in read(PIC)['pictures']]

def draw(name):
    t=importlib.import_module('levels.'+name).scene() or {}
    f=WEB+f'levels/{name}.svg';return name,t,os.path.getsize(f)//1024 if os.path.exists(f) else 0
def build(names):
    R=read(RID)
    with ProcessPoolExecutor(min(len(names),os.cpu_count() or 1)) as ex:
        for name,t,kb in ex.map(draw,names):
            print(name,kb,'KB')
            mine={r['tag'] for r in R if r['picture']==name}
            for r in R:
                if r['picture']!=name or not r['tag']:continue
                q=t.get(r['tag'])
                if not q:print('  LOST',r['name'],'- no tag',r['tag'])
                elif r['pin']:
                    if abs(q['x']-r['x'])>q['rx']+r['rx'] or abs(q['y']-r['y'])>q['ry']+r['ry']:print('  PIN IS FAR AWAY',r['name'],q)
                elif any(r[k]!=q[k] for k in q):r.update(q);print('  moved',r['name'],q)
            free={k:(q['x'],q['y']) for k,q in t.items() if k not in mine}
            if free:print('  tags without a riddle:',free)
    write_riddles(R)

def chrome(url,png,w,h):
    exe=next(filter(None,map(shutil.which,('google-chrome','chromium','chromium-browser'))),None) or sys.exit('needs Chrome')
    subprocess.run([exe,'--headless','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--window-size={w},{h}',f'--screenshot={png}','file://'+url],stderr=subprocess.DEVNULL,timeout=90)
def page(cells,png,w,h):
    open(OUT+'page.html','w').write('<body style="margin:0;background:#a9b08c;font:15px sans-serif">'+cells);chrome(OUT+'page.html',png,w,h)
def look(name,*n):
    n=list(map(float,n)) or [700,665,1400];S=open(WEB+f'levels/{name}.svg').read();spots=[n[i:i+3] for i in range(0,len(n),3)];c=''
    W=1400 if spots[0][2]>=1400 else 900
    for i,(x,y,w) in enumerate(spots):
        h=w*(.95 if w>=1400 else .85);open(OUT+f'z{i}.svg','w').write(S.replace('viewBox="0 0 1400 1330"',f'viewBox="{x-w/2} {y-h/2} {w} {h}"',1));c+=f'<img src="z{i}.svg" width={W} style="float:left;margin:0 4px 4px 0">'
    k=min(2,len(spots));page(c,OUT+'look.png',k*(W+4),int(W*(.95 if spots[0][2]>=1400 else .85)+4)*((len(spots)+1)//2));print(OUT+'look.png')
def thumb(name,x,y,w):
    from PIL import Image
    x,y,w=map(float,(x,y,w));h=w*.75;S=open(WEB+f'levels/{name}.svg').read().replace('viewBox="0 0 1400 1330"',f'viewBox="{x} {y} {w} {h}"',1);open(OUT+'t.svg','w').write(S)
    page('<img src="t.svg" width=1280>',OUT+'t.png',1280,960);Image.open(OUT+'t.png').convert('RGB').resize((640,480),Image.LANCZOS).save(WEB+f'img/{name}.webp',quality=82);print('ok')

def see(name): # Willow as a flat pink shape: whatever is still pink in the finished picture can be seen
    import io,numpy as np,willow as Q
    from PIL import Image
    m=importlib.import_module('levels.'+name);keep=[]
    m.WIL=lambda p:Q.P(Q.geo(Q.sil(Q.WIL(p))),'#ff00ff','none',0,'data-f="1"');sys.modules['willow.world'].write=lambda n,svg:keep.append(svg);m.scene()
    f=OUT+f'see-{name}';open(f+'.svg','w').write(keep[0]);open(f+'.html','w').write(f'<body style="margin:0"><img src="see-{name}.svg" width=2800>');chrome(f+'.html',f+'.png',2800,2660)
    a=np.asarray(Image.open(f+'.png').convert('RGB')).astype(int);y,x=np.where((a[...,0]-a[...,1]>70)&(a[...,2]-a[...,1]>70))
    if not len(x):return name,0,None
    return name,round(100*len(x)/4/Q.sil(Q.WIL('walk')).area,1),[int(v/2) for v in(x.min(),y.min(),x.max(),y.max())]
def hidden(*names):
    d=read(PIC)
    with ProcessPoolExecutor(os.cpu_count() or 1,max_tasks_per_child=1) as ex:
        for name,q,spot in ex.map(see,names or ids()):
            print(name,q,'% visible at',spot);next(p for p in d['pictures'] if p['id']==name)['shows']=q
    d['pictures'].sort(key=lambda p:-p.get('shows',0));write_pictures(d);print(' > '.join(p['id'] for p in d['pictures']))
def solo(name):
    o=OUT+'solo/'+name;shutil.rmtree(o,ignore_errors=True);d=read(PIC);p=next(p for p in d['pictures'] if p['id']==name)
    for f in('data','levels','music','img'):os.makedirs(f'{o}/{f}')
    for f in('style.css','game.js','data/loops.json',f'levels/{name}.svg',f'music/{name}.mp3','img/willow.svg'):shutil.copy(WEB+f,f'{o}/{f}')
    json.dump(dict(story=[],pictures=[p]),open(o+'/data/pictures.json','w'));json.dump([r for r in read(RID) if r['picture']==name],open(o+'/data/riddles.json','w'))
    s=open(WEB+'index.html',encoding='utf8').read();import re
    s=re.sub('<title>.*?</title>',f"<title>{p['name']} (Where is Willow?)</title>",s);s=re.sub('(<meta name="claude:search" content=").*?"',lambda m:m[1]+f"A test version of one picture from the hidden-picture game Where is Willow: {p['name']}. Drag and zoom, find Willow, a grumpy girl with a big striped bow, and solve eight small riddles with hints.\"",s)
    open(o+'/index.html','w',encoding='utf8').write(s);print(o)

def find(name):
    for i,r in enumerate(q for q in read(RID) if q['picture']==name):print(i,r['name'],'|',r['tag'] or '-',(r['x'],r['y'],r['rx'],r['ry']),'pin' if r['pin'] else '','|',r['ask'])
def check():
    bad=[];R=read(RID);d=read(PIC);loops=read(WEB+'data/loops.json');K={'picture','name','tag','x','y','rx','ry','pin','ask','hint','won','end'}
    for n in['story']+[p['id'] for p in d['pictures']]:
        if n not in loops:bad.append(f'{n}: no loop length, run python3 studio/music.py {n}')
    for p in d['pictures']:
        mine=[r for r in R if r['picture']==p['id']]
        for f in(f"levels/{p['id']}.svg",f"music/{p['id']}.mp3",f"img/{p['id']}.webp"):
            if not os.path.exists(WEB+f):bad.append('missing web/'+f)
        if len(mine)!=8:bad.append(f"{p['id']}: {len(mine)} riddles instead of 8")
        if not mine or mine[0]['name']!='Find Willow':bad.append(p['id']+': the first riddle must be Find Willow')
        elif abs(mine[0]['x']-p['startX'])<289:bad.append(p['id']+': Willow is on the first phone screen, change startX')
    q=[p.get('shows',0) for p in d['pictures']]
    if q!=sorted(q,reverse=True):bad.append('pictures are not sorted from easy to hard, run build.py hidden')
    for r in R:
        if set(r)!=K:bad.append(f"{r.get('name')}: wrong fields {set(r)^K}")
        elif not(0<r['x']<1400 and 0<r['y']<1330 and r['rx']>=5 and r['ry']>=5):bad.append(f"{r['picture']}/{r['name']}: bad place")
        if r['picture'] not in {p['id'] for p in d['pictures']}:bad.append('unknown picture '+r['picture'])
    for i in range(len(d['story'])):
        if not os.path.exists(WEB+f'story/s{i+1}.svg'):bad.append(f'missing story page {i+1}')
    print('\n'.join(bad) or f"all fine: {len(d['pictures'])} pictures, {len(R)} riddles");sys.exit(bool(bad))

def catalog():
    o=''
    for m in('people','things','scenery','world','draw'):
        s=open(HERE+f'/willow/{m}.py',encoding='utf8').read();o+=f'\n**{m}.py** `'
        L=[]
        for n in ast.parse(s).body:
            if isinstance(n,ast.FunctionDef):L.append(f'{n.name}({ast.unparse(n.args).replace(" ","")})')
            if isinstance(n,ast.ClassDef):L.append(n.name+'{'+' '.join(f'{f.name}({ast.unparse(f.args).replace(" ","")[2:]})' for f in n.body if isinstance(f,ast.FunctionDef) and f.name!='__init__')+'}')
        o+=' · '.join(L)+'`\n'
    p=ROOT+'/docs/catalog.md';s=open(p,encoding='utf8').read();mark='<!-- generated by build.py catalog -->';open(p,'w',encoding='utf8').write(s[:s.index(mark)+len(mark)]+'\n'+o);print('ok')
def sheet():
    from willow import CAST,H_,kid,WIL,vectorize,dye,DEFS,CSS,G,INKS
    import willow as Q
    n_=[0]
    def cell(n,g,w=80,h=80): # one file per drawing, so gradient ids never clash
        d,b=vectorize('<svg>'+dye(G(g,w/2,h-14),INKS)+'</svg>',w+40,h+40,DEFS);n_[0]+=1
        open(OUT+f'c{n_[0]}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{CSS}{d}{b}</svg>')
        return f'<div style="display:inline-block;vertical-align:bottom;text-align:center;margin:2px"><img src="c{n_[0]}.svg" width={w*1.3:.0f}><div>{n}</div></div>'
    os.makedirs(ROOT+'/docs/img',exist_ok=True)
    c=cell('WIL walk',WIL('walk'),100,156)+cell('WIL back',WIL('back'),100,156)+cell('WIL crouch',WIL('crouch'),100,156)
    page(c+''.join(cell(n,kid(n),100,156) for n in [*H_,*CAST]),ROOT+'/docs/img/kids.png',1230,730)
    c=''
    for f,k in dict(pap=13,bk=9,bt3=20,cd=11,fl_cd=5,pk=4,fr=4,ow=3,bits=15,mon=5,monster=4,ghost_=4).items():
        for i in range(k):
            try:c+=cell(f'{f}({i})',getattr(Q,f)(i),62,104 if f=='ghost_' else 72)
            except Exception as e:print('skip',f,i,e)
    for f in'cat_loaf cat_arch cat_yarn cat_walk cat_curl hedgehog bigfoot fox crab penguin duck lily bottle_msg bust cage worm armchair fire teapot jelly gingerbread mouse_chef mouse_booth fish_in_bag snowman lake_monster igloo sledge old_willow dino armour mummy hatching_egg broken_statue starfish stone_lion mermaid parrot baby_kraken backpack high_striker street_lamp ball_bin duck_tub mousehouse trumpet bread lantern'.split():
        fn=getattr(Q,f,None)
        if fn:
            big=f in'bigfoot lake_monster old_willow dino armour mummy stone_lion mermaid high_striker street_lamp duck_tub mousehouse armchair broken_statue snowman backpack mouse_booth ball_bin sledge fire cage bust'.split()
            try:c+=cell(f,fn(*{'lantern':(0,0),'teapot':('#a5707a',)}.get(f,())),*((330,215) if f=='dino' else (150,310) if f in('high_striker','street_lamp') else (190,230) if f=='old_willow' else (120,136) if big else (72,72)))
            except Exception as e:print('skip',f,e)
    page(c,ROOT+'/docs/img/things.png',1400,2000)
def new(name,title):
    p=HERE+f'/levels/{name}.py'
    if os.path.exists(p):sys.exit('exists already')
    open(p,'w').write(open(HERE+'/levels/_template.py').read().replace('NAME',name));d=read(PIC);d['pictures'].append(dict(id=name,name=title,wait='Lighting the candles…',startX=400));write_pictures(d)
    R=read(RID);R.append(dict(picture=name,name='Find Willow',tag='willow',x=700,y=600,rx=30,ry=60,pin=False,ask='',hint='',won='You found Willow!',end=''));write_riddles(R);print(p)

if __name__=='__main__':
    a=sys.argv[1:]
    if not a:print(__doc__)
    elif a[0] in('look','find','check','sheet','catalog','thumb','new','hidden','solo'):globals()[a[0]](*a[1:])
    else:build(ids()+['story'] if a==['all'] else a)
