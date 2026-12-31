"""One looping tune per picture, played by small home-made synths. python3 studio/music.py ship  -> web/music/ship.mp3 (needs ffmpeg)"""
import numpy as np,re,sys,subprocess,wave,json,multiprocessing
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
import os,tempfile
TMP=tempfile.gettempdir();WEB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','web','music')
SR=44100;LAP=SR//4;R=np.random.default_rng(7)
NN={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def hz(n):
    m=re.match(r'([a-g])([#b]?)(-?\d)',n);return 440*2**((NN[m[1]]+{'#':1,'b':-1,'':0}[m[2]]+12*(int(m[3])+1)-69)/12)
def parse(s):
    out=[];t=0
    for k in s.replace('|',' ').split():
        n,d=k.split('/');d=float(d);v=1.
        if n[-1]=='!':n=n[:-1];v=1.35
        if n[-1]=='?':n=n[:-1];v=.6
        if n!='r':out.append((t,d,[hz(q) for q in n.split('+')],v))
        t+=d
    return out,t
class Song:
    def __init__(s,bpm,beats,swing=0,tail=3.2,wet=.22,size=2.2):
        s.b=60/bpm;s.n=beats;s.sw=swing;s.L=int(beats*s.b*SR);s.N=s.L+int(tail*SR);s.dry=np.zeros((2,s.N));s.wet=np.zeros((2,s.N));s.w=wet;s.size=size
    def t(s,b):
        i=np.floor(b);f=b-i
        if s.sw:f=f*(s.sw/.5) if f<=.5 else s.sw+(f-.5)*(1-s.sw)/.5
        return (i+f)*s.b
    def mix(s,x,at,g=1,pan=0,wet=1):
        i=int(at*SR)
        if i>=s.N:return
        x=x[:s.N-i];l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)
        s.dry[0,i:i+len(x)]+=x*g*l;s.dry[1,i:i+len(x)]+=x*g*r;s.wet[0,i:i+len(x)]+=x*g*l*wet;s.wet[1,i:i+len(x)]+=x*g*r*wet
    # --- plucked / struck: one note at a time
    def pl(s,line,ins,g=.3,pan=0,at=0,wet=1,rep=1,hum=.008,**k):
        ev,T=parse(line) if isinstance(line,str) else line
        for q in range(rep):
            for t,d,fs,v in ev:
                t0=s.t(at+q*T+t);du=s.t(at+q*T+t+d)-t0
                for i,f in enumerate(fs):s.mix(ins(f,du,**k),max(0,t0+R.uniform(-hum,hum)+i*k.get('strum',0)),g*v*R.uniform(.9,1.06),pan,wet)
    # --- singing / bowed / blown: a connected phrase
    def sing(s,line,timbre,g=.2,pan=0,at=0,wet=1,rep=1,glide=.05,vib=(5.4,.006,.25),att=.07,rel=.12,legato=.97,noise=0,n=20,voices=1,det=0,octave=1):
        ev,T=parse(line)
        for vc in range(voices):
            dt=(vc-(voices-1)/2)*det;N=int((s.t(at+rep*T)+.6)*SR);f=np.zeros(N);a=np.zeros(N);last=None;vd=np.zeros(N)
            for q in range(rep):
                for t,d,fs,v in ev:
                    i0=int((s.t(at+q*T+t)+R.uniform(-.006,.012)*(1+2*vc))*SR);i0=max(i0,0);i1=int(s.t(at+q*T+t+d*legato)*SR);fr=fs[min(vc,len(fs)-1)]*octave*2**(dt/1200)
                    if last is None:f[:i0]=fr
                    f[i0:]=fr
                    m=i1-i0;e=np.ones(m)*v;A=min(int(att*SR),m//2);Q=min(int(rel*SR),m//2)
                    e[:A]*=np.sin(np.linspace(0,np.pi/2,A))**1.5;e[A:]*=1-.18*np.linspace(0,1,m-A);
                    a[i0:i1]=np.maximum(a[i0:i1],e);
                    tail=np.exp(-np.arange(int(rel*SR*3))/(rel*SR));z=min(len(tail),N-i1);a[i1:i1+z]=np.maximum(a[i1:i1+z],e[-1]*tail[:z] if m else 0)
                    vd[i0:i1]=np.clip((np.arange(m)/SR-vib[2])/.35,0,1);last=fr
            c=np.exp(-1/(glide*SR*.5+1));lf=lfilter([1-c],[1,-c],np.log(f+1e-9),zi=[np.log(f[0]+1e-9)*c])[0]
            c2=np.exp(-1/(.012*SR));a=lfilter([1-c2],[1,-c2],a)
            tt=np.arange(N)/SR;rate=vib[0]*(1+.05*vc);lf+=vib[1]*vd*np.sin(2*np.pi*rate*tt+vc*1.7+.4*np.sin(.9*tt))*1.0
            x=timbre(np.exp(lf),a,n)
            if noise:
                w=sosfilt(butter(2,[900,5200],'band',fs=SR,output='sos'),R.standard_normal(N));x+=w*a*noise
            s.mix(x,0,g/np.sqrt(voices),pan+(vc-(voices-1)/2)*.35 if voices>1 else pan,wet)
    def save(s,name,lvl=-22.5,lp=9000):
        n=int(s.size*SR);t=np.arange(n)/SR;ir=R.standard_normal((2,n))*np.exp(-t*6.9/s.size);ir[:,:int(.012*SR)]*=.2
        ir=sosfilt(butter(1,[180,4200],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
        o=s.dry+s.w*np.stack([fftconvolve(s.wet[c],ir[c])[:s.N] for c in(0,1)])
        # the tail of the ending rings into the beginning, so the loop has no seam
        y=o[:,:s.L].copy();T=o[:,s.L:];y[:,:T.shape[1]]+=T
        y=np.concatenate([y[:,-SR:],y],1) # the filters warm up on the ending, so they leave no seam either
        y=sosfilt(butter(1,lp,'low',fs=SR,output='sos'),y);y=sosfilt(butter(2,45,'high',fs=SR,output='sos'),y)[:,SR:]
        y*=10**(lvl/20)/np.sqrt((y**2).mean());pk=np.abs(y).max();y=np.tanh(y/.8)*.8
        # MP3 pads both ends with silence: add a quarter second of the ending in front and of the beginning behind, game.js loops between them
        y=np.concatenate([y[:,-LAP:],y,y[:,:LAP]],1)
        w=wave.open(f'{TMP}/{name}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y.T*32767).astype('<i2').tobytes());w.close()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{TMP}/{name}.wav','-c:a','libmp3lame','-b:a','112k',f'{WEB}/{name}.mp3'],check=True)
        print(name,round(s.L/SR,1),'s  peak before limit',round(pk,2));return name,s.L/SR
# ================= instruments
def per(f):P=SR/f;N=int(P);return N,min(.82,max(.18,P-N))
def T_(d):return np.arange(int(d*SR))/SR
def bass(f,d,**k): # upright bass, plucked with a finger
    L=min(d+.25,1.6);N,fr=per(f);x=np.zeros(int(L*SR));b=R.standard_normal(N);b=lfilter([.25],[1,-.75],b);b-=b.mean();x[:N]=b
    a=np.zeros(N+2);a[0]=1;a[N]=-(1-fr)*.994;a[N+1]=-fr*.994;y=lfilter([1],a,x);t=T_(L)[:len(y)]
    y=y/np.abs(y).max()+.5*np.sin(2*np.pi*f*t)*np.exp(-t*3)+.12*np.exp(-t*90)*R.standard_normal(len(t))
    e=np.ones(len(y));z=int(.09*SR);i=min(int(d*.95*SR),len(y)-z);e[i:i+z]=np.linspace(1,0,z);e[i+z:]=0;return sosfilt(butter(2,1500,'low',fs=SR,output='sos'),y*e)
def pizz(f,d,**k):
    L=.7;N,fr=per(f);x=np.zeros(int(L*SR));b=R.uniform(-1,1,N);b=lfilter([.5],[1,-.5],b);x[:N]=b-b.mean();a=np.zeros(N+2);a[0]=1;a[N]=-(1-fr)*.99;a[N+1]=-fr*.982
    y=lfilter([1],a,x);t=T_(L)[:len(y)];y=y/np.abs(y).max()*np.exp(-t*5.5)+.35*np.sin(2*np.pi*f*t)*np.exp(-t*9);y[-600:]*=np.linspace(1,0,600);return sosfilt(butter(1,[110,3400],'band',fs=SR,output='sos'),y)
def gtr(f,d,strum=0,mute=0,**k):
    L=min(d,1.4)+.1 if not mute else .16;N,fr=per(f);x=np.zeros(int(L*SR));b=R.uniform(-1,1,N);x[:N]=b-b.mean();a=np.zeros(N+2);a[0]=1;a[N]=-(1-fr)*.996;a[N+1]=-fr*.994
    y=lfilter([1],a,x);y/=np.abs(y).max()+1e-9;t=T_(L)[:len(y)];y*=np.exp(-t*(2.2 if not mute else 14));y[-400:]*=np.linspace(1,0,400);return sosfilt(butter(1,[140,3800],'band',fs=SR,output='sos'),y)
def struck(ps,dec):
    def f_(f,d,**k):
        L=k.get('ring',2.2);t=T_(L);y=sum(a*np.sin(2*np.pi*f*r_*t)*np.exp(-t*dec*q) for r_,a,q in ps if f*r_<15000);y*=1-np.exp(-t*900);y[-900:]*=np.linspace(1,0,900);return y
    return f_
box=struck([(1,1,1),(2.0,.25,1.6),(3.01,.3,2.4),(5.4,.16,5),(8.9,.07,9)],2.6)
celesta=struck([(1,1,1),(4.0,.22,3),(2.0,.12,1.5),(6.3,.05,7)],2.4)
marimba=struck([(1,1,1),(3.9,.3,4),(9.2,.08,9)],6.5)
def vibes(f,d,**k):
    t=T_(2.6);y=(np.sin(2*np.pi*f*t)+.28*np.sin(2*np.pi*4*f*t)*np.exp(-t*5)+.06*np.sin(2*np.pi*10*f*t)*np.exp(-t*16))*np.exp(-t*1.7)*(1+.28*np.sin(2*np.pi*4.6*t));y[-900:]*=np.linspace(1,0,900);return y*(1-np.exp(-t*600))
def pad(f,d,**k): # soft bellows chord
    L=d+.12;t=T_(L);y=0
    for c in(-9,0,8):
        g=f*2**(c/1200);y=y+sum(np.sin(2*np.pi*g*h*t+h*c)*w for h,w in((1,1),(2,.55),(3,.5),(4,.22),(5,.2),(6,.1),(7,.07)) if g*h<9000)
    A=int(.04*SR);Q=int(.1*SR);e=np.ones(len(t));e[:A]=np.linspace(0,1,A);e[-Q:]=np.linspace(1,0,Q);return y*e/3*(1+.05*np.sin(2*np.pi*5*t))
def pipe(f,d,**k): # fairground organ
    L=d*.86+.05;t=T_(L);w=f*(1+.004*np.sin(2*np.pi*6.2*t));p=2*np.pi*np.cumsum(w)/SR;y=np.sin(p)+.42*np.sin(2*p)+.2*np.sin(3*p)+.13*np.sin(4*p)+.35*np.sin(p*1.0045)+.05*R.standard_normal(len(t))*np.exp(-t*50)*4
    A=int(.015*SR);Q=int(.05*SR);e=np.ones(len(t));e[:A]=np.linspace(0,1,A);e[-Q:]=np.linspace(1,0,Q);return y*e
def bank(w,shape=None):
    def go(f,a,n):
        p=2*np.pi*np.cumsum(f)/SR;y=np.zeros(len(f));am=np.clip(a,0,1.3)
        for h in range(1,n+1):
            fh=f*h;g=w(h,fh,am);g=np.where(fh<14000,g,0);y+=np.sin(p*h+h*h*.7)*g
        return y*a
    return go
G_=lambda f,c,b:np.exp(-((f-c)/b)**2)
cello=bank(lambda h,f,a:h**-1.05*(.45+1.1*G_(f,230,110)+.9*G_(f,480,160)+.55*G_(f,1100,420)+.25*G_(f,2300,800))*(.55+.45*a if h>4 else 1))
violin=bank(lambda h,f,a:h**-.95*(.35+.7*G_(f,460,170)+.7*G_(f,900,300)+.7*G_(f,2600,900)+.2*G_(f,4200,1200))*(.5+.5*a if h>3 else 1))
mute_tpt=bank(lambda h,f,a:(.18 if h==1 else .3)*(.16+1.2*G_(f,1500,520)+.8*G_(f,2700,800)+.35*G_(f,700,250))*(a**(.25*min(h,6))))
trumpet=bank(lambda h,f,a:h**-.55*(.4+.9*G_(f,1100,700))*np.clip(a,0,1.2)**(.32*h))
clar=bank(lambda h,f,a:(1/h if h%2 else .12/h)*(.7+.6*G_(f,1400,700)))
bassoon=bank(lambda h,f,a:h**-.8*(.3+1.4*G_(f,480,160)+.5*G_(f,1150,300)))
ooh=bank(lambda h,f,a:h**-1.1*(.12+1.5*G_(f,330,150)+.9*G_(f,760,190)+.1*G_(f,2600,350)))
aah=bank(lambda h,f,a:h**-.9*(.1+1.2*G_(f,700,190)+.9*G_(f,1150,200)+.25*G_(f,2700,350)))
saw_=bank(lambda h,f,a:(1. if h==1 else .1 if h==2 else .03/h)) # a musical saw / theremin
tuba=bank(lambda h,f,a:h**-1.2*(.6+1*G_(f,240,130)))
GV=dict(glide=.16,vib=(4.9,.013,.12),att=.22,rel=.3,noise=.05,voices=3,det=11,n=16)
BW=dict(glide=.045,vib=(5.5,.0062,.22),att=.09,rel=.1,noise=.018,n=22)
BR=dict(glide=.022,vib=(5.2,.0055,.38),att=.035,rel=.05,legato=.9,noise=.01,n=18)
# --- percussion
def noiseb(d,lo,hi,dec,att=.002):
    t=T_(d);return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),R.standard_normal(len(t)))*np.exp(-t*dec)*(1-np.exp(-t/att))
