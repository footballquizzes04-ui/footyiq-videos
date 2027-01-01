import numpy as np, json, wave, math
SR=44100; TEASE=0.0
TL=json.load(open('timeline.json'))
END=max(g['s0']+g['dur'] for g in TL); TOTAL=END+2.2
a=np.zeros(int(TOTAL*SR),np.float32); rng=np.random.default_rng(2)
def add(x,at,g=1.0):
    o=int(at*SR); n=min(len(x),len(a)-o)
    if n>0 and o>=0: a[o:o+n]+=x[:n]*g
mf=lambda m:440*2**((m-69)/12)
def tone(f,d,dec=6,h=(1,.4,.15)):
    t=np.arange(int(d*SR))/SR; return sum(hh*np.sin(2*np.pi*f*(k+1)*t) for k,hh in enumerate(h))*np.exp(-t*dec)
PENT=[0,2,4,7,9]
def quant(m):
    o,r=divmod(int(round(m)),12); best=min(PENT,key=lambda x:abs(x-r)); return o*12+best
for ci,g in enumerate(TL):
    T=np.array(g['t']); V=np.array(g['vals'],float); mx=g['max']
    t0,t1=T[0],T[-1]+1.2
    ts=np.arange(int(t0*SR),int(t1*SR))/SR
    v=np.interp(ts,T,V)
    midi=46+38*np.sqrt(v/mx)
    f=440*2**((midi-69)/12)
    ph=2*np.pi*np.cumsum(f)/SR
    env=np.ones_like(ts); fade=int(0.15*SR); env[:fade]=np.linspace(0,1,fade); env[-int(1.0*SR):]=np.linspace(1,0,int(1.0*SR))
    sig=(np.sin(ph)+0.35*np.sin(2*ph)+0.15*np.sin(3*ph)+0.07*np.sin(4*ph))*0.11*env
    add(sig.astype(np.float32),t0)
    # plucks per month
    for i in range(len(V)):
        m=quant(46+38*math.sqrt(V[i]/mx))+12
        add(tone(mf(m),0.4,9),T[i],0.13)
    # crashes
    for i in range(len(V)-1):
        if V[i]>0.08*mx and V[i+1]<V[i]*0.55:
            d=max(0.4,T[i+1]-T[i]+0.2); tt=np.arange(int(d*SR))/SR
            fr=900*np.exp(-tt*3)+80; sw=np.sin(2*np.pi*np.cumsum(fr)/SR)*0.18+rng.standard_normal(len(tt))*0.06
            add((sw*np.exp(-tt*1.5)).astype(np.float32),T[i])
    # all-time peak boom + chord
    pk=int(np.argmax(V)); tt=np.arange(int(2.0*SR))/SR
    boom=np.tanh(3*np.sin(2*np.pi*(45+80*np.exp(-tt*8))*tt))*np.exp(-tt*2)
    add((boom*0.55).astype(np.float32),T[pk])
    for m in [72,76,79,84]: add(tone(mf(m),1.6,2.2),T[pk],0.08)
    # other big spikes (comebacks): local maxima > 25% of max after a low
    for i in range(1,len(V)):
        if i!=pk and V[i]>0.25*mx and V[i-1]<0.1*mx:
            add((boom*0.4).astype(np.float32),T[i])
            for m in [67,71,74,79]: add(tone(mf(m),1.4,2.5),T[i],0.09)
    # label pops
    for idx,txt in g['notes']:
        add(tone(1760,0.15,30),T[idx],0.08)
    # transition whoosh
    if ci>0:
        d=0.6; tt=np.arange(int(d*SR))/SR; add((rng.standard_normal(len(tt))*np.sin(np.pi*tt/d)*0.18).astype(np.float32),g['s0']-0.6)
# soft beat
beat=60/112; t=0.0
kt=np.arange(int(0.25*SR))/SR; kick=np.sin(2*np.pi*(50+70*np.exp(-kt*25))*kt)*np.exp(-kt*12)
ht=np.arange(int(0.04*SR))/SR; hat=rng.standard_normal(len(ht))*np.exp(-ht*100)
while t<END:
    add(kick.astype(np.float32),t,0.22); add(hat.astype(np.float32),t+beat/2,0.05); t+=beat
# ending chord
for m in [60,64,67,72]: add(tone(mf(m),5,0.7),END,0.07)
out=np.tanh(a*1.2)*0.9
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
print('ok')
