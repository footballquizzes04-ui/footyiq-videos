import numpy as np, soundfile as sf, subprocess, json, random
from scipy.signal import fftconvolve, butter, sosfilt
from functools import lru_cache
import full as V
M,CH,T=V.M,V.CH,V.TT;SR=24000;N=int(T*SR);tt=np.arange(N,dtype='f4')/SR;rng=np.random.default_rng(4)
ss={n:a for (n,_),a in zip(V.L,V.ST_)};m=lambda n,i=0:M[n][i]
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=1,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.5:attack=12:release=180:makeup=3dB','-ar',str(SR),'vv.wav'],check=True)
v,_=sf.read('vv.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v*=.8/np.abs(v).max()
def filt(x,lo=None,hi=None):
    if lo:x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def noise(d,lo,hi):x=filt(rng.standard_normal(int(d*SR)),lo,hi);return x/np.abs(x).max()
Q=lambda d:np.arange(int(d*SR))/SR
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,at,g=1,pan=0):
    i=int(at*SR)
    if i>=N or i<0:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*(1-pan)**.5;b[i:i+len(x),1]+=x*g*(1+pan)**.5
hz=lambda n:440*2**((n-69)/12)
@lru_cache(4000)
def pad(n,d,att,rel):
    f=hz(n);q=Q(d+rel);x=sum(np.sin(2*np.pi*f*c*h*q+h*c*3)/h**1.75 for h in range(1,6) for c in(.997,1,1.0035))/3;return x*np.minimum(1,q/att)*np.clip((d+rel-q)/rel,0,1)
@lru_cache(400)
def piano(n):f=hz(n);q=Q(3.2);return sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*q)*np.exp(-q*(1.1+.7*h))/h**1.25 for h in range(1,8) if f*h<10000)*np.minimum(1,q/.005)
@lru_cache(400)
def pluck(n):f=hz(n);q=Q(.7);return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(7+3*h))/h for h in range(1,6))*np.minimum(1,q/.003)
@lru_cache(400)
def cel(n):f=hz(n);q=Q(2.4);return (np.sin(2*np.pi*f*q)*np.exp(-q*2.2)+.35*np.sin(2*np.pi*f*3.01*q)*np.exp(-q*5))*np.minimum(1,q/.003)
@lru_cache(100)
def puls(n):f=hz(n);q=Q(.3);return np.sin(2*np.pi*f*q+1.5*np.sin(2*np.pi*f*q))*np.exp(-q*14)*np.minimum(1,q/.005)
def drum(g=1):q=Q(.6);return (np.sin(2*np.pi*(52*q+5*(1-np.exp(-q*22))))*np.exp(-q*7)+.15*filt(rng.standard_normal(len(q)),80,900)*np.exp(-q*22))*g
def boom():q=Q(3);return np.sin(2*np.pi*(42*q+9*(1-np.exp(-q*9))))*np.exp(-q*1.7)
def thud():q=Q(.35);return (np.sin(2*np.pi*70*q)+.7*filt(rng.standard_normal(len(q)),200,2500))*np.exp(-q*22)
def whoosh(d=.7):q=Q(d);return noise(d,300,2500)*np.sin(np.pi*q/d)**3
MIN={'Dm':(38,(62,65,69)),'Bb':(34,(62,65,70)),'Gm':(31,(62,67,70)),'A':(33,(61,64,69)),'F':(41,(60,65,69)),'C':(36,(60,64,67)),'G':(31,(62,67,71)),'D':(38,(62,66,69)),'Em':(40,(59,64,67)),'Am':(33,(60,64,69)),'Cm':(36,(60,63,67)),'Ab':(32,(60,63,68)),'Eb':(39,(58,63,67)),'Dd':(38,(62,65,68)),'Bm':(35,(62,66,71))}
def sec(t0,t1,ch,bar,lay,g=1,seed=1,out=.25):
    b=np.zeros((N,2));n=max(1,round((t1-t0)/bar));bar=(t1-t0)/n;r=random.Random(seed);last=None
    for i in range(n):
        u=i/max(1,n-1);t=t0+i*bar;ba,c=MIN[ch[i%len(ch)]];L={k:(v0+(v1-v0)*u) for k,(v0,v1) in lay.items()}
        if L.get('pad',0)>.01:[add(b,pad(q,round(bar,3),min(1,bar*.4),1.3),t,.13*L['pad'],p) for q,p in zip(c,(-.5,.5,0))]
        if L.get('bass',0)>.01:add(b,pad(ba,round(bar,3),.3,.8),t,.42*L['bass'])
        if L.get('high',0)>.01:add(b,pad(c[(i*2)%3]+12,round(bar,3),1,1.3),t,.07*L['high'],.4)
        if L.get('pluck',0)>.01:
            pat=r.choice(((0,1,2,1,0,2,1,2),(0,2,1,2,0,1,2,1),(0,-1,1,2,-1,2,1,-1)))
            for j,k in enumerate(pat):
                if k>=0:add(b,pluck(c[k]-12*(k==0 and j==0)+(12 if j==6 and i%2 else 0)),t+j*bar/8,.26*L['pluck']*(1.2 if j%4==0 else .85),.35*(-1)**j)
        if L.get('cel',0)>.01:
            for j in range(4):
                if r.random()<.75:add(b,cel(c[r.randrange(3)]+12+12*(r.random()<.3)),t+j*bar/4,.12*L['cel'],r.uniform(-.6,.6))
        if L.get('mel',0)>.01:
            for j,d in r.choice((((0,.5),(.5,.5)),((0,.75),(.75,.25)),((0,1),),((.25,.25),(.5,.5)))):
                opts=[q+o for q in c for o in(0,12)];opts=[q for q in opts if last is None or abs(q-last)<=7 and q!=last] or [c[0]+12];last=r.choice(opts);add(b,piano(last),t+j*bar,.22*L['mel'],.15)
        if L.get('pulse',0)>.01:
            k=max(4,int(round(bar/.3)));[add(b,puls(ba+12),t+j*bar/k,.34*L['pulse']*(1.15 if j%4==0 else .9),.25*(-1)**j) for j in range(k)]
        if L.get('drum',0)>.01:
            for j in(0,.375,.5,.75,.875) if i%2 else (0,.5,.75):add(b,drum(),t+j*bar,.5*L['drum']*(1 if j==0 else .65))
    b*=(np.clip((t1-tt)/out,0,1)*np.clip((tt-t0+.02)/.05,0,1))[:,None];mus[:]+=b*g