def brush():return noiseb(.32,1500,7500,11,.03)
def tap():return noiseb(.14,900,6000,32)
def ride():
    t=T_(.7);return (sum(np.sin(2*np.pi*q*t+q) for q in(3170,4210,5333,6421,7919,2489))*.09+.35*noiseb(.7,5000,12000,7)[:len(t)])*np.exp(-t*6)
def hat():return noiseb(.07,6000,13000,60)
def kick():t=T_(.28);return np.sin(2*np.pi*(52*t+22*(1-np.exp(-t*28))/28*6))*np.exp(-t*13)
def snap():return noiseb(.09,1500,3600,60)+.6*np.sin(2*np.pi*2100*T_(.09))*np.exp(-T_(.09)*90)
def block(f=900):t=T_(.12);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.6*t))*np.exp(-t*45)
def drop():t=T_(.16);return np.sin(2*np.pi*(520*t+2600*t*t))*np.exp(-t*26)*(1-np.exp(-t*300))
def clink(f=2300):t=T_(.5);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.53*t)+.3*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*11)
def bell(f=420):t=T_(3);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*1.5)+.5*np.sin(2*np.pi*f*.5*t)+.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*5))*np.exp(-t*1.5)*np.clip((3-t)*4,0,1)
def wind(d,c=600):
    t=T_(d);n=R.standard_normal(len(t));y=sosfilt(butter(2,[c*.5,c*1.6],'band',fs=SR,output='sos'),n);return y*(.35+.65*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*t*.23+1)))
