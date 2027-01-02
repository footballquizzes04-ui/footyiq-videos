from soundkit import *
S=lambda n:ss[n]
def crack(at,g=.5,p=0):add(fx,thud(),at,g*.8,p);add(fx,noise(.25,1500,8000)*np.exp(-Q(.25)*18),at,g*.5,p)
def clink(at,g=.25):q=Q(.4);add(fx,(np.sin(2*np.pi*3100*q)+.6*np.sin(2*np.pi*4700*q))*np.exp(-q*14),at,g,.3)
def stampfx(at,g=.7):th(at,g);add(fx,noise(.12,300,3000)*np.exp(-Q(.12)*30),at,g*.4)
CR=noise(T+.1,300,2500)[:N]*(.6+.4*np.sin(2*np.pi*tt/1.7))
W2=noise(T+.1,150,700)[:N]
# ---- music by section
c=Z.CH
sec(0,m('onething')-.1,['Dm','Bb','Gm','A'],3.2,dict(pad=(.6,.9),bass=(.6,.8),cel=(.4,.6),high=(.2,.5)),seed=1)
sec(m('onething')-.1,c['s2']-.35,['Dm','F','C','A'],2.4,dict(pad=(.8,1),bass=(.8,1),pluck=(.6,1),pulse=(.3,.7),drum=(0,.5)),seed=2)
sec(c['s2']-.1,m('why')-.1,['F','C','Dm','Bb'],2.4,dict(pluck=(1,1.1),pad=(.6,.8),bass=(.8,.9),cel=(.3,.5)),seed=3)
sec(m('why')-.1,c['s3']-.35,['Dm','A'],2.6,dict(pad=(.9,1),high=(.6,.8),bass=(.6,.7)),seed=4)
sec(c['s3']-.1,m('lesson')-.1,['Gm','Dm','Eb','F'],2.2,dict(pulse=(.6,.9),bass=(.9,1),pad=(.6,.8),pluck=(.5,.7)),seed=5)
sec(m('lesson')-.1,c['s4']-.35,['Gm','Eb','F','D'],2.0,dict(pulse=(.9,1),drum=(.5,.8),bass=(1,1),pad=(.7,.9)),seed=6)
sec(c['s4']-.1,m('winter')-.1,['D','G','Bm','A'],2.6,dict(pluck=(.9,1.1),pad=(.8,1),bass=(.8,.9),mel=(.5,.8),cel=(.2,.4)),seed=7)
sec(m('winter')-.1,c['s5']-.35,['Dm','Bb','Gm','A'],2.8,dict(pad=(1,1.2),bass=(.9,1),high=(.5,.8),pulse=(.2,.5)),seed=8)
sec(c['s5']-.1,m('tac')-.1,['Dm','Gm','A','Dm'],1.9,dict(pulse=(.8,1),drum=(.6,1),bass=(1,1),pad=(.6,.8)),seed=9)
sec(m('tac')-.1,c['s6']-.35,['F','C','Dm','Bb'],2.4,dict(pluck=(.8,1),pad=(.8,.9),bass=(.8,.9),mel=(.3,.5)),seed=10)
sec(c['s6']-.1,m('germ')-.1,['Cm','Ab','Eb','G'],2.6,dict(pad=(1,1.2),bass=(1,1.1),pulse=(.5,.8),high=(.3,.6)),seed=11)
sec(m('germ')-.1,m('dole')-.1,['Cm','Ab','Gm','G'],2.0,dict(pulse=(.9,1),drum=(.5,.9),bass=(1,1),pad=(.7,.9)),seed=12)
sec(m('dole')-.1,c['s7']-.35,['Cm','Ab','Eb','G'],2.8,dict(pad=(1,1.1),bass=(.9,1),high=(.6,.8)),seed=13)
sec(c['s7']-.1,m('aurel')-.1,['F','Dm','Bb','C'],2.3,dict(pluck=(1,1.1),cel=(.4,.7),bass=(.8,.9),pad=(.6,.8),drum=(0,.4)),seed=14)
sec(m('aurel')-.1,c['s8']-.35,['F','C','Bb','F'],2.2,dict(pluck=(1,1.2),pad=(.8,1),bass=(.9,1),pulse=(.4,.6),drum=(.4,.6)),seed=15)
sec(c['s8']-.1,m('still')-.1,['Am','F','C','G'],3.0,dict(pad=(1,1.2),mel=(.7,.9),bass=(.8,.9)),seed=16)
sec(m('still')-.1,m('next')-.15,['F','C','Dm','Bb'],3.0,dict(pad=(1.1,1.3),mel=(.8,1),high=(.6,1),cel=(.4,.7),bass=(.8,1)),seed=17,out=.6)
sec(m('next')-.1,T-.05,['Dm','Bb'],2.0,dict(pad=(.9,1),bass=(1,1.2),pulse=(.6,.9),drum=(.6,.8)),seed=18,out=1.5)
# ---- beds
bed(S_*w(5.5),span(['sea','fleet','isis','crowd','army','heron','winter','fix','obelisk'],.13))
bed(W_*w(3.2),span(['winter','fix'],.12));bed(R_,span(['fix'],.05))
bed(CR,span(['million','queue','lesson','forum','crowd','dole','shrink'],.08))
bed(W2*w(7),span(['hill','size','dig','big','still','count'],.07))
bed(noise(T+.1,60,400)[:N],span(['aurel'],.06))
# ---- effects
add(fx,boom(),0,.5);wh(S('size')-.2,.25);stampfx(m('size')+.6);tick(0,m('size')+1.3,.2)
[tick(i,m('size')+2.6+i*.2,.12) for i in range(9)]
crack(S('dig')+.6,.6);[crack(S('dig')+1+i*.35,.25,(-1)**i*.4) for i in range(6)];stampfx(m('shards')+.4)
[th(S('jars')+.4+i*.3,.5) for i in range(3)];[add(fx,noise(1.8,200,1200)*np.sin(np.pi*Q(1.8)/1.8),m('oil')+.2+.3*i,.08) for i in range(3)]
[wh(S('onething')+.2+i*.2,.15,.4) for i in range(4)];th(S('onething')+2.2,.5)
[tick(i,S('million')+i*.1,.12) for i in range(26)]
[ (th(S('notruck')+.15+i*.9,.5),wh(S('notruck')+.6+i*.9,.3,.4)) for i in range(3)]
[wh(S('promise')+.6*i,.3,.5,(-.5,-.2,.2,.5)[i]) for i in range(4)];add(fx,boom(),m('secret'),.55);stampfx(m('secret')+2.9,.6)
wh(S('big'),.3,1);[tick(i,S('guess')+1+i*.5,.15) for i in range(6)];stampfx(S('guess')+.5)
bed(noise(T+.1,1500,6000)[:N],span(['grain'],.08));[th(m('bread')+i*.6,.5) for i in range(3)]
[th(S('tonnes')+.2+i*.065,.12,(-1)**i*.3) for i in range(70)]
stampfx(S('fields')+1.2);[th(S('italy')+.5+i*.9,.3) for i in range(8)];[clink(m('italy')+2+i*.33) for i in range(6)]
stampfx(S('sea')+.9);wh(S('why'),.25,.8);th(m('care')+.3,.5)
typ(S('gracchus')+.4,14);scrib(S('cheap')+1.2,.5,.08);th(S('cheap')+1.8,.4)
typ(S('clodius')+.4,8);stampfx(m('free')+.2,.9);[tick(i,S('queue')+i*.1,.12) for i in range(25)]
th(S('ration')+.3,.5);[th(m('two')+.2+i*.3,.4) for i in range(4)]
typ(S('caesar')+.3,12);[tick(i,S('caesar')+1+i*.12,.12) for i in range(12)];typ(m('augustus')+.2,8)
th(m('votes'),.4);add(fx,boom(),m('riots'),.35);[th(m('riots')+.3+i*.27,.35,(-1)**i*.5) for i in range(10)]
typ(S('juvenal')+.4,7);scrib(S('juvenal')+.5,2,.06);add(fx,boom(),m('panem'),.25);th(m('panem')+1,.6)
th(S('where')+.4,.5)
[wh(m(n),.25,.6) for n in('sicily','africa','egypt')];[th(m(n)+.3,.4) for n in('sicily','africa','egypt')]
bed(W_*w(2.6),span(['nile'],.1));[th(m('josephus')+.8+i*.08*4,.2) for i in range(4)];typ(m('josephus')+.3,8)
wh(S('barges'),.25,1);wh(S('fleet'),.25,1);th(S('fleet')+1.5,.4);typ(S('isis')+.5,8);[tick(i,m('long')+.2+i*.1,.1) for i in range(14)]
add(fx,boom(),S('attica')+.6,.3);[th(S('attica')+i*.035,.08,(-1)**i*.3) for i in range(90)]
thunder(m('storms')+.8,.9);thunder(m('storms')+3.5,.6);stampfx(m('storms')+.3,.5);[th(m('gap')+i*1.1,.3) for i in range(5)]
stampfx(S('what')+1.6);typ(S('claud')+.4,14)
[th(m('pelt')+i*.12,.18,(-1)**i*.6) for i in range(25)];[wh(m('back')+.1+i*.3,.15,.3) for i in range(6)]
stampfx(S('fifteen')+.9,.8);[th(S('fifteen')+2.2+i*.29,.25) for i in range(15)]
scrib(S('tac')+.3,2.5,.06);wh(m('boats'),.3,.8);[th(m('chance')+j*.15,.3*(1-j/8),(-.5,.5)[j%2]) for j in range(8)]
scrib(S('fix')+.2,1.5,.07);thunder(m('insure')+.4,.8);[clink(m('insure')+3.3+i*.17) for i in range(10)];stampfx(m('insure')+3)
[ (th(S('builders')+.3+i*.5,.35,-.4),th(S('builders')+.55+i*.5,.3,.4)) for i in range(12)]
wh(S('harbour'),.3,1);th(S('harbour')+1.2,.4);wh(m('naples')+1,.2,1)
add(fx,boom(),S('obelisk')+5,.4);add(fx,noise(3,80,700)*np.sin(np.pi*Q(3)/3),S('obelisk')+2.5,.15)
add(fx,boom(),m('weapon')+.3,.4);wh(m('weapon')+.1,.35,.6);stampfx(m('weapon')+.6)
typ(S('aug2')+.3,10);wh(m('eg2'),.3,1);stampfx(S('ban')+1.6,.6);[th(S('ban')+.3+i*.33,.2) for i in range(8)];th(m('why2')+2,.5)
typ(S('germ')+.5,14);[th(m('granary')+.3+i*.25,.25) for i in range(5)];bed(noise(T+.1,1500,6000)[:N],span(['tour'],.05))
typ(S('tib')+.3,8);stampfx(m('perm')+.4,.8);th(m('popular')+.6,.4)
[wh(S('sixnine')+.4+i*.55,.25,.5) for i in range(4)];stampfx(S('sixnine')+2.4,.7)
typ(S('vesp')+.3,9);wh(m('egypt3'),.3,1);th(m('hold')+.5,.5);add(fx,HORN,m('won')+.6,.12);stampfx(m('won')+1,.8)
wh(m('line'),.3,1);[crack(S('smash')+.56+i*1.43,.35,(-.5,-.2,.2,.5)[i%4]) for i in range(int((m('lime')-S('smash'))/1.43))]
add(fx,noise(2.5,3000,9000)*np.sin(np.pi*Q(2.5)/2.5),m('lime')+.2,.08)
wh(S('spain'),.25,1);[th(m('weights')+i*1.2,.3) for i in range(4)];[typ(m('weights')+i*1.2,8) for i in range(4)];th(m('cheat')+.8,.4)
th(S('empty')+.3,.3);crack(m('reuse')+.2,.7);crack(m('useless')+.8,.4);th(m('useless')+1.3,.5)
[crack(S('peak')+i*.91,.2,(-1)**i*.5) for i in range(10)];[tick(i,S('peak')+i*.12,.12) for i in range(24)]
th(S('count')+.2,.4);th(m('disputed')+.3,.4);stampfx(m('either')+.5,.8)
typ(S('aurel')+.3,14);add(fx,noise(4,60,500),m('ovens'),.08);[th(m('ovens')+.5+i*.5,.35) for i in range(5)];[th(m('pork')+q,.45) for q in(.1,.7,1.3)];stampfx(m('peak2')+.5,.6)
th(S('end')+1.2,.5);typ(S('const')+.3,12);th(S('const')+.5,.5);wh(m('divert')+.3,.35,1.5)
[ (wh(m('vandal')+.2*i,.18,.7)) for i in range(5)];add(fx,boom(),m('lost'),.5);th(m('lost')+.2,.6)
[tick(i,m('guess2')+1+i*.16,.1) for i in range(25)];add(fx,boom(),S('still'),.3)
wh(S('next')-.2,.35,1);add(fx,boom(),S('next')+.9,.55);th(S('next')+.95,.7)
finish(1.2)