X=V.newt
stop=X(20.2);wm=m('weatherman')-.02;pr=m('problem');s2=CH['s2']
sec(.2,stop,['Dm','Bb','Gm','A','Bb','A'],stop/6,dict(pad=(.9,1.3),bass=(1,1.1),mel=(.8,.9)),seed=3,out=.04)
sec(wm,pr-.25,['Dm','Bb','F','C'],(pr-.25-wm)/4,dict(pad=(1,1.4),bass=(1,1.1),pulse=(.6,1),mel=(1,1),high=(0,1)),seed=5,out=.05)
h1=m('didnt',1)+.1;sec(pr,h1,['Dd','Dd'],(h1-pr)/2,dict(pad=(.7,.9),bass=(.8,1),cel=(.6,.6)),out=.05)
for n_,g in((26,.5),(38,.3)):add(mus,pad(n_,1.3,.02,1.6),h1,g)
add(mus,piano(50),h1,.4);add(mus,piano(51),h1,.2)
sec(s2-.2,m('miss')-.1,['Dm','Gm','Bb','A'],2.5,dict(pluck=(.9,1.1),bass=(.5,.8),pad=(.3,.6)),seed=11)
sec(m('miss'),m('men')-.1,['Bb','Gm','A'],2.2,dict(pad=(.9,1),cel=(.7,.7),bass=(.6,.7)),seed=2)
sec(m('men'),m('agree',1)+.3,['Dm','F','Gm','A'],2.4,dict(pluck=(.8,1.1),pulse=(.4,.7),bass=(.8,1),pad=(.5,.9),drum=(0,.5)),seed=12,out=.6)
sec(CH['s3']-.2,m('brit')-.1,['Am','F','C','G'],2.3,dict(pluck=(.9,1.2),bass=(.6,.9),pad=(.3,.6),mel=(.5,.6)),seed=21)
sec(m('brit'),m('nosat')-.15,['Dm','Dd','Bb','A'],1.9,dict(pad=(1,1.2),bass=(1,1.1),pulse=(.3,.8)),seed=22)
sec(m('nosat'),m('ire')-.1,['Dm','Bb','F','C'],2.3,dict(pluck=(.7,1),pad=(.6,.9),bass=(.6,.9),pulse=(0,.7),mel=(.6,.4)),seed=23)
sec(m('ire'),m('ire',1)+.6,['Gm','A'],2.9,dict(pad=(.9,.9),cel=(.8,.9),bass=(.7,.8)),seed=24,out=.8)
sec(CH['s4']-.2,m('baro')-.1,['G','Em','C','D'],2.9,dict(pad=(.7,.8),mel=(1,1),bass=(.5,.6)),seed=31)
sec(m('baro'),m('ring')-.1,['Em','C','Am','Bm'],2.5,dict(pad=(.8,.9),bass=(.8,.9),pulse=(.3,.5),cel=(.5,.6)),seed=32,out=.05)
sec(m('eng'),m('hasnt')-.15,['Em','Am','C','Bm'],2.5,dict(pad=(.6,.9),bass=(.6,.9),pluck=(.5,.7),pulse=(0,.5)),seed=33,out=.1)
sec(m('hasnt'),m('nobody')-.1,['Em','C'],2.4,dict(pad=(1.2,1.3),bass=(1.1,1.2),drum=(.5,.7),high=(.8,1)),seed=34)
sec(m('nobody'),m('years',1)+.9,['G','Em','C','G'],1.7,dict(pad=(.7,.7),mel=(1,1),bass=(.4,.4)),seed=35,out=.9)
sec(CH['s5']-.2,m('chair')-.1,['Dm','Bb','Gm','A'],2.9,dict(pad=(.8,1),bass=(.9,1),cel=(.3,.4)),seed=41)
sec(m('chair'),m('stops')-.35,['Dm','Dd','Bb','A'],1.95,dict(pad=(.8,1.3),bass=(.9,1.2),pulse=(.4,1),high=(0,1)),seed=42,out=.04)
sec(m('pause'),m('night')-.15,['Dm','Gm','Bb','A'],2.2,dict(pluck=(.6,1),pulse=(.5,1),bass=(.8,1.1),drum=(.3,1.1),pad=(.6,1)),seed=43)
sec(m('night'),m('after',1)+.8,['Gm','Dm','Bb','A'],3,dict(pad=(1,1.2),bass=(1,1.1),mel=(.6,.6)),seed=44,out=.8)
sec(CH['s6']-.2,m('gap')-.1,['Gm','Dm','Bb'],2.9,dict(pad=(.6,.9),cel=(.6,.9),bass=(.6,.7)),seed=51)
sec(m('gap'),m('goback')-.1,['Bb','F','C','Dm'],2.4,dict(pad=(.8,1.2),pluck=(.4,.9),bass=(.7,1),high=(.3,1),mel=(.5,.8)),seed=52)
sec(m('goback'),m('goes')-.1,['Dm','Bb'],2.4,dict(pad=(.8,1),bass=(.8,.9),pulse=(.4,.6)),seed=53)
sec(m('goes'),m('dawn')-.2,['Gm','Dd','Bb','A'],2.4,dict(pad=(1,1.3),bass=(1,1.2),pulse=(.6,1.1),high=(.2,1.1),drum=(.2,.8)),seed=54,out=.3)
sec(m('dawn'),m('ok')-.15,['Dm','A'],2.7,dict(bass=(.7,.8),pad=(.4,.6)),seed=55,out=.5)
g0=m('ok')+.55;sec(g0,m('note')-.15,['Bb','C'],1.3,dict(pad=(1.3,1.5),bass=(1.2,1.3),drum=(1,1.1),high=(1,1)),seed=56,out=.5)
sec(m('note'),m('july',1)+.9,['F','Dm','Bb','C'],2.9,dict(mel=(.9,.9),pad=(.35,.5),bass=(.2,.3)),seed=57,out=.8)
sec(CH['s7']-.2,m('war')-.1,['Cm','Ab','Cm','G'],2.2,dict(pluck=(.9,1),bass=(.9,1),pad=(.6,.8)),seed=61)
sec(m('war'),m('bday')-.15,['Cm','G','Ab','Eb','Cm','G'],2.1,dict(pluck=(1.1,1.2),bass=(.8,.8),cel=(.3,.6)),seed=62,out=.05)
sec(CH['s8']-.2,m('cloud')-.1,['Dm','Bb','Gm','A'],2.2,dict(pad=(1,1.3),bass=(1.1,1.2),drum=(1.1,1.3),pulse=(1,1.1)),seed=71)
sec(m('cloud'),m('didhe')-.1,['Bb','C','F','D'],2,dict(pad=(1.1,1.4),bass=(1,1.2),high=(.8,1.2),drum=(.6,.9),mel=(.7,1)),seed=72,out=.05)
sec(CH['s9']-.2,m('nothap')-.2,['Dm','Dd','Gm','A'],2.8,dict(cel=(.8,1),bass=(.5,.8),pad=(.5,.8),pluck=(.2,.6)),seed=81,out=.05)
sec(m('turn'),m('lift')-.15,['Dm','Dd','Bb','A'],2.6,dict(pad=(1,1.2),bass=(1.1,1.2),pulse=(.7,1),drum=(.4,.8)),seed=82)
sec(m('lift'),m('answer',1)+.5,['Bb','F','Gm','A'],2.4,dict(pad=(.7,.8),mel=(.7,.7),bass=(.6,.6)),seed=83,out=.5)
sec(m('germ2'),m('diff')-.15,['Cm','Ab','Eb','G'],2.5,dict(pluck=(.8,1),bass=(.8,1),pad=(.5,.8),pulse=(.1,.5)),seed=84)
sec(m('diff'),m('risk',1)+1,['Bb','C','Dm'],2.3,dict(pad=(1,1.4),bass=(1,1.2),mel=(.8,1),high=(.5,1.2)),seed=85,out=.9)
sec(CH['s10']-.2,m('june19')-.2,['Dm','Bb','Gm'],2.5,dict(cel=(.6,.8),pad=(.6,.8),bass=(.4,.7)),seed=91,out=.3)
sec(m('june19'),m('memo')-.5,['Dm','Dd','Gm','A'],2.4,dict(pad=(1.2,1.4),bass=(1.2,1.3),drum=(.9,1.3),pulse=(.7,1.1),high=(.5,1)),seed=92,out=.6)
sec(m('memo'),m('gods')-.2,['Gm','A'],2.9,dict(mel=(.8,.7),pad=(.4,.5)),seed=93,out=.5)
sec(m('gods'),T-.3,['D','G','D','A','D'],(T-.3-m('gods'))/5,dict(pad=(.7,1.2),mel=(1,1),bass=(.6,.9),high=(0,.8)),seed=94,out=2.5)
# ---- ambience
def bed(x,pts,g=1):
    e=np.interp(tt,[p[0] for p in pts],[p[1] for p in pts],left=0,right=0);fx[:]+=(x[:N]*e*g)[:,None]
