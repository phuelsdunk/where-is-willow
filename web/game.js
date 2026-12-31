// Where is Willow? One picture at a time: look around, find things, earn stars.
// Everything that is content lives in data/: pictures.json (story, levels) and riddles.json (what to find and where).
const load=f=>fetch(f).then(r=>{if(!r.ok)throw r.status;return r.json()});
Promise.all([load('data/pictures.json'),load('data/riddles.json'),load('data/loops.json')]).then(([{story:STORY,pictures},riddles,LOOPS])=>{
// ================= words
const WILLOW=['Not her. Willow never smiles.','Nope. Check the bow again.','Willow would like you to give up.','That one is not grumpy enough.'],NO=['Hmm, no. Look again.','A good guess, but no.','That one is innocent.','Nothing here. Or is there?'];
// Scene units: every picture is 1400 x 1330. A riddle is one tap area: middle (x,y) and radius (rx,ry).
const LEVELS=pictures.map(p=>({...p,cases:riddles.filter(r=>r.picture===p.id)}));
// ================= progress
const box=(k,val)=>{try{if(val===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(val))}catch(e){return null}};
const saved=box('willow-2')||{};
const prog=LEVELS.map(l=>({ok:new Set((saved[l.id]||{}).ok||[]),seen:new Set((saved[l.id]||{}).seen||[])}));
let told=!!saved.told;
const keep=()=>box('willow-2',Object.assign({told},...LEVELS.map((l,i)=>({[l.id]:{ok:[...prog[i].ok],seen:[...prog[i].seen]}}))));
// A picture opens when every riddle of the one before is solved, a shown solution counts too. What somebody already played stays open.
const full=i=>prog[i].ok.size+prog[i].seen.size>=LEVELS[i].cases.length,open=i=>!i||full(i-1)||prog[i].ok.size+prog[i].seen.size>0;
const HARD=s=>s>60?'Easy':s>30?'Medium':s>14?'Hard':'Very hard'; // shows = percent of Willow one can see, from build.py hidden
const SOLO=LEVELS.length<2; // build.py solo: one picture to test, no story and no menu
let L=Math.max(0,LEVELS.findIndex((_,i)=>!full(i))),LV=LEVELS[0],CASES=LV.cases,solved=prog[0].ok,seen=prog[0].seen,cur=0,W=CASES[0];
const done=()=>solved.size+seen.size>=CASES.length;
const $=i=>document.getElementById(i),stage=$('stage'),world=$('world'),halo=$('halo');
const calm=matchMedia('(prefers-reduced-motion: reduce)');
const LIM={x0:-120,y0:-110,x1:1520,y1:1440},MAX=9,PAD=.35;
let vw=innerWidth,vh=innerHeight,svg=null,v={x:700,y:640,k:1},drawn=null,found=false,timer=0,raf=0;

const haloSize=()=>Math.max(.42,Math.min(1,Math.max(W.rx,W.ry)/46));
const minK=()=>Math.min(vw/1440,vh/1500);
function clamp(){
  v.k=Math.min(MAX,Math.max(minK(),v.k));
  const hw=vw/2/v.k,hh=vh/2/v.k,c=(a,b,h,p)=>b-a<2*h?(a+b)/2:Math.min(b-h,Math.max(a+h,p));
  v.x=c(LIM.x0,LIM.x1,hw,v.x);v.y=c(LIM.y0,LIM.y1,hh,v.y);
}
// Moving is a cheap CSS transform; the vectors are redrawn at full sharpness as soon as you pause.
function sharpen(){
  clearTimeout(timer);timer=0;if(!svg)return;
  const w=vw*(1+2*PAD),h=vh*(1+2*PAD);
  world.style.width=w+'px';world.style.height=h+'px';
  svg.setAttribute('viewBox',[v.x-w/2/v.k,v.y-h/2/v.k,w/v.k,h/v.k].map(n=>n.toFixed(3)).join(' '));
  drawn={...v};place();
}
function place(){
  if(drawn){
    const s=v.k/drawn.k,w=vw*(1+2*PAD),h=vh*(1+2*PAD);
    world.style.transform=`translate(${vw/2+(drawn.x-v.x)*v.k-w/2*s}px,${vh/2+(drawn.y-v.y)*v.k-h/2*s}px) scale(${s})`;
  }
  if(found){
    halo.style.transform=`translate(${vw/2+(W.x-v.x)*v.k}px,${vh/2+(W.y-v.y)*v.k}px)`;
    const s=halo.firstElementChild;if(s)s.style.width=s.style.height=170*haloSize()*v.k+'px';
  }
}
function moved(){
  clamp();place();
  const far=drawn&&(Math.abs(drawn.x-v.x)*v.k>vw*PAD*.9||Math.abs(drawn.y-v.y)*v.k>vh*PAD*.9||v.k/drawn.k<.62);
  if(far)sharpen();else{clearTimeout(timer);timer=setTimeout(sharpen,110)}
}
const toScene=(px,py)=>({x:v.x+(px-vw/2)/v.k,y:v.y+(py-vh/2)/v.k});
function zoomAt(px,py,f){const a=toScene(px,py);v.k=Math.min(MAX,Math.max(minK(),v.k*f));v.x=a.x-(px-vw/2)/v.k;v.y=a.y-(py-vh/2)/v.k;moved()}
function glide(to,ms=650){
  cancelAnimationFrame(raf);const a={...v};if(calm.matches)ms=0;const t0=performance.now();
  const step=t=>{const p=ms?Math.max(0,Math.min(1,(t-t0)/ms)):1,e=1-(1-p)**3;v.k=a.k*(to.k/a.k)**e;v.x=a.x+(to.x-a.x)*e;v.y=a.y+(to.y-a.y)*e;moved();if(p<1)raf=requestAnimationFrame(step)};
  raf=requestAnimationFrame(step);
}
function start(){cancelAnimationFrame(raf);v={x:vw<700?LV.startX:700,y:650,k:Math.max(minK(),Math.min(vw/1000,vh/1250),vh/1500)};clamp();sharpen()}

// ---- pointers: drag, pinch, tap
const P=new Map();let trail=[],tap=null;
stage.addEventListener('pointerdown',e=>{
  cancelAnimationFrame(raf);stage.setPointerCapture(e.pointerId);P.set(e.pointerId,{x:e.clientX,y:e.clientY});
  tap=P.size===1?{x:e.clientX,y:e.clientY}:null;trail=[];stage.classList.add('drag');
});
stage.addEventListener('pointermove',e=>{
  const p=P.get(e.pointerId);if(!p)return;const n={x:e.clientX,y:e.clientY};
  if(tap&&Math.hypot(n.x-tap.x,n.y-tap.y)>8)tap=null;
  if(!tap)small(true);
  if(P.size===1){v.x-=(n.x-p.x)/v.k;v.y-=(n.y-p.y)/v.k;trail.push({t:e.timeStamp,...n});if(trail.length>6)trail.shift();P.set(e.pointerId,n);moved()}
  else if(P.size===2){
    const o=[...P].find(([i])=>i!==e.pointerId)[1],d0=Math.hypot(p.x-o.x,p.y-o.y),d1=Math.hypot(n.x-o.x,n.y-o.y);
    v.x-=(n.x-p.x)/2/v.k;v.y-=(n.y-p.y)/2/v.k;P.set(e.pointerId,n);if(d0>4)zoomAt((n.x+o.x)/2,(n.y+o.y)/2,d1/d0);
  }
});
function up(e){
  if(!P.delete(e.pointerId))return;
  if(P.size){trail=[];return}
  stage.classList.remove('drag');
  if(tap&&e.type==='pointerup'){check(tap.x,tap.y);tap=null;return}
  const a=trail[0],b=trail[trail.length-1];
  if(a&&b&&b.t>a.t&&e.timeStamp-b.t<60&&!calm.matches){
    let sx=(b.x-a.x)/(b.t-a.t),sy=(b.y-a.y)/(b.t-a.t),last=performance.now();
    const roll=t=>{const dt=Math.max(0,Math.min(40,t-last));last=t;v.x-=sx*dt/v.k;v.y-=sy*dt/v.k;const f=.994**dt;sx*=f;sy*=f;moved();if(Math.hypot(sx,sy)>.03)raf=requestAnimationFrame(roll)};
    if(Math.hypot(sx,sy)>.15)raf=requestAnimationFrame(roll);
  }
}
stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);
stage.addEventListener('wheel',e=>{e.preventDefault();cancelAnimationFrame(raf);small(true);zoomAt(e.clientX,e.clientY,Math.exp(-e.deltaY*(e.ctrlKey?.01:.0018)))},{passive:false});
stage.addEventListener('keydown',e=>{
  const s=90/v.k,m={ArrowLeft:[-s,0],ArrowRight:[s,0],ArrowUp:[0,-s],ArrowDown:[0,s]}[e.key];
  if(m){e.preventDefault();v.x+=m[0];v.y+=m[1];moved()}
  else if(e.key==='+'||e.key==='=')zoomAt(vw/2,vh/2,1.3);else if(e.key==='-')zoomAt(vw/2,vh/2,1/1.3);
});
$('in').onclick=()=>glide({...v,k:Math.min(MAX,v.k*1.7)},280);
$('out').onclick=()=>glide({...v,k:Math.max(minK(),v.k/1.7)},280);
$('fit').onclick=()=>glide({x:700,y:665,k:minK()},420);

// ---- music: one tune per picture. Browsers only allow sound after a tap, so it starts with the first one.
// <audio loop> leaves a gap, so Web Audio loops it. Each file runs a quarter second past both ends of the loop (see music.py), so the jump is between two equal spots.
const air=new AudioContext();let music=box('willow-music')!==0,song='',tune=null,playing='';
if(navigator.audioSession)navigator.audioSession.type='playback'; // iPhone: play in silent mode too, like <audio> does
function hum(){
  if(!music||!song||document.hidden)return;
  air.resume().catch(()=>{});if(playing===song)return;
  try{tune.stop()}catch(e){} // nothing was playing yet
  const s=playing=song,me=tune=air.createBufferSource();
  fetch(`music/${s}.mp3`).then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()}).then(b=>air.decodeAudioData(b)).then(b=>{
    if(tune!==me)return;
    me.buffer=b;me.loop=true;me.loopStart=.125;me.loopEnd=.125+LOOPS[s];me.connect(air.destination);me.start(0,.25);
  }).catch(()=>{if(tune===me)playing=''}); // the next tap tries again
}
function sing(s){song=s;hum()}
const knob=()=>$('sound').setAttribute('aria-pressed',music);
$('sound').onclick=e=>{e.stopPropagation();music=!music;box('willow-music',music?1:0);knob();music?hum():air.suspend()};knob();
addEventListener('click',hum);document.addEventListener('visibilitychange',()=>document.hidden?air.suspend():hum());