def owl():t=T_(.42);e=np.sin(np.pi*t/.42)**1.2;return np.sin(2*np.pi*(345*t+8*np.sin(np.pi*t/.42)/3))*e+.15*np.sin(2*np.pi*690*t)*e
def cricket():t=T_(.5);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*np.sin(np.pi*t/.5)*((t*9)%1<.55)
def creak():t=T_(.7);f=170+60*np.sin(np.pi*t/.7);p=np.cumsum(f)/SR;return sosfilt(butter(2,[300,1700],'band',fs=SR,output='sos'),((p%1)<.12)*1.)*np.sin(np.pi*t/.7)*.8
def hits(s,beats,fn,g,pan=0,wet=.6):
    for b in beats:s.mix(fn(),s.t(b),g*R.uniform(.8,1.1),pan,wet)
def swingkit(s,a,b,g=1,rideon=1):
    for i in range(a,b):
        s.mix(brush(),s.t(i),.10*g,-.15,.6)
        if i%2:s.mix(tap(),s.t(i),.16*g,-.1,.6);s.mix(hat(),s.t(i),.07*g,.3,.5)
        if rideon:
            s.mix(ride(),s.t(i),.05*g,.35,.5)
            if i%2:s.mix(ride(),s.t(i+.5),.035*g,.35,.5)
        if i%4==0:s.mix(kick(),s.t(i),.22*g,0,.2)
# ================= the tunes
def story(): # Willow's lullaby: music box, one cello, somebody humming far away
    s=Song(88,144,wet=.4,size=3);A="a4/1 d5/1 f5/1 | e5/2 d5/1 | a5/2 g5/1 | f5/3 | g4/1 c5/1 e5/1 | d5/2 c5/1 | bb4/1 a4/1 g4/1 | a4/3 "
    B="f5/1 e5/1 f5/1 | g5/2 a5/1 | bb5/1 a5/1 g5/1 | f5/3 | e5/1 d5/1 e5/1 | f5/2 d5/1 | c#5/1 e5/1 g5/1 | "
    s.pl(A,box,.2,.1);s.pl(B+"a5/3",box,.17,.1,at=24);s.pl(A,box,.13,.1,at=72);s.pl(B+"d5/3",box,.15,.1,at=120)
    ch="d3 d3 bb2 bb2 c3 c3 g2 a2 bb2 c3 g2 d3 a2 d3 a2 a2".split();up=dict(d3="f3+a3",bb2="d3+f3",c3="e3+g3",g2="bb2+d3",a2="c#3+e3")
    for q in range(3):s.pl(' '.join(f"{c}/1 {up[c]}/1 {up[c]}/1" for c in ch),pizz,.26,-.25,at=48*q)
    c1="d3/3 f3/3 d3/3 bb2/3 e3/3 g3/3 d3/3 c#3/3 "
    s.sing("a3/2 d4/1 f4/3 e4/2 d4/1 bb3/3 g3/2 c4/1 e4/3 d4/1 bb3/1 g3/1 a3/3 f4/2 e4/1 e4/3 d4/2 bb3/1 a3/3 c#4/3 d4/2 f4/1 e4/2 c#4/1 d4/3",cello,.07,-.15,at=48,**BW)
    s.sing(c1+"f3/3 e3/3 d3/3 a2/3 c#3/3 d3/3 e3/3 d3/3",cello,.058,-.15,at=96,**BW)
    s.sing("r/24 f4+d4+a3/6 e4+c4+g3/6 d4+bb3+g3/6 c#4+a3+e3/3 d4+a3+f3/3",ooh,.062,.3,at=96,**GV);return s
def classroom(): # sneaky swing with a muted trumpet
    s=Song(118,128,.64,wet=.2);W={'g':"g2/1 bb2/1 d3/1 e3/1",'g2':"g2/1 f#2/1 f2/1 e2/1",'c':"c3/1 eb3/1 g3/1 e3/1",'d':"d3/1 c3/1 a2/1 f#2/1",'eb':"eb3/1 d3/1 bb2/1 g2/1",'am':"a2/1 c3/1 eb3/1 d3/1"}
    F='g g2 g g2 c c g g2 am d g d g g2 am d'.split();E='c c g g eb eb am d'.split();form=F+E+F[:8]
    s.pl(' '.join(W[k] for k in form),bass,.36,0,wet=.25)
    C={'g':"f4+bb4+d5",'g2':"e4+bb4+d5",'c':"eb4+bb4+d5",'d':"f#4+c5+eb5",'eb':"g4+bb4+d5",'am':"g4+c5+eb5"}
    s.pl(' '.join(f"r/1.5 {C[k]}?/.5 r/1 {C[k]}?/1" if i%2 else f"r/1 {C[k]}?/.5 r/2.5" for i,k in enumerate(form)),vibes,.095,.35)
    M="r/.5 d4/.5 g4/.5 bb4/.5 a4/.5 g4/.5 r/1 | c#5!/.5 d5/1.5 r/2 | r/.5 d4/.5 g4/.5 bb4/.5 c5/.5 bb4/.5 g4/1 | e4/.5 f4/.5 g4/1 r/2 | r/.5 g4/.5 c5/.5 eb5/.5 d5/.5 c5/.5 r/1 | f#4!/.5 g4/1.5 r/2 | bb4/.5 a4/.5 g4/.5 f4/.5 e4/.5 g4/.5 r/1 | r/4 "
    M2="c5/.5 d5/.5 eb5/1 c5/.5 a4/.5 r/1 | f#4/.5 a4/.5 c5/1 bb4/.5 a4/.5 r/1 | g4/1 bb4/.5 d5/.5 r/2 | c5/.5 bb4/.5 a4/.5 f#4/.5 r/2 | g4/.5 g4/.5 r/.5 bb4/.5 r/.5 d5!/1.5 | r/4 | eb5/.5 d5/.5 c5/.5 a4/.5 bb4/.5 a4/.5 f#4/1 | g4/1 r/3 "
    s.sing(M+M2,mute_tpt,.27,-.2,**BR)
    s.sing("g4/3 a4/1 bb4/4 d5/3 c5/1 bb4/4 g4/2 bb4/2 d5/2 eb5/2 c5/3 a4/1 f#4/4",clar,.13,.2,at=64,glide=.03,vib=(5,.004,.4),att=.05,rel=.06,n=15)
    s.sing(M,mute_tpt,.27,-.2,at=96,**BR);s.pl("r/4 r/2 d6/.5 bb5/.5 r/1 r/4 r/2 g5/.5 e5/.5 r/1 r/4 r/2 d6/.5 c#6/.5 r/1 r/4 g5/.5 bb5/.5 d6/1 r/2",vibes,.15,.35,at=96)
    swingkit(s,0,128,1.);hits(s,[i for i in range(128) if i%2 and (i<32 or i>=96)],snap,.10,.2);return s