def span(names,g,f=.4):
    P=[]
    for n in names:
        i=[q[0] for q in V.L].index(n);a=V.ST_[i];b=V.ST_[i+1] if i+1<len(V.ST_) else T
        P+=[(a,0),(a+f,g),(max(a+f,b-f*.5),g),(b+.15,0)]
    P=sorted(P);return [(x+i*1e-4,y) for i,(x,y) in enumerate(P)]
w=lambda p:(.6+.4*np.sin(2*np.pi*tt/p));S_=noise(T+.1,80,900)[:N];W_=noise(T+.1,250,1100)[:N];R_=noise(T+.1,2500,9000)[:N]
bed(S_*w(5.2),[(X(7.4),0),(X(9),.1),(X(13),.2),(X(15.3),0),(X(25.9),0),(X(26.4),.26),(X(30),.2),(X(30.3),0)])
bed(S_*w(6),span(['land','tide','high','decent','blacksod','pause','convoy','ashore','last'],.2));bed(S_*w(3.4),span(['alone','race','ship','invade','sick','cloud','wind','lift','germ','germ2'],.32));bed(S_*w(2.6),span(['june19','harbour'],.5));bed(S_*w(6),[(m('went',1)+.5,0),(m('went',1)+2,.22),(T-2,.2),(T,0)])
bed(W_*w(3.1),span(['night','right','ship','goback','dawn','germ','june19','harbour','wind','invade','sick'],.3));bed(W_*w(4),span(['maureen','baro','blacksod','nobody','para','moon','germ2'],.08));bed(W_*w(3),[(pr,0),(m('didnt'),.1),(h1,.34),(h1+1.5,.2),(s2-.5,0)])
bed(R_,span(['night','goback','june19','harbour'],.15));bed(R_,span(['right','dawn','ship','germ','enough'],.08));bed(R_,[(m('didnt'),0),(h1,.1),(s2-.6,0)])
bed(noise(T+.1,300,1500)[:N],span(['men','secret'],.05))
# ---- effects
def tick(i,at,g):q=Q(.05);add(fx,(np.sin(2*np.pi*(2300 if i%2 else 1800)*q)+.5*rng.standard_normal(len(q)))*np.exp(-q*160),at,g,.3)
for i in range(7):tick(i,X(.2+i),.2)
for a,b in((ss['baro'],ss['send']),(ss['room'],ss['coming']),(ss['dawn'],ss['dawn']+2.4)):
    for i in range(int(b-a)):tick(i,a+.2+i,.14)
