# Example: sound for the first-flight fact Short. Copy to job/sound.py and change the cues.
from soundkit import *
sec(0,m('day')-.12,['D','Bm','G','A'],2.4,dict(pluck=(1,1.2),bass=(.9,1),pad=(.5,.8),pulse=(.5,.8),drum=(.5,.7)),seed=3)
sec(m('day')-.1,m('feet')-.12,['D','G','Bm','G'],2,dict(pluck=(1,1.2),bass=(.9,1),pad=(.6,1),pulse=(.5,.9),drum=(.5,.9)),seed=5)
sec(m('feet'),m('age')-.2,['Em','G','D','A' if 0 else 'G'],2,dict(pluck=(1.1,1.2),bass=(.9,1),pad=(.5,.8),drum=(.6,.8),pulse=(.6,.8)),seed=6,out=.05)
sec(m('age')-.05,m('old')-.12,['Bm','G'],1.8,dict(pad=(.9,1.1),mel=(.9,.9),bass=(.7,.8)),seed=7)
sec(m('old')-.1,T-.05,['D','G','D'],2.5,dict(pad=(1.1,1.4),mel=(.9,1),bass=(.8,1),high=(.6,1.2),cel=(.5,.8)),seed=8,out=.4)
bed(S_*w(5.2),span(['day','land','feet','age'],.12));bed(W_*w(4),span(['day','land'],.09));bed(noise(T+.1,200,900)[:N],span(['hook','wing'],.09))
add(fx,boom(),0,.6);prop(0,4.2,.12);prop(ss['day']+.2,4.9,.2,-.2);prop(ss['land'],2.2,.18);prop(ss['wing']+.8,2.8,.12);prop(ss['age'],3.5,.05,.5)
th(ss['day']+.25,.8);th(ss['land']+1.95,.9);th(ss['land']+2.2,.45);[tick(i,ss['land']+i*.167,.2) for i in range(12)]
wh(ss['feet']+.2,.3,1);th(ss['feet']+.95,.8);wh(ss['wing'],.35);th(ss['wing']+.35,.4);th(ss['wing']+1.25,.5);th(ss['age']+1.7,.75);wh(ss['old']-.1,.35,.6);th(ss['old']+.35,.7);add(fx,noise(2.6,1500,7000)*.5,ss['old'],.05)
wh(ss['piece']-.1,.3,.8);th(ss['piece']+.2,.7);[add(mus,cel(n_),ss['piece']+1.5+i*.16,.18,(-.4,0,.4)[i%3]) for i,n_ in enumerate((74,78,81,86))]
# ---- mix
finish()
