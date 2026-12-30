# Example: sound for the D-Day "only three days" clip Short.
from soundkit import *
add(fx,boom(),0,.8)
sec(0,m('tide')-.15,['Dm','Bb','Gm'],1.7,dict(pluck=(1,1.2),bass=(1,1.1),pad=(.6,.9),pulse=(.6,1),drum=(.5,.8)),seed=3)
sec(m('tide')-.05,m('moon')-.15,['Dm','F','Gm','A'],2.3,dict(pluck=(.9,1.1),bass=(.8,1),pad=(.5,.9),pulse=(.3,.7)),seed=4)
sec(m('moon')-.05,m('cal')-.15,['Bb','Gm','A'],1.9,dict(pad=(1,1.1),cel=(.7,.8),bass=(.7,.9)),seed=5)
sec(m('cal')-.05,m('stops')-.12,['Dm','Bb','F','A'],2,dict(pluck=(1,1.2),bass=(.9,1.1),pad=(.6,1),pulse=(.7,1),drum=(.5,.9)),seed=6,out=.04)
sec(m('stops')+1.1,m('gamble')-.15,['Dm','Dd','Bb','A'],2,dict(pad=(1,1.3),bass=(1.1,1.2),pulse=(.6,1.1),drum=(.4,1.2)),seed=7,out=.06)
sec(m('gamble')-.05,T-.1,['Bb','C','Dm'],1.6,dict(pad=(1.2,1.4),bass=(1.1,1.2),high=(.8,1.1),drum=(.8,1)),seed=8,out=.4)
bed(S_*w(5),span(['tide','high'],.22));bed(S_*w(2.8),span(['storm','gamble'],.4));bed(W_*w(3.1),span(['storm','gamble'],.28));bed(R_,span(['storm'],.15));bed(W_*w(4),span(['moon'],.08))
[scrib(i*.1,.09,.05) for i in range(1,25)]
th(ss['tide']+.35,.4);wh(ss['high']+.1,.4,1.9);th(ss['high']+2.75,.9);add(fx,noise(1.2,400,6000)*np.exp(-Q(1.2)*4),ss['high']+2.78,.4);eng(ss['moon']-.1,4.8,62,.07)
for n_ in('five','six','seven'):scrib(m(n_),.35,.1);add(mus,cel(86),m(n_)+.1,.15)
th(ss['pick']+.9,.85);add(fx,boom(),ss['stops'],.7);th(ss['stops']+.9,.9);th(ss['stops']+1.4,.45);scrib(ss['miss']+.3,.8,.09);[scrib(ss['miss']+1.7+i*.25,.2,.1) for i in range(3)]
thunder(ss['storm']+.5,1);thunder(ss['storm']+2.6,.7,.4);th(ss['storm']+.3,.8);th(ss['gamble']+.6,.9);add(fx,boom(),ss['gamble']+.6,.5)
finish()