// ---- screens
const show=id=>{for(const s of['story','menu','game'])$(s).hidden=s!==id;document.body.classList.toggle('telling',id==='story');sing(id==='game'?LV.id:'story')};
const text=f=>fetch(f).then(r=>{if(!r.ok)throw r.status;return r.text()});
const toSvg=t=>{const s=document.importNode(new DOMParser().parseFromString(t,'image/svg+xml').documentElement,true);s.setAttribute('aria-hidden','true');s.setAttribute('preserveAspectRatio','xMidYMid slice');return s};

// ---- the story
let pg=0;const pages=[];
function pageAt(i){
  if(i<0||i>=STORY.length||pages[i])return;
  const d=pages[i]=document.createElement('div');$('page').append(d);
  text(`story/s${i+1}.svg`).then(t=>d.append(toSvg(t))).catch(()=>{pages[i]=0;d.remove()});
}
function turn(i){
  if(i>=STORY.length)return endStory();
  pg=Math.max(0,i);pageAt(pg);pageAt(pg+1);pages.forEach((d,j)=>d&&d.classList.toggle('on',j===pg));
  $('line').textContent=STORY[pg];$('prev').disabled=!pg;$('fwd').textContent=pg===STORY.length-1?'Find her':'Next';
  $('dots').innerHTML=STORY.map((_,j)=>`<i class="${j===pg?'on':''}"></i>`).join('');
}
function tell(){show('story');turn(0)}
function endStory(){told=true;keep();menu()}
$('fwd').onclick=()=>turn(pg+1);$('prev').onclick=()=>turn(pg-1);$('skip').onclick=endStory;
let sx0=null;$('page').onpointerdown=e=>sx0=e.clientX;
$('page').onpointerup=e=>{if(sx0===null)return;const d=e.clientX-sx0,r=$('page').getBoundingClientRect();sx0=null;turn(Math.abs(d)>40?pg+(d<0?1:-1):pg+(e.clientX-r.left<r.width*.28?-1:1))};
addEventListener('keydown',e=>{if($('story').hidden||e.target.closest('button')&&e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;if(e.key==='ArrowRight'||e.key===' ')turn(pg+1);if(e.key==='ArrowLeft')turn(pg-1)});

// ---- the pictures to choose from
const NUM=['ten','eleven','twelve','thirteen','fourteen','fifteen'][LEVELS.length-10]||LEVELS.length;
const MOOD=n=>n===0?`Willow is hiding. In ${NUM} places.`:n===1?'Found once. She pretends not to care.':n<4?`Found ${n} times. She almost smiled.`:n<7?`Found ${n} times. She has started to count.`:n<LEVELS.length?`Found ${n} times. She hides a little better now.`:`Found ${NUM} times. Somebody always comes looking.`;
const STAR=(c='#f4cf57',s='#8a6c35')=>`<svg viewBox="-13 -13 26 26" aria-hidden="true"><path d="${starPath(11)}" fill="${c}" stroke="${s}" stroke-width="1.8" stroke-linejoin="round"/></svg>`;
const LOCK='<svg viewBox="0 0 24 24" aria-label="Locked" stroke="#403d4a" stroke-width="2" stroke-linejoin="round"><path d="M7.5 11V7.5a4.5 4.5 0 0 1 9 0V11" fill="none"/><path d="M5 11h14v9.5H5Z" fill="#c9bfd4"/></svg>';
let sure=false;
function menu(){
  if(SOLO){if(full(0)){prog[0].ok.clear();prog[0].seen.clear();keep()}return play(0)}
  show('menu');cancelAnimationFrame(raf);
  $('mood').textContent=MOOD(prog.filter(p=>p.ok.has(0)).length);
  $('levels').innerHTML=LEVELS.map((l,i)=>!open(i)?`<li><button class="lv" disabled><img src="img/${l.id}.webp" alt=""><span><b>${i+1}. ${l.name}</b><small>${LOCK} ${HARD(l.shows)}</small></span></button></li>`:`<li><button class="lv" data-i="${i}" aria-pressed="${i===L}"><img src="img/${l.id}.webp" alt=""><span><b>${i+1}. ${l.name}</b><small>${STAR(prog[i].ok.size?undefined:'#e6dccb',prog[i].ok.size?undefined:'#8b8290')} ${prog[i].ok.size} of ${l.cases.length} · ${HARD(l.shows)}</small></span></button></li>`).join('');
  sure=false;const any=prog.some(p=>p.ok.size+p.seen.size);$('wipe').disabled=!any;$('wipe').textContent=any?'Clear all stars':'No stars yet';
}
$('levels').onclick=e=>{const b=e.target.closest('.lv');if(!b)return;L=+b.dataset.i;const f=document.activeElement===b;menu();if(f)$('levels').querySelectorAll('.lv')[L].focus()};
$('go').onclick=()=>play(L);$('again').onclick=tell;
// clearing takes two taps, so nobody loses their stars by accident
$('wipe').onclick=()=>{if(!sure){sure=true;$('wipe').textContent='Really clear all? The pictures lock again';return}for(const p of prog){p.ok.clear();p.seen.clear()}keep();L=0;menu();$('wipe').textContent='All stars are cleared'};
let tuck=0,loaded=-1;
function play(i){
  L=i;LV=LEVELS[i];CASES=LV.cases;solved=prog[i].ok;seen=prog[i].seen;show('game');vw=innerWidth;vh=innerHeight;
  stage.setAttribute('aria-label',LV.name+'. Drag to look around, zoom with the buttons, and tap what you find.');
  $('place').textContent=LV.name;$('top').classList.add('open');clearTimeout(tuck);tuck=setTimeout(()=>$('top').classList.remove('open'),3200);
  let c=CASES.findIndex((_,j)=>!solved.has(j)&&!seen.has(j));pick(c<0?0:c);
  if(loaded===i){start();return}
  loaded=-1;svg=null;world.textContent='';$('wait').textContent=LV.wait;$('wait').hidden=false;
  text(`levels/${LV.id}.svg`).then(t=>{if(L!==i)return;svg=toSvg(t);svg.setAttribute('preserveAspectRatio','xMidYMid meet');world.replaceChildren(svg);loaded=i;$('wait').hidden=true;start()}).catch(()=>{$('wait').textContent='The picture did not load. Please go back and try again.'});
}
$('badge').onclick=()=>SOLO||menu();

// ---- the search
let n=0,mini=0,back=0,hinted=false;
// The riddle box goes small while you look around, so it does not cover the picture.
function small(on){clearTimeout(mini);document.body.classList.toggle('mini',on);$('pic').setAttribute('aria-expanded',!on)}
$('clue').onclick=e=>{if(!e.target.closest('button'))small(false)};
$('pic').onclick=()=>small(!document.body.classList.contains('mini'));
const inside=(p,t,pad)=>((p.x-t.x)/(t.rx+pad))**2+((p.y-t.y)/(t.ry+pad))**2<=1;
function check(px,py){
  if(found||!svg)return;
  const p=toScene(px,py);
  if(inside(p,W,9/v.k))return win();
  const d=document.createElement('div');d.className='miss';d.style.left=px+'px';d.style.top=py+'px';stage.append(d);setTimeout(()=>d.remove(),600);
  const other=CASES.some((c,i)=>i!==cur&&!solved.has(i)&&!seen.has(i)&&inside(p,c,2)),T=cur===0?WILLOW:NO;
  $('t2').textContent=other?'Interesting… remember this for another riddle.':T[n++%T.length];
  if(other)small(false);
  clearTimeout(back);back=setTimeout(()=>{if(!found)$('t2').textContent=W.ask},2600);
}
const starPath=r=>'M'+Array.from({length:10},(_,i)=>{const q=i%2?r*.48:r,a=i*Math.PI/5;return (q*Math.sin(a)).toFixed(2)+' '+(-q*Math.cos(a)).toFixed(2)}).join('L')+'Z';
// inline style: the <style> inside the picture rounds all line ends on the page and would fill the gaps
const ASK='<svg viewBox="0 -1.5 24 29" fill="none" aria-hidden="true"><path d="M6 8.2C5.6 .8 18.6 .8 18.2 8.2C18 12.2 12 11.6 12 16.2" stroke="#403d4a" stroke-width="7.4" stroke-linecap="round"/><path d="M6 8.2C5.6 .8 18.6 .8 18.2 8.2C18 12.2 12 11.6 12 16.2" stroke="#f6f0e5" stroke-width="5" stroke-linecap="round"/><path d="M6 8.2C5.6 .8 18.6 .8 18.2 8.2C18 12.2 12 11.6 12 16.2" stroke="#403d4a" stroke-width="5" stroke-dasharray="2.6 2.9" style="stroke-linecap:butt"/><circle cx="12" cy="23.7" r="2.4" fill="#f6f0e5" stroke="#403d4a" stroke-width="1.4"/></svg>',FACE=$('pic').innerHTML;
function draw(){
  $('pic').innerHTML=cur?ASK:FACE;$('t1').textContent=W.name;$('t2').textContent=W.ask;
  $('cases').innerHTML=CASES.map((c,i)=>`<li><button data-i="${i}" class="${solved.has(i)?'ok':seen.has(i)?'seen':''}" aria-current="${i===cur}" aria-label="Riddle ${i+1}: ${c.name}${solved.has(i)?', solved':seen.has(i)?', solution shown':''}"><svg viewBox="-13 -13 26 26"><path d="${starPath(11)}"/></svg></button></li>`).join('');
}
function pick(i){
  cur=i;W=CASES[i];found=hinted=false;$('hint').textContent='Hint';small(false);clearTimeout(back);
  document.body.classList.remove('won');halo.classList.remove('on');halo.innerHTML='';draw();
}
function win(shown){
  found=true;small(false);document.body.classList.add('won');if(shown){if(!solved.has(cur))seen.add(cur)}else{solved.add(cur);seen.delete(cur)}keep();draw();clearTimeout(back);
  const ringOf=(c,r,s,cls,off)=>`<g class="orbit ${cls}">`+Array.from({length:c},(_,i)=>{const a=(i+off)*2*Math.PI/c,z=s*(i%2?.72:1);return `<g transform="translate(${(r*Math.cos(a)).toFixed(1)} ${(r*Math.sin(a)).toFixed(1)}) rotate(${i*31%60-30})"><path class="tw" style="animation-delay:${-i*.23}s" d="${starPath(z)}" fill="#f4cf57" stroke="#8a6c35" stroke-width="1.3" stroke-linejoin="round"/></g>`}).join('')+'</g>';
  halo.innerHTML=`<svg viewBox="-85 -85 170 170"><g id="ring"><circle r="57" fill="none" stroke="#fbe9ae" stroke-width="7" opacity=".45"/><path d="M57 0C58 32 32 57 0 57C-32 58 -58 31 -57 0C-57 -32 -31 -58 1 -57C33 -57 58 -31 56 3" fill="none" stroke="#f4cf57" stroke-width="3" stroke-linecap="round"/>${ringOf(12,57,8,'',0)}${ringOf(7,73,4.6,'back',.5)}</g></svg>`;
  halo.classList.add('on');place();
  const all=done();
  $('t1').textContent=shown?'Here!':W.won;$('t2').textContent=(shown?'Well hidden, wasn’t it? Tap its star later to try again.':W.end);$('next').textContent=all?(SOLO?'Play again':L<LEVELS.length-1?'Next picture':'Finish'):'Next';
  mini=setTimeout(()=>small(true),4200);
  glide({x:W.x,y:W.y+(vh<700?14:0),k:Math.max(v.k,Math.min(vw,vh)/(300*Math.max(.62,haloSize())))},800);
}
$('next').onclick=()=>{
  if(done()){if(L<LEVELS.length-1)play(L+1);else menu();return}
  let i=cur;do i=(i+1)%CASES.length;while(solved.has(i)||seen.has(i));
  pick(i);if(v.k>1.2)glide({...v,k:Math.max(minK(),Math.min(vw/520,vh/800))},600);
};
$('cases').onclick=e=>{const b=e.target.closest('button');if(b)pick(+b.dataset.i)};
// First press: words, and the view moves near the spot. Second press: the solution.
$('hint').onclick=()=>{
  if(!svg)return;
  if(hinted)return win(true);
  hinted=true;small(false);$('hint').textContent='Solution';clearTimeout(back);$('t2').textContent=W.hint;const k=Math.max(minK(),Math.min(vw,vh*.7)/430),s=W.x<700?1:-1;
  glide({x:W.x+s*70,y:W.y-55,k},700);
};
addEventListener('resize',()=>{vw=innerWidth;vh=innerHeight;if(!$('game').hidden&&svg){clamp();sharpen()}});
told||SOLO?menu():tell();
}).catch(e=>{console.error(e);document.body.insertAdjacentHTML('beforeend','<p class="oops">Willow is hiding too well. Please load the page again.</p>')});