for i in range(3):tick(i,stop+.5+i*.45,.2)
for i in range(2):tick(i,m('stops',1)+.15+i*.45,.2)
th=lambda at,g=.6,p=0:add(fx,thud(),at,g,p)
wh=lambda at,g=.28,d=.7,p=0:add(fx,whoosh(d),at,g,p)
q=Q(2.2);HORN=filt(sum(np.sin(2*np.pi*f*h*q)/h for f in(98,98.9,146.8) for h in range(1,6))*np.minimum(1,q/.15)*np.minimum(1,(2.2-q)/.9),None,600)
def thunder(at,g=.8,p=0):
    x=noise(3.5,30,260);q=Q(3.5);add(fx,x*np.minimum(1,q/.06)*np.exp(-q*.9)*(.6+.4*np.sin(2*np.pi*(2.3*q+np.sin(3*q)))),at,g,p)
def scrib(at,d,g=.05):
    k=0
    while k<d:add(fx,noise(.09,1800,6000)*np.sin(np.pi*Q(.09)/.09),at+k,g*rng.uniform(.5,1));k+=rng.uniform(.09,.17)
def typ(at,n,g=.12,dt=.045):
    for i in range(n):add(fx,noise(.03,1200,7000)*np.exp(-Q(.03)*150),at+i*dt*rng.uniform(.8,1.3),g*rng.uniform(.6,1))