def library(): # one cello alone among the books, on tiptoe
    s=Song(76,96,.6,wet=.45,size=3.2)
    s.pl(("c2/1 r/.5 g2/.5 eb3/1 r/1 | c2/1 r/.5 g2/.5 d3/1 r/1 | ab2/1 r/.5 eb3/.5 c3/1 r/1 | g2/1 r/.5 d3/.5 b2/1 r/1 | "*4)+("f2/1 r/.5 c3/.5 ab3/1 r/1 | c2/1 r/.5 g2/.5 eb3/1 r/1 | d3/1 r/.5 ab2/.5 f3/1 r/1 | g2/1 r/.5 d3/.5 f3/1 r/1 | "*2),pizz,.85,-.2)
    A="r/1 g3/.5 c4/.5 eb4/2 | d4/1 c4/.5 b3/.5 c4/2 | r/1 ab3/.5 c4/.5 f4/1.5 eb4/.5 | d4/3 r/1 | r/1 g3/.5 c4/.5 eb4/1.5 g4/.5 | f4/1 eb4/.5 d4/.5 eb4/2 | c4/.5 ab3/.5 f3/1 ab3/1 c4/1 | b3/3 r/1 "
    s.sing(A,cello,.10,.1,at=16,**BW)
    s.sing("ab4/2 g4/1 f4/1 | g4/3 eb4/1 | f4/1.5 eb4/.5 d4/1 ab3/1 | g3/2 b3/2 | c4/2 f4/2 | eb4/3 g3/1 | ab3/1 c4/1 b3/.5 d4/.5 f4/1 | eb4/.5 d4/.5 c4/3 ",cello,.105,.1,at=64,**BW)
    s.pl("r/3 g5/.5 eb5/.5 | r/4 | r/3 c6/.5 ab5/.5 | r/2 b5/1 r/1",celesta,.10,.45,at=0);s.pl("r/3 eb6/.5 c6/.5 | r/4 | r/3.5 f6/.5 | d6/1 r/3",celesta,.10,.45,at=48)
    hits(s,[i*4+2 for i in range(24)],lambda:block(1500),.035,.5);hits(s,[i*4 for i in range(24)],lambda:block(1150),.035,.5);return s
def cemetery(): # waltz for two trumpets and the ancestors
    s=Song(138,192,wet=.28,size=2.6);H='a a e e e e a a a a d d e e a a'.split()+'d d a a e e a a d d a a e e a a'.split();R_=dict(a=('a2','e3',"c4+e4+a4"),e=('e2','b2',"b3+d4+g#4"),d=('d3','a2',"d4+f4+a4"))
    s.pl(' '.join(f"{R_[k][i%2]}/1 {R_[k][2]}/1 {R_[k][2]}/1" for i,k in enumerate(H+H)),gtr,.36,-.3,strum=.012);s.pl(' '.join(f"{R_[k][i%2]}/2 r/1" for i,k in enumerate(H+H)),bass,.3,0,wet=.3)
    A="e5+c5/2 a4+e4/1 | c5+a4/3 | b4+g#4/1 c5+a4/1 d5+b4/1 | e5+c5/3 | d5+b4/2 b4+g#4/1 | g#4+e4/3 | c5+a4/1 b4+g#4/1 c5+a4/1 | a4+e4/3 | e5+c5/2 a5+f5/1 | g5+e5/2 e5+c5/1 | f5+d5/1 e5+c5/1 d5+b4/1 | f5+d5/3 | e5+b4/1 d5+g#4/1 b4+e4/1 | c5+a4/1 b4+g#4/2 | a4+e4/3 | r/3"
    tw=dict(glide=.02,vib=(5.6,.008,.25),att=.03,rel=.06,legato=.92,noise=.008,voices=2,det=5,n=16)
    s.sing(A,trumpet,.13,0,at=0,**tw)
    s.sing("f5/3 a5/3 e5/3 c5/3 d5/2 b4/1 g#4/3 a4/1 b4/1 c5/1 e5/3 f5/2 d5/1 a4/3 c5/2 e5/1 a5/3 g#5/2 e5/1 d5/1 c5/1 b4/1 a4/6",violin,.10,.25,at=48,**BW)
    s.sing("e4+c4+a3/6 b3+g#3+e3/6 d4+b3+g#3/6 c4+a3+e3/6 e4+c4+a3/6 f4+d4+a3/6 e4+b3+g#3/6 c4+a3+e3/6",ooh,.105,0,at=96,**GV);s.pl("a5/1 e5/1 c5/1 a5/3 g#5/1 e5/1 d5/1 b4/3 r/12 e6/1 c6/1 a5/1 e6/3 f6/1 d6/1 a5/1 f6/3 r/12",box,.16,.4,at=96)
    s.sing("f5+d5/3 a5+f5/3 e5+c5/3 c5+a4/3 d5+b4/2 b4+g#4/1 e5+b4/3 a5+c5/3 e5+c5/3 f5+d5/2 a5+f5/1 d5+a4/3 e5+c5/2 c5+a4/1 a4+e4/3 b4+g#4/1 d5+b4/1 g#5+e5/1 e5+b4/3 a5+e5/3 r/3",trumpet,.12,0,at=144,**tw)
    hits(s,[i*3 for i in range(64)],kick,.18);hits(s,[i*3+q for i in range(64) for q in(1,2)],tap,.07,.3);hits(s,[0,96],bell,.07,.2,1);return s
def woods(): # a lonely fiddle, an owl, something humming between the trees
    s=Song(72,96,wet=.42,size=3.2)
    s.sing("e2+b2/16 "*6,cello,.045,-.1,voices=2,det=4,glide=.05,vib=(3,.002,.5),att=1.2,rel=1,n=12,noise=.02)
    s.pl("e3/.75 b3/.25 e4/.5 g4/.5 b3/.75 g3/.25 f#4/1 | e3/.75 b3/.25 e4/.5 a4/.5 c#4/.75 a3/.25 e4/1 | c3/.75 g3/.25 e4/.5 g4/.5 c4/.75 g3/.25 e4/1 | b2/.75 f#3/.25 d#4/.5 f#4/.5 b3/.75 a3/.25 f#4/1 "*6,pizz,.36,-.3)
    A="r/1 b4/1 e5/1.5 f#5/.5 | g5/1 f#5/.5 e5/.5 c#5/2 | r/1 e5/.5 g5/.5 b5/1.5 a5/.5 | f#5/3 r/1 | r/1 e5/.5 f#5/.5 g5/1 e5/1 | a5/1.5 g5/.5 e5/1 c#5/1 | c5/1 e5/1 g5/.5 f#5/.5 e5/1 | d#5/1 b4/3 "
    s.sing(A,violin,.105,.15,at=16,**BW);s.sing("e5/.5 g5/.5 b5/2 a5/.5 g5/.5 | a5/1 e5/3 | g5/.5 e5/.5 c5/2 e5/.5 g5/.5 | f#5/1.5 d#5/.5 b4/2 | b5/1 g5/.5 e5/.5 b4/2 | c#5/.5 e5/.5 a5/2 g5/.5 f#5/.5 | e5/1 c5/1 g4/1 c5/1 | b4/1 d#5/1 e5/2 ",violin,.115,.15,at=64,**BW)
    s.sing("r/2 b3+g3+e3/6 r/2 e4+c4+g3/6 | r/2 b3+g3+e3/6 r/2 a3+f#3+d#3/6",ooh,.085,0,at=48,**GV)
    hits(s,[3,3.7,35,35.7,36.3,61,61.7,91,91.7],owl,.055,.5,1.4);hits(s,[1,6,11,14,21,28,37,44,50,58,67,73,81,88],cricket,.012,-.6);s.mix(wind(30,500),2,.03,-.3);s.mix(wind(34,420),s.t(50),.03,.4);return s
