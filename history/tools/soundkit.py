"""Sound kit for You Back Then videos.
Use from job/sound.py:  from soundkit import *  then add music (sec), ambience (bed/span) and effects, then call finish().
"""
import numpy as np, soundfile as sf, subprocess, json, random
from scipy.signal import fftconvolve, butter, sosfilt
from functools import lru_cache
import short as Z   # job/short.py: defines SHOTS, ST, m (word timings), T
M,CH,T=Z.m,{},Z.T;SR=24000;N=int(T*SR);tt=np.arange(N,dtype='f4')/SR;rng=np.random.default_rng(4)
ss={s[0]:a for s,a in zip(Z.SHOTS,Z.ST)};m=lambda n,i=0:M[n][i]
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','job/v.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=1,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.5:attack=12:release=180:makeup=3dB','-ar',str(SR),'job/vv.wav'],check=True)
v,_=sf.read('job/vv.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v*=.8/np.abs(v).max()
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
# ---- ambience
def bed(x,pts,g=1):
    e=np.interp(tt,[p[0] for p in pts],[p[1] for p in pts],left=0,right=0);fx[:]+=(x[:N]*e*g)[:,None]
def span(names,g,f=.4):
    P=[]
    for n in names:
        i=[q[0] for q in Z.SHOTS].index(n);a=Z.ST[i];b=Z.ST[i+1] if i+1<len(Z.ST) else T
        P+=[(a,0),(a+f,g),(max(a+f,b-f*.5),g),(b+.15,0)]
    P=sorted(P);return [(x+i*1e-4,y) for i,(x,y) in enumerate(P)]
w=lambda p:(.6+.4*np.sin(2*np.pi*tt/p));S_=noise(T+.1,80,900)[:N];W_=noise(T+.1,250,1100)[:N];R_=noise(T+.1,2500,9000)[:N]
def tick(i,at,g):q=Q(.05);add(fx,(np.sin(2*np.pi*(2300 if i%2 else 1800)*q)+.5*rng.standard_normal(len(q)))*np.exp(-q*160),at,g,.3)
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
def prop(at,d,g,p=0):
    q=Q(d);x=(np.sin(2*np.pi*17*q)>.2)*filt(rng.standard_normal(len(q)),90,900);x=x/np.abs(x).max()+.5*np.sin(2*np.pi*68*q);add(fx,x*np.sin(np.pi*np.clip(q/d,0,1))**.4,at,g,p)
def finish(fade_end=.5):
    global mus,fx
    r=int(1.8*SR);ir=rng.standard_normal((r,2))*np.exp(-np.arange(r)/SR*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
    rev=lambda x,w:np.stack([x[:,c]+w*fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
    mus=rev(mus,.3);fx=rev(fx,.14)*.5
    rr=int(.35*SR);ri=rng.standard_normal((rr,2))*np.exp(-np.arange(rr)/SR*16)[:,None];ri/=np.sqrt((ri**2).sum(0));vs=np.stack([v+.07*fftconvolve(v,ri[:,c])[:N] for c in(0,1)],1)
    env=np.sqrt(fftconvolve(v**2,np.ones(3600)/3600,'same').clip(0));sp=env>.03;rms=lambda x,k:np.sqrt((x[k]**2).mean());vr=rms(v,sp)
    # even out the music between sections, then set it under the voice
    me=np.sqrt(fftconvolve(mus.mean(1)**2,np.ones(SR*6)/(SR*6),'same').clip(1e-9));tgt=np.median(me[me>1e-3]);mus*=np.clip((tgt/me)**.5,.6,1.5)[:,None]
    mus*=.40*vr/rms(mus.mean(1),sp);du=1-.55*np.clip(env/.08,0,1);du=fftconvolve(du,np.ones(6000)/6000,'same');du[:6000]=1;du[-6000:]=1
    b=(mus+fx)*du[:,None]*np.clip((T-tt)/fade_end,0,1)[:,None]
    R=[]
    for n,(a,e) in M.items():
        k=(tt>a)&(tt<e);R.append((round(float(20*np.log10(rms(v,k)/rms(b.mean(1),k))),1),n))
    print('closest to voice:',sorted(R)[:10],'median',sorted(R)[len(R)//2])
    low=[(d,n) for d,n in R if d<8]
    for d,n in low:
        a,e=M[n];k=np.interp(tt,[a-.2,a,e,e+.2],[0,1,1,0]);b*=(1-k*(1-10**((d-8)/20)))[:,None]
    o=b+vs;o/=np.abs(o).max()*1.05;sf.write('job/mix.wav',o,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','job/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','job/final.wav'],check=True)