def ringp(at,d):
    q=Q(d);c=((q%3.0)<.4)|(((q%3.0)>.6)&((q%3.0)<1.0));trem=(np.sin(2*np.pi*22*q)>0)*.7+.3;x=(np.sin(2*np.pi*1180*q)+.8*np.sin(2*np.pi*1480*q)+.4*np.sin(2*np.pi*2950*q))*trem*c;add(fx,fftconvolve(x,np.exp(-Q(.12)*35)/60,'full')[:len(q)],at,.16)
def eng(at,d,f,g,p=0):q=Q(d);x=sum(np.sin(2*np.pi*f*h*q*(1+.01*np.sin(3*q))+h)/h for h in range(1,9))+.4*noise(d,60,500);add(fx,filt(x,None,900)*np.sin(np.pi*q/d)**.6,at,g,p)
add(fx,HORN,X(13.9),.06,-.4);wh(X(7.1));wh(X(25.6));wh(X(29.8));[th(X(a)) for a in(11.1,28.9,33.6)];th(X(15.35),.35,-.6)
for i in range(5):th(X(15.95+i*.5),.24 if i<4 else .13,-.5+.1*i)
add(fx,boom(),stop,.7);th(stop,.5);add(fx,boom(),wm,.4);wh(m('didnt')+.1,.45,2,.2);thunder(h1,1.1,-.2);add(fx,boom(),h1,.8)
typ(m('date')+.2,11);wh(pr+.1,.3)
wh(ss['high']+.2,.4,2);th(ss['high']+2.75,.9);add(fx,noise(1.2,400,6000)*np.exp(-Q(1.2)*4),ss['high']+2.78,.4);eng(ss['moon']-.2,5,62,.06)
for i in range(27):scrib(ss['cal']+.45+i*.115,.1,.045)
for n in('five','six','seven'):scrib(m(n),.35,.09);add(mus,cel(86),m(n)+.1,.12)
wh(ss['miss']+.9,.35,1.2);[scrib(ss['miss']+2.2+i*.2,.2,.08) for i in range(3)];th(m('nomoon')+.5,.55);th(ss['secret']+2.85,.8);scrib(ss['pick']+.9,.4,.08);th(ss['pick']+1.7,.8);thunder(m('decent')+1.6,.3);add(fx,boom(),m('agree')+.2,.3)
typ(ss['stagg']+1.7,11);[wh(m('teams')+2+i*.5,.4,.5,(i-1)*.5) for i in range(3)];[th(m('teams')+2.35+i*.5,.4,(i-1)*.5) for i in range(3)];wh(ss['one']+1.8,.35,1.2);th(ss['one']+3,.5)
[ (wh(ss['usa']+i*.21,.16,.25,.3),th(ss['usa']+i*.21+.2,.14)) for i in range(24)];wh(ss['usa']+5.1,.4,.5);add(mus,cel(81),ss['usa']+5.75,.2);th(ss['usago']+.9,.75)
[add(fx,boom(),a,.35) for a in(ss['brit']+.6,m('line')+.3,m('line')+1)];scrib(ss['nosat']+.4,5.4,.06);[(add(mus,cel(74+[0,3,5,7,10,12][i%6]),ss['hand']+.3+i*.28,.07,rng.uniform(-.6,.6)),) for i in range(12)];th(ss['split']+.5,.7,-.4);th(m('split')+2,.7,.4)
[add(fx,np.sin(2*np.pi*880*Q(.5))*np.exp(-Q(.5)*9),ss['ire']+.6+i*1.65,.07) for i in range(3)]
typ(ss['maureen']+.5,14);typ(ss['blacksod']+.5,8);th(ss['neutral']+.7,.6)
q=Q(2.6);add(fx,filt(np.sin(2*np.pi*(420*q-60*q*q)),None,900)*np.sin(np.pi*q/2.6)*.5,ss['baro']+1.6,.07);[typ(ss['send']+.3+i*.6,11) for i in range(4)]
ringp(ss['ring']+.15,1.6);ringp(ss['again']+.3,1.55);th(ss['eng']+.02,.3,.4);th(ss['pc2']+.02,.3,.4);th(ss['check']+1.2,.6);add(fx,boom(),m('hasnt'),.5);[tick(i,m('years')+i*.2,.16) for i in range(11)]
typ(ss['room']+.6,14);add(fx,boom(),m('stops',1)-1.1,.7);th(ss['stops']+1.3,.9);add(fx,HORN,ss['pause']+.5,.06,.4);add(fx,HORN,ss['pause']+1.9,.04,-.4);th(m('convoy')+1.2,.4);add(fx,HORN,ss['alone']+.6,.035,.6);eng(ss['race'],5,78,.09,-.2);eng(ss['race'],5,41,.1,.2)
thunder(ss['night']+.7,1);thunder(ss['night']+3.1,.8,.4);thunder(ss['right']+.1,.6);scrib(ss['bigger']+.5,.35,.1);th(m('after')+1.5,.75)
typ(ss['ship']+1,12)
for i in range(16):add(fx,np.sin(2*np.pi*760*Q(.06 if i%3 else .17))*.8,ss['ship']+3.7+i*.2,.045,.2)
add(mus,cel(86),m('up')+.6,.2);add(mus,cel(89),m('up')+.95,.2);add(mus,cel(90),m('gap')+3.8,.15);th(m('cover')+1.5,.75);thunder(ss['goback']+1.2,.7,-.4);typ(ss['goback']+.4,13)
[th(ss['goes']+a,.5,-.4) for a in(.6,2.2)];[th(m('waits')+1.3+i*.85,.5,.4) for i in range(3)];thunder(ss['dawn']+.6,.7);add(fx,boom(),g0,.9);add(fx,HORN,g0+.3,.07)
scrib(ss['note']+.5,3.6,.06);scrib(m('blame'),2.6,.07);scrib(m('july')+.5,.5,.1);scrib(m('july')+2.3,.4,.07)
typ(ss['germ']+.5,15);th(m('opp')+2.7,.35);eng(ss['war']-.1,3,58,.16);typ(ss['rommel']+.5,12);eng(m('rommel')+3.9,2.4,70,.1);wh(ss['shoes']+1.5,.35,.6);add(mus,cel(84),ss['shoes']+2.2,.2);add(mus,cel(88),ss['shoes']+2.4,.2);scrib(ss['bday']+.9,.45,.1);add(fx,boom(),m('bday',1)-.4,.8)
add(fx,noise(1.6,300,5000)*np.exp(-Q(1.6)*3),ss['sick']+.6,.4);eng(ss['para']-.3,3.4,60,.09);[th(ss['ashore']+.3+i*.18,.3) for i in range(5)];th(ss['gotright']+.6,.95)
[(wh(ss['pers']+i*.3,.2,.3),th(ss['pers']+i*.3+.25,.18)) for i in range(7)];typ(ss['pers']+1.5,14);[add(fx,noise(.05,900,5000)*np.exp(-Q(.05)*60),m('fc')+1.6+i*.1,.07) for i in range(23)];wh(m('slide')+.1,.25,1.2)
add(fx,boom(),m('nothap'),1);th(m('nothap'),.7);wh(m('turn')+.3,.5,2.2,.3);thunder(m('turn')+2.2,.6);scrib(m('never')+.3,.4,.13);[th(ss['wind']+a,.4) for a in(.35,1.45)]
add(mus,cel(86),ss['answer']+.5,.2);add(mus,cel(90),ss['answer']+.65,.2);scrib(ss['answer']+.5,.3,.12);scrib(ss['answer']+1.6,.35,.14);th(ss['answer']+1.85,.4)
typ(ss['codes']+.1,70,.07,.05);wh(ss['same']+.0,.35,.5)
wh(ss['rem']+.8,.35,1.2);[scrib(ss['rem']+2+i*.25,.2,.08) for i in range(3)];th(ss['june19']+.5,.9);[thunder(ss['june19']+a,1,p) for a,p in((.6,0),(3.2,.4),(6,-.4))];thunder(ss['harbour']+2.5,1);[(th(ss['harbour']+2.7+i*.35,.7,rng.uniform(-.6,.6)),add(fx,filt(noise(.5,60,900),None,700)*np.exp(-Q(.5)*7),ss['harbour']+2.7+i*.35,.6)) for i in range(6)]
scrib(m('gods'),1.6,.07);scrib(m('went'),1.3,.07)
for x in(1.2,3.6,5.9):add(fx,HORN,m('went',1)+x,.022,.5)
# ---- mix
r=int(1.8*SR);ir=rng.standard_normal((r,2))*np.exp(-np.arange(r)/SR*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,w:np.stack([x[:,c]+w*fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=rev(mus,.3);fx=rev(fx,.14)*.5
rr=int(.35*SR);ri=rng.standard_normal((rr,2))*np.exp(-np.arange(rr)/SR*16)[:,None];ri/=np.sqrt((ri**2).sum(0));vs=np.stack([v+.07*fftconvolve(v,ri[:,c])[:N] for c in(0,1)],1)
env=np.sqrt(fftconvolve(v**2,np.ones(3600)/3600,'same').clip(0));sp=env>.03;rms=lambda x,k:np.sqrt((x[k]**2).mean());vr=rms(v,sp)
# even out the music between sections, then set it under the voice
me=np.sqrt(fftconvolve(mus.mean(1)**2,np.ones(SR*6)/(SR*6),'same').clip(1e-9));tgt=np.median(me[me>1e-3]);mus*=np.clip((tgt/me)**.5,.6,1.5)[:,None]
mus*=.40*vr/rms(mus.mean(1),sp);du=1-.55*np.clip(env/.08,0,1);du=fftconvolve(du,np.ones(6000)/6000,'same');du[:6000]=1;du[-6000:]=1
b=(mus+fx)*du[:,None]*np.clip((T-tt)/1.5,0,1)[:,None]
R=[]
for n,(a,e) in M.items():
    k=(tt>a)&(tt<e);R.append((round(float(20*np.log10(rms(v,k)/rms(b.mean(1),k))),1),n))
print('closest to voice:',sorted(R)[:10],'median',sorted(R)[len(R)//2])
low=[(d,n) for d,n in R if d<8]
for d,n in low:
    a,e=M[n];k=np.interp(tt,[a-.2,a,e,e+.2],[0,1,1,0]);b*=(1-k*(1-10**((d-8)/20)))[:,None]
o=b+vs;o/=np.abs(o).max()*1.05;sf.write('mix.wav',o,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','final.wav'],check=True)