def pool(): # lounge music for sea monsters
    s=Song(104,128,wet=.32,size=2.4);Bq=dict(f="f2/1.5 c3/.5 f2/1 c3/1",db="db3/1.5 ab2/.5 db3/1 ab2/1",g="g2/1.5 db3/.5 g2/1 db3/1",c="c3/1.5 g2/.5 c3/1 e3/1",bb="bb2/1.5 f3/.5 bb2/1 f3/1",eb="eb3/1.5 bb2/.5 eb3/1 bb2/1",ab="ab2/1.5 eb3/.5 ab2/1 eb3/1")
    F="f f db db g c f c".split();E="bb bb eb eb ab ab g c".split();form=F+F+E+F;Cq=dict(f="ab3+c4+eb4+g4",db="ab3+c4+eb4+f4",g="g3+bb3+db4+f4",c="g3+bb3+db4+e4",bb="ab3+c4+db4+f4",eb="g3+bb3+db4+f4",ab="g3+c4+eb4+g4")
    s.pl(' '.join(Bq[k] for k in form),bass,.36,0,wet=.3);s.pl(' '.join(f"{Cq[k]}/1 r/.5 {Cq[k]}?/.5 r/1 {Cq[k]}?/.5 r/.5" for k in form),gtr,.30,-.35,strum=.006)
    A="c5/1.5 ab4/.5 g4/1 f4/1 | r/1 g4/.5 ab4/.5 c5/1 eb5/1 | f5/1.5 eb5/.5 c5/1 ab4/1 | r/4 | db5/1.5 bb4/.5 g4/1 db5/1 | c5/1 bb4/.5 g4/.5 e4/2 | f4/1 g4/.5 ab4/.5 c5/2 | r/4 "
    s.pl(A+A,vibes,.15,.2);s.sing("r/2 f5/2 eb5/3 c5/1 db5/4 c5/2 ab4/2 bb4/3 db5/1 g4/4 ab4/4 g4/4 ",saw_,.075,-.1,at=32,glide=.14,vib=(5.6,.012,.1),att=.12,rel=.2,n=4)
    s.sing("db5/2 f5/2 | ab5/3 f5/1 | g5/2 bb4/2 | db5/4 | c5/2 eb5/2 | g5/3 eb5/1 | f5/1 db5/1 bb4/1 g4/1 | e5/2 g5/2 ",saw_,.09,0,at=64,glide=.14,vib=(5.6,.012,.1),att=.12,rel=.2,n=4)
    s.pl(A,vibes,.13,.2,at=96);s.sing("c5+ab4+eb4/8 db5+ab4+f4/8 db5+bb4+g4/4 c5+bb4+e4/4 c5+ab4+g4/8",ooh,.06,0,at=96,**GV)
    for i in range(128):
        s.mix(hat(),s.t(i),.05,.3);s.mix(hat(),s.t(i+.5),.035,.3)
        if i%4 in(0,2):s.mix(kick(),s.t(i),.16)
    hits(s,[i*8+q for i in range(16) for q in(0,1.5,3,5,6.5)],lambda:block(1700),.05,-.3);hits(s,[2.5,7.2,7.6,15,21.3,30.5,31,31.4,39,46.6,55,62.4,63,71,79.5,86,94.2,95,95.4,103,111,118.7,126,126.5],drop,.075,.5,1.5);return s
def museum(): # a detective on tiptoe
    s=Song(98,128,.65,wet=.24);r_="c2/1 r/.5 c3/.5 bb2/.5 g2/.5 r/1 | c2/1 r/.5 eb3/.5 d3/.5 b2/.5 r/1 | ";q=r_+r_+"f2/1 r/.5 f3/.5 eb3/.5 c3/.5 r/1 | f2/1 r/.5 ab2/.5 b2/.5 d3/.5 r/1 | "+r_
    B_="ab2/1 c3/1 eb3/1 c3/1 | g2/1 b2/1 d3/1 b2/1 | "*2+"f2/1 ab2/1 c3/1 ab2/1 | d3/1 ab2/1 f2/1 ab2/1 | g2/1 d3/1 f3/1 d3/1 | g2/1 f2/1 eb2/1 d2/1 | "
    s.pl(q+q+B_+q,bass,.36,0,wet=.3)
    A="r/1 g3/.5 c4/.5 r/.5 eb4/.5 r/1 | r/1 d4/.5 c4/.5 b3/.5 c4/.5 r/1 | r/1 g3/.5 c4/.5 r/.5 f#4/.5 g4/1 | r/4 | r/1 ab3/.5 c4/.5 r/.5 f4/.5 r/1 | r/1 eb4/.5 d4/.5 c4/.5 b3/.5 r/1 | c4/.5 r/.5 g3/.5 r/.5 c4/1 r/1 | r/4 "
    s.sing(A,bassoon,.17,-.25,glide=.02,vib=(5,.004,.5),att=.025,rel=.05,legato=.75,n=16);s.sing(A,bassoon,.15,-.25,at=96,glide=.02,vib=(5,.004,.5),att=.025,rel=.05,legato=.75,n=16)
    s.sing("r/2.5 eb5!/.5 r/1 | r/4 | r/2 g4/.5 bb4/.5 c5/1 | b4/.5 c5/.5 g4/2 r/1 | r/2.5 f5!/.5 r/1 | r/1 d5/.5 c5/.5 ab4/1 r/1 | eb5/1.5 d5/.5 c5/.5 g4/.5 r/1 | r/3.5 f#5!/.5 ",mute_tpt,.30,.25,at=32,**BR)
    s.sing("eb5/2 c5/1 ab4/1 | d5/2 b4/2 | eb5/1 f5/1 g5/1 eb5/1 | f5/2 d5/2 | ab4/1 c5/1 f5/2 | ab5/1.5 f5/.5 d5/2 | g5/3 f5/.5 d5/.5 | b4/1 r/3 ",violin,.10,.1,at=64,**BW)
    s.pl("r/3 c6/.25 b5/.25 c6/.5 | r/4 | r/3 g5/.25 f#5/.25 g5/.5 | r/4 "*2,marimba,.2,.4,at=0);s.pl("r/3 c6/.25 b5/.25 c6/.5 | r/4 | r/3 g5/.25 f#5/.25 g5/.5 | r/4 "*2,marimba,.2,.4,at=96)
    swingkit(s,0,128,.7,0);hits(s,[i*4+1 for i in range(32)]+[i*4+3 for i in range(32)],snap,.11,.2);hits(s,[i*.5 for i in range(256) if i%8 in(2,3)],lambda:block(2100),.02,-.5);hits(s,[31,63,127],clink,.03,.5,1);return s
