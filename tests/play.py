#!/usr/bin/env python3
"""Plays the real game in a phone-sized browser: story, menu, music and every riddle.
python3 tests/play.py            everything
python3 tests/play.py pool fair  only these pictures
python3 tests/play.py --shots    also save screenshots of every answer to out/"""
import sys,os,re,json,threading,functools,http.server,shutil
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));WEB=ROOT+'/web';OUT=ROOT+'/out';os.makedirs(OUT,exist_ok=True)
shots='--shots' in sys.argv;only=[a for a in sys.argv[1:] if a[0]!='-']
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=WEB));threading.Thread(target=srv.serve_forever,daemon=True).start()
pics=json.load(open(WEB+'/data/pictures.json',encoding='utf8'));bad=[]
def ok(c,msg):
    if not c:bad.append(msg);print('  FAIL',msg)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or None,args=['--no-sandbox'])
    g=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True).new_page();g.set_default_timeout(9000)
    g.on('pageerror',lambda e:ok(0,f'script error: {e}'))
    g.on('response',lambda r:ok(r.status<400 or 'googleapis' in r.url,f'{r.status} {r.url}'))
    # a small window into the game, only for this test
    js=open(WEB+'/game.js',encoding='utf8').read();end='told||SOLO?menu():tell();';assert end in js
    g.route('**/game.js',lambda r:r.fulfill(body=js.replace(end,'window.E=s=>eval(s);'+end),content_type='text/javascript'));ev=lambda s:g.evaluate('s=>E(s)',s)
    def loop(n): # the music at both ends of the loop must be the same, or one hears the jump
        g.wait_for_function("E('tune&&tune.buffer')")
        d=ev("(()=>{const r=tune.buffer.sampleRate,x=tune.buffer.getChannelData(0),a=Math.round(tune.loopStart*r),b=Math.round(tune.loopEnd*r);let d=0,s=0;for(let i=-r*.05|0;i<r*.05;i++){d+=(x[a+i]-x[b+i])**2;s+=x[a+i]**2}return Math.sqrt(d/s)})()")
        print(n,'loop seam',round(d,3));ok(d<.2,f'{n}: one hears the loop, difference {d:.2f}')
    g.goto(f'http://127.0.0.1:{srv.server_address[1]}/');g.wait_for_selector('#page svg')
    for i in range(len(pics['story'])):
        g.wait_for_timeout(120);ok(g.inner_text('#line')==pics['story'][i],f'story page {i+1}');g.click('#fwd')
    ok(g.is_visible('#menu'),'menu after the story');ok(ev("air.state==='running'"),'music plays after the first tap');loop('story')
    for n,pic in enumerate(pics['pictures']):
        if only and pic['id'] not in only:continue
        if only:ev('prog.slice(0,%d).forEach((p,i)=>LEVELS[i].cases.forEach((_,j)=>p.ok.add(j)))'%n);ev('menu()')
        ok(g.locator('.lv').nth(n).is_enabled(),pic['id']+': opens after the picture before')
        if n+1<len(pics['pictures']) and not only:ok(g.locator('.lv').nth(n+1).is_disabled(),pic['id']+': the next picture is still locked')
        g.locator('.lv').nth(n).click();g.click('#go');g.wait_for_selector('#world svg');g.wait_for_timeout(350)
        ok(ev('song')==pic['id'],pic['id']+': own music');loop(pic['id'])
        ok(ev("(()=>{const c=CASES[0],x=vw/2+(c.x-v.x)*v.k;return x<0||x>vw})()"),pic['id']+': Willow is on the first screen')
        N=ev('CASES.length')
        for i in range(N):
            ev('pick(%d)'%i);ev('glide({x:W.x,y:W.y+20,k:2.2},0)');g.wait_for_timeout(90)
            if i==3:g.click('#hint');ok(g.inner_text('#t2')==ev('W.hint'),f"{pic['id']} {i}: hint");g.click('#hint');ok(g.inner_text('#t1')=='Here!',f"{pic['id']} {i}: solution")
            else:g.mouse.click(*ev('[vw/2+(W.x-v.x)*v.k,vh/2+(W.y-v.y)*v.k]'));ok(g.inner_text('#t1')==ev('W.won'),f"{pic['id']} {i}: tap finds {ev('W.name')}")
            if shots:g.wait_for_timeout(900);g.screenshot(path=f"{OUT}/{pic['id']}-{i}.png")
        if n==0:
            box=lambda:g.is_visible('#cases')
            ev('pick(0)');ok(box(),'a new riddle opens the box');g.mouse.move(200,300);g.mouse.down();g.mouse.move(200,340);g.mouse.up();ok(not box(),'dragging makes the box small')
            g.click('#pic');ok(box(),'a tap makes the box big');g.mouse.move(200,300);g.mouse.wheel(0,100);g.wait_for_timeout(90);ok(not box(),'zooming makes the box small');g.click('#hint');ok(box(),'the hint opens the box')
        ok(ev('done()'),pic['id']+': all riddles done');print(pic['id'],N,'riddles');g.click('#badge')
    g.reload();g.wait_for_selector('.lv');n=lambda:sum(int(q) for t in g.locator('.lv small').all_inner_texts() for q in re.findall(r'(\d+) of',t));ok(n()>0,'stars are saved')
    if not only:
        g.click('#wipe');ok(n()>0,'one tap must not clear the stars');g.click('#wipe');ok(n()==0,'two taps clear all stars');ok(g.is_visible('#wipe'),'the clear button stays')
        g.reload();g.wait_for_selector('.lv');ok(n()==0,'stars stay cleared');ok(g.is_disabled('#wipe'),'nothing left to clear')
    b.close()
print('\n'.join(bad) or 'everything works');sys.exit(bool(bad))