def kitchen(): # hot fiddle, cold soup
    s=Song(172,192,.58,wet=.16,size=1.6);F="d d d d g g d d e a d d e a d a".split();B_="g g d d g g d d bb bb d d e e a a".split();form=F+B_+F
    Cq=dict(d="f3+a3+b3+d4",g="g3+bb3+d4+e4",e="g#3+b3+d4+e4",a="g3+a3+c#4+e4",bb="f3+ab3+bb3+d4");Bq=dict(d="d3/2 a2/2",g="g2/2 d3/2",e="e2/2 b2/2",a="a2/2 e3/2",bb="bb2/2 f3/2")
    s.pl(' '.join(Bq[k] for k in form),bass,.36,0,wet=.2);s.pl(' '.join(f"{Cq[k]}?/1 {Cq[k]}!/1 {Cq[k]}?/1 {Cq[k]}!/1" for k in form),gtr,.32,-.35,mute=1,strum=.004)
    A="a4/.5 d5/.5 f5/.5 a5/.5 g#5/.5 a5/.5 f5/1 | e5/.5 f5/.5 e5/.5 d5/.5 c#5/.5 d5/.5 a4/1 | a4/.5 d5/.5 f5/.5 a5/.5 bb5/.5 a5/.5 g5/.5 f5/.5 | e5/1 d5/1 r/2 | bb5/.5 a5/.5 g5/.5 d5/.5 e5/.5 g5/.5 bb5/1 | a5/.5 g5/.5 f5/.5 e5/.5 d5/1 a4/1 | g#4/.5 b4/.5 d5/.5 e5/.5 g5/.5 e5/.5 c#5/.5 a4/.5 | d5/1 r/.5 a4/.5 d5/1 r/1 "
    A2="g#5/.5 e5/.5 d5/.5 b4/.5 c#5/.5 e5/.5 g5/.5 a5/.5 | f5/.5 e5/.5 f5/.5 d5/.5 a4/2 | g#4/.5 b4/.5 d5/.5 e5/.5 g5/.5 f5/.5 e5/.5 c#5/.5 | d5/1 a5/1 d6!/1 r/1 | r/4 | d5/1 a5/1 d6!/1 r/1 | g5/.5 f5/.5 e5/.5 d5/.5 c#5/.5 bb4/.5 a4/1 | d5/1 r/3 "
    vq=dict(glide=.018,vib=(6,.006,.16),att=.025,rel=.05,legato=.9,noise=.02,n=20);s.sing(A+A2,violin,.125,.15,**vq)
    s.sing("d5/1.5 bb4/.5 g4/2 | g4/.5 a4/.5 bb4/.5 c#5/.5 d5/2 | f5/1.5 d5/.5 a4/2 | r/4 | d5/1.5 bb4/.5 g4/1 e5/1 | d5/.5 c#5/.5 bb4/.5 g4/.5 bb4/2 | a4/.5 d5/.5 f5/.5 e5/.5 d5/2 | r/4 | f5/1.5 d5/.5 bb4/2 | ab4/.5 bb4/.5 d5/.5 f5/.5 ab5/2 | a5/1 f5/.5 d5/.5 a4/2 | f5/.5 e5/.5 d5/1 r/2 | e5/1 g#4/.5 b4/.5 d5/2 | g#5/.5 f5/.5 e5/.5 d5/.5 b4/2 | a4/.5 c#5/.5 e5/.5 g5/.5 bb5/1 a5/1 | c#5/2 r/2 ",clar,.13,-.1,at=64,glide=.05,vib=(5.6,.008,.2),att=.03,rel=.05,n=15)
    s.sing(A+A2,violin,.125,.15,at=128,**vq)
    for i in range(192):s.mix(brush(),s.t(i),.09,.2,.5);i%2 and s.mix(tap(),s.t(i),.12,.2,.5)
    hits(s,[15,15.5,31,47,62,62.5,63,79,95,111,127,143,143.5,159,175,190,190.5,191],clink,.05,.45,.8);hits(s,[30,62,126,190],lambda:clink(980),.07,-.45,.8);return s
def fair(): # a carousel that never stops
    s=Song(156,192,wet=.24,size=2);F="c c g g g g c c c c f f c g c c".split();B_="f f c c g g c c f f c c d d g g".split();form=F+B_+F+B_[:8]+F[8:]
    Rq=dict(c=('c2','g2',"eb4+g4+c5"),g=('g2','d2',"f4+g4+b4"),f=('f2','c3',"f4+ab4+c5"),d=('d3','a2',"f#4+a4+c5"))
    s.sing(' '.join(f"{Rq[k][i%2]}/1 r/2" for i,k in enumerate(form)),tuba,.15,-.1,glide=.01,vib=(5,.001,1),att=.02,rel=.08,noise=.01,n=12);s.pl(' '.join(f"r/1 {Rq[k][2]}?/.7 r/.3 {Rq[k][2]}?/.7 r/.3" for k in form),pipe,.085,-.3)
    A="g5/1 f#5/.5 g5/.5 eb5/1 | c5/2 g4/1 | ab5/1 g5/.5 ab5/.5 f5/1 | d5/2 r/1 | b4/1 d5/1 f5/1 | ab5/1 g5/1 f5/1 | eb5/1 d5/.5 eb5/.5 g5/1 | c5/2 r/1 | g5/1 f#5/.5 g5/.5 c6/1 | bb5/1 g5/1 eb5/1 | f5/1 ab5/1 c6/1 | ab5/2 f5/1 | g5/1 eb5/1 c5/1 | d5/1 b4/1 g4/1 | c5/1 eb5/.5 d5/.5 c5/1 | c5/1 r/2 "
    s.pl(A,pipe,.085,.15);s.pl(A,pipe,.075,.15,at=96);s.pl(A,celesta,.09,.4,at=96)
    s.sing("c6+ab5/2 ab5+f5/1 | f5+c5/3 | g5+eb5/2 eb5+c5/1 | c5+g4/3 | b4+g4/1 d5+b4/1 f5+d5/1 | g5+f5/2 f5+d5/1 | eb5+c5/1 g5+eb5/1 eb5+c5/1 | c5+g4/3 | ab5+f5/1 g5+eb5/1 f5+c5/1 | c6+ab5/3 | g5+eb5/1 f5+d5/1 eb5+c5/1 | g5+eb5/3 | a4+f#4/1 c5+a4/1 d5+c5/1 | f#5+d5/3 | g5+d5/1 f5+b4/1 d5+g4/1 | b4+g4/2 r/1 ",trumpet,.10,.1,at=48,glide=.015,vib=(5.8,.007,.25),att=.025,rel=.05,legato=.88,noise=.008,voices=2,det=6,n=14)
    s.sing("c5+ab4+f4/6 c5+g4+eb4/6 d5+b4+g4/6 c5+g4+eb4/6",aah,.12,0,at=144,**GV);s.pl(A.split('| ')[8]+' '+' '.join(A.split('| ')[9:]),pipe,.085,.15,at=168)
    hits(s,[i*3 for i in range(64)],kick,.2);hits(s,[i*3+q for i in range(64) for q in(1,2)],tap,.08,.3);hits(s,[i*12+9 for i in range(16)],clink,.035,.5,1);return s
def frozen(): # winter: celesta, a violin and ghosts under the ice
    s=Song(74,96,wet=.55,size=4,tail=4.5);A="f#5/.5 b5/.5 d6/1 c#6/1 | b5/2 f#5/1 | g5/.5 b5/.5 e6/1 d6/1 | c#6/3 | d6/.5 c#6/.5 b5/1 g5/1 | f#5/2 d5/1 | e5/.5 g5/.5 b5/1 a#5/1 | b5/3 "
    s.pl(A+A,celesta,.12,.2);s.pl(A,celesta,.10,.2,at=72);H="b2 b2 g2 f#2 g2 b2 e3 f#2".split();U=dict(b2="d4+f#4",g2="d4+g4",e3="b3+g4",**{'f#2':"c#4+a#3"})
    s.pl(' '.join(f"{k}/1 {U[k]}?/1 {U[k]}?/1" for k in H*4),pizz,.4,-.3)
    s.sing("r/24 f#4+d4+b3/6 e4+b3+g3/3 c#4+a#3+f#3/3 d4+b3+g3/3 d4+b3+f#3/3 e4+b3+g3/3 d4+b3+f#3/3",ooh,.075,0,**GV)
    s.sing("d5/2 f#5/1 | b5/2 a5/1 | g5/1 f#5/1 e5/1 | c#5/3 | b4/1 d5/1 g5/1 | f#5/2 b4/1 | e5/1 g5/1 f#5/.5 e5/.5 | c#5/1 a#4/2 ",violin,.105,.1,at=48,**BW);s.sing("d5+b4+f#4/6 e5+b4+g4/3 c#5+a#4+f#4/3 d5+b4+g4/3 d5+b4+f#4/3 e5+c#5+a#4/3 f#5+d5+b4/3",aah,.085,0,at=72,**GV)
    s.sing("b2/6 g2/3 f#2/3 g2/3 b2/3 e2/3 f#2/3 "*4,cello,.06,-.15,glide=.05,vib=(4,.004,.5),att=.4,rel=.4,n=14,noise=.01)
    s.mix(wind(36,900),0,.035,-.4);s.mix(wind(38,700),36,.035,.4);hits(s,[8,20,33,47,58,71,85],lambda:clink(3300),.022,.6,1.6);return s
def ship(): # shanty for a crew that sank long ago
    s=Song(186,192,wet=.28,size=2.6);F="g g d g g c g d g g d g c g d g".split();B_="bb f g d bb f d d eb bb c g c g d g".split();form=F+F+B_+F   # one letter = one 6/8 half-bar of 3
    Cq=dict(g="g3+bb3+d4",d="f#3+a3+d4",c="g3+c4+eb4",bb="f3+bb3+d4",f="f3+a3+c4",eb="g3+bb3+eb4");Bq=dict(g='g2',d='d2',c='c3',bb='bb2',f='f2',eb='eb2')
    s.pl(' '.join(f"{Cq[k]}/1.6 r/.4 {Cq[k]}?/.8 r/.2" for k in form),pad,.07,-.3);s.pl(' '.join(f"{Bq[k]}/2 {Bq[k]}?/1" for k in form),bass,.36,0,wet=.3)
    A="d5/2 d5/1 | bb4/1 a4/1 g4/1 | a4/2 f#4/1 | g4/3 | bb4/2 d5/1 | g5/1 f5/1 eb5/1 | d5/2 bb4/1 | a4/3 | d5/2 d5/1 | bb4/1 a4/1 g4/1 | a4/1 f#4/1 d4/1 | g4/3 | eb5/2 c5/1 | d5/1 bb4/1 g4/1 | a4/2 f#4/1 | g4/3 "
    s.pl(A,pad,.13,.2);s.sing(A,violin,.09,.3,at=48,**BW);s.pl(A,pad,.07,.2,at=48)
    lo=dict(GV,att=.09,rel=.14,glide=.07,vib=(5,.007,.3),det=9);s.sing("d4+bb3+f3/3 c4+a3+f3/3 bb3+g3+d3/3 a3+f#3+d3/3 d4+bb3+f3/3 f4+c4+a3/3 d4+a3+f#3/6 eb4+bb3+g3/3 d4+bb3+f3/3 c4+g3+eb3/3 bb3+g3+d3/3 eb4+c4+g3/3 d4+bb3+g3/3 c4+a3+f#3/3 bb3+g3+d3/3",ooh,.095,0,at=96,**lo)
    s.sing("r/3 r/3 r/3 d5/1 e5/1 f#5/1 r/9 f5/1 e5/1 d5/1 r/24",mute_tpt,.28,.3,at=96,**BR);s.pl(A,pad,.12,.2,at=144);s.sing(A,ooh,.085,0,at=144,octave=.5,**lo)
    hits(s,[i*6 for i in range(32)],kick,.3);hits(s,[i*6+3 for i in range(32)],lambda:noiseb(.12,300,2400,35),.17);hits(s,[i*3+2 for i in range(64)],tap,.05,.3);hits(s,[10,43,70,100,131,160,185],creak,.05,-.5,1);hits(s,[0,96],lambda:bell(620),.05,.4,1);s.mix(wind(30,450),0,.03,-.5);s.mix(wind(30,400),31,.03,.5);return s
def maze(): # two voices that keep running after each other and never meet
    s=Song(104,72,wet=.4);A="e5/.5 b4/.5 c5/.5 a4/.5 | b4/.5 g4/.5 a4/.5 f#4/.5 | g4/.5 e4/.5 f#4/.5 d#4/.5 | e4/1 r/1 | b4/.5 d5/.5 c#5/.5 e5/.5 | d5/.5 b4/.5 c5/.5 a4/.5 | b4/.5 g4/.5 f#4/.5 d#4/.5 | e4/1 b3/1 "
    s.pl(A*4,marimba,.3,-.3);s.pl(A*3,pizz,.3,.35,at=20)
    s.pl("e2/2 b2/2 g2/2 b2/2 g2/2 d2/2 b1/2 e2/2 "*4,bass,.5);s.pl("r/32 "+"g5+b5/2 r/2 f#5+a5/2 r/2 g5+b5/2 r/2 d#5+f#5/2 r/2 "*2,celesta,.08,.2)
    s.sing("e4/4 d4/2 b3/2 | c4/4 b3/4 | g4/4 f#4/2 e4/2 | d#4/4 e4/4",bassoon,.1,.1,at=32,**BW)
    hits(s,[i*2+1 for i in range(8,36)],lambda:block(),.05,-.2);s.mix(wind(24,700),0,.02,.3);hits(s,[14,46],owl,.05,.6,1.5);return s
def halloween(): # a theremin that takes itself very seriously
    s=Song(112,96,.1,wet=.45);U=["d4+f4+a4","d4+f4+a4","d4+g4+a#4","d4+f4+a4","c#4+e4+a4","d4+f4+a4","d4+g4+a#4","c#4+e4+a4"];Bs=["d2 a2","d2 a2","g2 d2","d2 a2","a1 e2","d2 a2","g2 d2","a1 a2"]
    s.pl(' '.join(f"{a.split()[0]}/1 {u}?/1 {a.split()[1]}/1 {u}?/1" for a,u in zip(Bs*3,U*3)),pizz,.42,-.25)
    M="a4/2 d5/1 e5/1 | f5/3 e5/1 | d5/1 a#4/1 g4/1 a#4/1 | a4/4 | c#5/2 e5/1 g5/1 | f5/2 d5/2 | a#4/1 d5/1 c#5/1 d5/1 | c#5/3 r/1 "
    s.sing(M,saw_,.06,.15,at=16,glide=.12,vib=(6,.012,.1),att=.08,rel=.2);s.sing(M,saw_,.06,-.1,at=64,glide=.12,vib=(6,.012,.1),att=.08,rel=.2)
    s.sing("d4+a3+f3/8 g3+a#3+d4/4 a3+d4+f4/4 a3+c#4+e4/4 a3+d4+f4/4 g3+a#3+d4/4 a3+c#4+e4/4",ooh,.07,0,at=48,**GV)
    s.pl("r/48 d6/.5 a5/.5 f5/.5 a5/.5 r/2 | r/4 | a#5/.5 g5/.5 d5/.5 g5/.5 r/2 | r/4 | e6/.5 c#6/.5 a5/.5 c#6/.5 r/2",celesta,.09,.3)
    hits(s,[i*4+q for i in range(4,24) for q in(1,3)],lambda:brush(),.05,.2);hits(s,[15,47,79],creak,.06,-.5,1.2);hits(s,[31,95-4],owl,.06,.6,1.5);s.mix(wind(26,600),0,.03,-.3);return s
def beach(): # summer holidays, at midnight
    s=Song(96,64,.12,wet=.4);U=[("c3","e4+g4+b4"),("a2","e4+g4+c5"),("d3","f4+a4+c5"),("g2","f4+a4+b4")]
    s.pl(' '.join(f"{b_}/1.5 {b_}/.5 {b_}/2" for b_,u in U*4),bass,.5);s.pl(' '.join(f"r/.5 {u}?/.5 r/.5 {u}?/.5 r/.5 {u}?/.5 {u}?/1" for b_,u in U*4),gtr,.16,-.35)
    M="e5/1 g5/.5 e5/.5 d5/1 b4/1 | c5/2 a4/1 g4/1 | a4/.5 c5/.5 d5/1 f5/1 e5/.5 d5/.5 | b4/3 r/1 | e5/1 g5/.5 a5/.5 g5/1 e5/1 | c5/1 e5/1 g5/2 | f5/.5 e5/.5 d5/1 a4/1 c5/1 | b4/1 d5/1 g4/2 "
    s.pl(M,marimba,.34,.2);s.sing(M,clar,.09,.1,at=32,**BW);s.pl("r/32 "+"g5+b5/4 e5+g5/4 a5+c6/4 f5+b5/4 "*2,vibes,.09,.3)
    n=len(range(0,40,8))
    for i in range(0,64,16):s.mix(wind(9,900),i,.06,-.5 if i%32 else .5)
    hits(s,[i+.5 for i in range(16,64)],lambda:hat(),.02,.3);hits(s,[i*4+2 for i in range(4,16)],lambda:brush(),.05);return s
def camp(): # one guitar, one fire, far too many mountains
    s=Song(84,72,wet=.5,size=2);C_=[("d2","a2","d4","f#4","a3"),("b1","b2","d4","f#4","b3"),("g2","b2","d4","g4","b3"),("a2","e3","c#4","e4","a3"),("f#2","a2","d4","f#4","a3"),("g2","b2","d4","g4","b3")]
    s.pl(' '.join(f"{a}/.5 {e}/.5 {c}/.5 {d_}/.5 {b_}/.5 {c}/.5" for a,b_,c,d_,e in C_*4),gtr,.24,-.2)
    M="a4/1 d5/1 e5/1 | f#5/2 e5/1 | d5/1 b4/1 g4/1 | a4/3 | f#5/1 a5/1 f#5/1 | g5/1 d5/1 b4/1 "
    s.sing(M,clar,.1,.2,at=18,**BW);s.sing(M,violin,.09,.2,at=54,**BW);s.sing("d4+a3+f#3/3 d4+b3+f#3/3 d4+b3+g3/3 c#4+a3+e3/3 d4+a3+f#3/3 d4+b3+g3/3",ooh,.08,0,at=36,**GV);s.sing("d4+a3+f#3/3 d4+b3+f#3/3 d4+b3+g3/3 c#4+a3+e3/3 d4+a3+f#3/3 d4+b3+g3/3",aah,.07,0,at=54,**GV)
    s.pl("a4/1 d5/1 e5/1 | f#5/2 e5/1 | d5/1 b4/1 g4/1 | a4/3 | f#5/1 a5/1 f#5/1 | g5/1 d5/1 b4/1",box,.09,.35,at=36)
    hits(s,[5,17,29,41,53,65],cricket,.03,.6,.8);hits(s,[23,60],owl,.06,-.6,1.5);s.mix(wind(30,800),0,.03,.3);return s
def exam(): # shhh. Only the clock is allowed to talk
    s=Song(100,80,wet=.35);hits(s,list(range(80)),lambda:block(),.035,.3)
    s.pl("c3/1 r/1 g2/1 r/1 | a#2/1 r/1 f2/1 r/1 | g#2/1 r/1 d#3/1 r/1 | g2/1 r/1 b2/1 d3/1 "*5,bass,.45);s.pl("r/16 "+"r/1 d#4+g4?/1 r/1 d#4+g4?/1 | r/1 d4+f4?/1 r/1 d4+f4?/1 | r/1 c4+d#4?/1 r/1 c4+d#4?/1 | r/1 b3+f4?/1 r/1 b3+f4?/1 "*4,pizz,.3,-.3)
    M="g3/.5 g#3/.5 g3/.5 d#3/.5 c4/1 r/1 | d4/.5 d#4/.5 d4/.5 a#3/.5 f3/1 r/1 | g#3/.5 c4/.5 d#4/1 d4/.5 c4/.5 r/1 | b3/1 d4/.5 b3/.5 g3/2 "
    s.sing(M,bassoon,.15,-.1,at=16,**BW);s.sing(M,clar,.08,.25,at=48,**BW);s.sing(M,bassoon,.12,-.1,at=64,**BW)
    s.pl("g5/.5 r/.5 d#5/.5 r/.5 c5/.5 r/1.5 | f5/.5 r/.5 d5/.5 r/.5 a#4/.5 r/1.5 | d#5/.5 r/.5 c5/.5 r/.5 g#4/.5 r/1.5 | d5/.5 b4/.5 g4/.5 f4/.5 r/2 "*2,celesta,.1,.35,at=32)
    s.sing("d#4+c4+g3/4 d4+a#3+f3/4 d#4+c4+g#3/4 d4+b3+g3/4",aah,.05,0,at=64,**GV);hits(s,[14,46],creak,.05,-.6,1);return s
ALL=dict(story=story,classroom=classroom,library=library,cemetery=cemetery,woods=woods,pool=pool,museum=museum,kitchen=kitchen,fair=fair,frozen=frozen,ship=ship,maze=maze,halloween=halloween,beach=beach,camp=camp,exam=exam)
def make(n):return ALL[n]().save(n)
if __name__=='__main__':
    # a fresh process per tune: the same random numbers, no matter which tunes are made together
    with multiprocessing.get_context('spawn').Pool(min(4,multiprocessing.cpu_count()),maxtasksperchild=1) as p:new=dict(p.map(make,sys.argv[1:] or ALL,1))
    F=os.path.join(WEB,'..','data','loops.json');d=json.load(open(F)) if os.path.exists(F) else {}
    d.update(new);json.dump(d,open(F,'w'),indent=0,sort_keys=True)
