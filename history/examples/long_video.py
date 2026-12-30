from lib import *
import os as _os
tmj=json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'dday_timing.json')));M=tmj['M'];CH=tmj['ch'];TT=tmj['T']
ON=[0,1.0,4.02,7.84,12.07,12.57,16.17,20.29,21.79,23.96,26.25,30.21,34.46,35.46,37.89,40.71,43.95]
m=lambda n,i=0:M[n][i]
NN=[0,1.0,m('date'),m('inv'),m('inv',1),m('ships'),m('man'),m('man',1),m('notgen'),m('weatherman'),m('dday'),m('great'),m('great',1),m('problem'),m('didnt'),m('didnt',1),38.2]
def oldt(t): return float(np.interp(t,NN,ON))
def newt(o): return float(np.interp(o,ON,NN))
NA=(hx('b5312a'))
# ---- section 2
def land(c,t,p,A): zoom(c,1+.05*p);beach(c,t,.1,'fair')
def tide(c,t,p,A):
    zoom(c,1.02+.06*p,960,700);beach(c,t,.06,'dawn',marks=seg(t,A('tide')+3.2,A('tide')+3.8))
    for i,(x,s) in enumerate(((420,.62),(980,.7),(1500,.6))):lcraft(c,x+12*t,556+5*math.sin(t*1.6+i),s*(.75+.12*p),.02*math.sin(t*1.3+i),men=False)
    c.identity_matrix();a=seg(t,.5,.9);c.save();c.translate(0,-30*(1-a));box(c,'LOW TIDE',110,150,64,hx('2f6f8a'),a);c.restore()
def high(c,t,p,A):
    zoom(c,1.08,960,700);k=seg(t,0,1.9);beach(c,t,.06+.94*k,'dawn',marks=.9*seg(t,1.6,2.2))
    u=seg(t,.8,3);lcraft(c,980,600+170*u,.8+.75*u,.03*math.sin(t*2)+(.22*pop(t,2.75,.25)),men=True)
    if 2.7<t<2.86:c.set_source_rgba(1,1,1,.5);c.paint()
    c.identity_matrix();box(c,'HIGH TIDE',110,150,64,RED,1)
def moon(c,t,p,A,scatter=0):
    grad(c,0,H,'0a1633','2c4a78');c.paint();r=random.Random(4)
    for i in range(80):c.set_source_rgba(1,1,.9,.3+.3*math.sin(t*2+i));c.arc(r.uniform(0,W),r.uniform(0,H*.8),r.uniform(1.3,3.2),0,7);c.fill()
    mx,my_=1450-20*p,290;glow(c,mx,my_,620,(.9,.93,1),.6);c.arc(mx,my_,130,0,7);c.set_source_rgb(*hx('f4efd9'));c.fill();c.set_source_rgba(.6,.6,.55,.35)
    for dx,dy,q in((-40,-30,26),(35,20,36),(-10,62,18),(52,-52,15)):c.arc(mx+dx,my_+dy,q,0,7);c.fill()
    clouds(c,420,t*2,hx('3a5580'),.5+.3*scatter,9,1.2,5+6*scatter)
    for i in range(3):
        x=(260+i*330+t*95)%2400-200;y=170+i*62;c.save();c.translate(x,y);c.scale(.9,.9);c.set_source_rgb(*hx('0a1222'));c.move_to(-128,-10);c.curve_to(-40,-24,70,-26,96,-14);c.curve_to(116,-4,112,10,86,14);c.curve_to(30,20,-60,12,-128,-2);c.close_path();c.fill();c.move_to(-134,-4);c.curve_to(-146,-40,-128,-58,-112,-54);c.curve_to(-104,-40,-96,-20,-92,-10);c.close_path();c.fill();rrect(c,-34,2,84,11,5);c.fill();rrect(c,22,4,52,20,9);c.fill();c.set_source_rgba(.6,.7,.9,.35);c.save();c.translate(78,14);c.scale(4,26*abs(math.sin(t*37+i))+4);c.arc(0,0,1,0,7);c.restore();c.fill();c.restore()
    for i in range(26):
        s=r.uniform(.45,1.15);x=r.uniform(40,W-40)+(t*(60+90*r.random())*scatter)+16*math.sin(t+i);y=(r.uniform(-500,900)+t*95*s)%1300-150;c.save();c.translate(x,y);c.rotate((.1+.25*scatter)*math.sin(t*1.3+i));c.scale(s,s)
        c.move_to(-58,0);c.curve_to(-52,-72,52,-72,58,0);c.curve_to(38,-16,20,-16,0,0);c.curve_to(-20,-16,-38,-16,-58,0);c.close_path();shape(c,hx('8fa083'),5)
        for q in(-52,-18,18,52):c.move_to(q,-2);c.line_to(0,68)
        c.set_source_rgb(*INK);c.set_line_width(2.5);c.stroke();c.arc(0,72,8,0,7);c.fill();rrect(c,-9,78,18,30,6);c.fill();c.restore()
    c.move_to(-50,H+50);c.line_to(-50,960);[c.line_to(x,965+16*math.sin(x/170)+9*math.sin(x/61)) for x in range(-50,W+90,30)];c.line_to(W+60,H+50);c.close_path();c.set_source_rgb(*hx('0a121c'));c.fill()
def cal(c,t,p,A):
    desk(c);zoom(c,1+.06*p,960,560);cr={};od=[d for d in range(1,31) if d not in(5,6,7)];random.Random(3).shuffle(od)
    for i,d in enumerate(od):cr[d]=cl((t-.4-i*.115)/.22)
    calendar(c,t,cr,{5:seg(t,A('five')-.05,A('five')+.35),6:seg(t,A('six')-.05,A('six')+.35),7:seg(t,A('seven')-.05,A('seven')+.35)})
def miss(c,t,p,A):
    desk(c);k=seg(t,.9,2.2);c.translate(0,-210*k);zoom(c,1.06+.18*k,960,640);cr={d:1 for d in range(1,31) if d not in(5,6,7,19,20,21)};cr.update({d:seg(t,.2+.15*i,.45+.15*i) for i,d in enumerate((5,6,7))});n=seg(t,A('nomoon')+.1,A('nomoon')+.6)
    def mo(c,x,y):
        c.arc(x+52,y-38,24,0,7);c.set_source_rgb(*lerp(hx('e9c655'),hx('39404a'),n));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    calendar(c,t,cr,{d:seg(t,2.2+i*.2,2.6+i*.2) for i,d in enumerate((19,20,21))},icons={d:mo for d in(5,6,7,19,20,21)})
    c.identity_matrix();stamp(c,'NO MOONLIGHT',960,935,96,CREAM,cl((t-A('nomoon')-.5)/.16),-.04,NA)
def crowd(c,t,p,sh=0):
    grad(c,0,H,'2c3f4c','5b6a62');c.paint();zoom(c,1.02+.06*p)
    for row in range(5):
        s=.46+row*.17;y=330+row*150;n=13-row
        for i in range(n+2):
            x=(i-.5+(row%2)*.5)*W/n-40;char(c,'soldier',x+6*math.sin(i*3+row),y+4*math.sin(t*1.5+i*2.1+row),s,look=.6*math.sin(i*7+row+(t*.8 if sh else 0)),blink=1 if (t*.7+i*.37+row*.61)%2.6<.1 else 0,mouth=-.2)
        c.set_source_rgba(.1,.15,.2,.16*(4-row)/4+.02);c.paint()
def men(c,t,p,A): crowd(c,t,p);c.identity_matrix();op.tag(c,'150,000+ MEN','READY TO GO ON D-DAY',110,190,t,.25)
def secret(c,t,p,A): crowd(c,t+2.8,p,1);c.identity_matrix();c.set_source_rgba(0,0,0,.35*seg(t,2.4,2.9));c.paint();stamp(c,'TOP SECRET',960,540,170,CREAM,cl((t-2.85)/.16),-.06,NA)
def pick(c,t,p,A):
    desk(c);k=seg(t,0,4);zoom(c,1.15+.25*k,760,470);cr={d:1 for d in range(1,31) if d not in(5,6,7)};calendar(c,t,cr,{5:seg(t,.9,1.4)})
    c.identity_matrix();stamp(c,'D-DAY: 5 JUNE',1290,760,104,CREAM,cl((t-1.7)/.16),-.05,NA)
def decent(c,t,p,A):
    k=.5+.5*math.sin((t-A('decent'))*2.2-1.2);beach(c,t,.2,'fair');q=seg(k,.35,.65)
    if q>0:c.push_group();beach(c,t,.3,'storm',amp=22);rain(c,t,160,.4);c.pop_group_to_source();c.paint_with_alpha(q)
    a=A('agree')
    if t>a:
        c.set_source_rgba(0,0,0,.3*seg(t,a,a+.3));c.paint();text(c,'?',W/2,H/2+170,520*max(.01,pop(t,a+.2)),CREAM,'Special Elite',al='c')
# ---- section 3
def stagg(c,t,p,A):
    blit(c,ROOM);zoom(c,1.05+.06*p,960,400);c.set_source_rgba(.04,.09,.13,.45);c.paint();char(c,'stagg',1280,430,1.5,look=-.4,brow=2,mouth=.3,blink=1 if 2<t<2.12 else 0);c.identity_matrix();op.tag(c,'JAMES STAGG','CHIEF WEATHER FORECASTER, AGED 43',110,900,t,1.6)
def panel(c,i,n,f,t):
    k=ease(cl((t-.5*i)/.4));w=W/n;c.save();c.translate(0,(1-k)*H*(1 if i%2 else -1));c.rectangle(i*w,0,w,H);c.clip();c.translate(i*w+w/2,0);f();c.restore()
    c.rectangle((i+1)*w-5,0,10,H*k);c.set_source_rgb(*INK);c.fill()
def teams(c,t,p,A):
    c.set_source_rgb(*INK);c.paint();tt_=t-A('teams')-2.0
    for i,(kd,bg,n1,n2) in enumerate((('met','31506b','MET OFFICE','BRITISH'),('navy','2b5a54','ROYAL NAVY','BRITISH'),('us','7a4a32','US AIR FORCES','AMERICAN'))):
        def f():
            rad(c,0,460,900,hx(bg),lerp(hx(bg),INK,.6));c.paint();char(c,kd,0,440,1.35,look=(0,.2,-.2)[i],brow=(1,-1,3)[i],mouth=(.2,-.3,.6)[i],blink=1 if (t+i)%2.9<.12 else 0)
            c.rectangle(-330,860,660,220);c.set_source_rgba(.04,.06,.09,.85);c.fill();text(c,n1,0,945,68,CREAM,'Special Elite',al='c');text(c,n2,0,1000,36,(.72,.8,.85),sp=7,al='c')
        panel(c,i,3,f,max(0,tt_) if tt_>0 else 0)
    if t<A('teams')+2.0:
        close(c,'stagg',t,s=1.6,look=.1,brow=0)
def one(c,t,p,A):
    desk(c);k=seg(t,1.7,3.0)
    for i,(x,r_,n) in enumerate(((360,-.12,'MET OFFICE'),(960,.03,'ROYAL NAVY'),(1560,.11,'US AIR FORCES'))):
        c.save();paper(c,lerp((x,),(960,),k)[0],500+ (i-1)*8*k,460,600,r_*(1-k*.7));text(c,n,0,-215,46,INK,'Special Elite',al='c')
        for j in range(4):c.save();c.translate((-60,40,10)[i],(40,-20,60)[i]);c.scale(1,(.8,.6,.9)[i]);c.arc(0,0,40+j*36,0,7);c.restore();c.set_source_rgb(*hx('31506b'));c.set_line_width(4);c.stroke()
        text(c,('WAIT','WAIT','GO')[i],0,265,70,(RED,RED,hx('2f7a4f'))[i],'Special Elite',al='c');c.restore()
    if k>.9:
        a=max(.01,pop(t,3.0));c.save();c.translate(960,500);c.scale(a,a);c.translate(-960,-500);paper(c,960,500,620,680,-.02);text(c,'ONE ANSWER',0,-210,84,INK,'Special Elite',al='c');text(c,'?',0,200,380,RED,'Special Elite',al='c');c.restore()
CS=[PM.cam(*q) for q in((-12,56,.62),(-20,52,.5),(-5,57,.66),(-16,58,.55))]
MINI=[]
def mini(i):
    while len(MINI)<=i:
        a,s=surf();q=C.Context(s);j=len(MINI);r=random.Random(j+3);chart(q,j,PM.cam(-10+r.uniform(-6,6),55+r.uniform(-2,3),.6),[(r.uniform(-25,5),r.uniform(52,64),r.uniform(25,50),r.uniform(260,420),r.uniform(200,300))]);MINI.append(a)
    return C.ImageSurface.create_for_data(memoryview(MINI[i]).cast('B'),C.FORMAT_ARGB32,W,H)
def sheet(c,i,x,y,w,rot,yr=None):
    c.save();h=w*H/W;paper(c,x,y,w+50,h+110,rot);c.translate(-w/2,-h/2-30);c.save();c.scale(w/W,w/W);c.set_source_surface(mini(i));c.paint();c.restore();c.rectangle(0,0,w,h);c.set_source_rgb(*INK);c.set_line_width(4);c.stroke();text(c,yr or str(1904+(i*37)%40),w/2,h+56,56,INK,'Special Elite',al='c');c.restore()
def usa(c,t,p,A):
    desk(c);r=random.Random(7)
    for i in range(24):
        a=i*.21
        if t<a:break
        k=ease(cl((t-a)/.3));X,Y,R=r.uniform(330,1000),r.uniform(340,760),r.uniform(-.3,.3);sheet(c,i%9,lerp((2300,),(X,),k)[0],Y,520,R,str(1899+(i*17)%40))
    k=seg(t,5.1,5.6)
    if k>0:c.set_source_rgba(0,0,0,.5*k);c.paint();sheet(c,2,lerp((-500,),(430,),k)[0],540,690,-.02,'A DAY LIKE IT');sheet(c,2,lerp((2400,),(1490,),k)[0],540,690,.02,'TODAY');text(c,'=',960,600,240*max(.01,pop(t,5.7)),CREAM,al='c')
def usago(c,t,p,A): close(c,'us',t,('7a4a32','2e1b14'),1280,540,1.75,look=-.3,brow=3,mouth=.9);stamp(c,'5 JUNE: GO',560,520,130,CREAM,cl((t-.9)/.16),-.06,hx('2f7a4f'))
def brit(c,t,p,A):
    cam=PM.cam(-17+1.5*p,55.5,.52+.01*p);n=t-A('line');chart(c,t,cam,[(-5,60,46*seg(t,.2,1.5),250,200),(-21,55.5,46*seg(n,.2,.9),230,190),(-36,52,46*seg(n,.9,1.6),230,190)])
    for i,(lo,la) in enumerate(((-5,60),(-21,55.5),(-36,52))):
        a=(seg(t,1,1.5),seg(n,.6,1),seg(n,1.3,1.7))[i];x,y=pt(cam,lo,la);text(c,'L',x,y+40,120,RED,a=a,al='c')
        if i and a>0:arrow(c,[(x+70+j*12,y-20-j*5) for j in range(int(12*a)+1)],RED,9,a=a)
    clab(c,'BRITAIN',*pt(cam,-2,53),30);clab(c,'ATLANTIC OCEAN',*pt(cam,-19,48.5),40,.7)
def nosat(c,t,p,A):
    desk(c);zoom(c,1+.05*p);c.save();paper(c,960,560,1500,860,-.015);c.rectangle(-720,-400,1440,800);c.clip();c.translate(-960,-560)
    cam=PM.cam(-6,56,.56);blit(c,cv2.addWeighted(PM.view(cam),.9,np.full((H,W,4),255,np.uint8),.1,0));c.rotate(0)
    last=None
    for j in range(7):
        k=cl((t-.3-j*.8)/.8)
        if k<=0:break
        R=70+j*62;pts=[(930+R*1.25*math.cos(a)*(1+.06*math.sin(3*a+j)),430+R*.85*math.sin(a)*(1+.05*math.cos(2*a))) for a in (q/60*6.283*k-1.2 for q in range(61))]
        poly(c,pts,False);c.set_source_rgb(*hx('31506b'));c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();last=pts[-1]
    c.restore()
    if last:
        x,y=last;c.save();c.translate(x,y+2);c.rotate(.75);poly(c,[(0,0),(16,-40),(16,-330),(-16,-330),(-16,-40)]);shape(c,hx('d9a23a'),6);poly(c,[(0,0),(7,-17),(-7,-17)]);c.set_source_rgb(*INK);c.fill();c.restore()
    c.identity_matrix()
ST=[(-30,57,'s'),(-24,50,'s'),(-19,60,'s'),(-28,46,'p'),(-14,55,'p'),(-22,64,'w'),(-7,62,'w'),(-10,54.2,'w'),(-5,50,'w'),(-1.2,60.2,'w'),(-9,39,'w'),(-12,48,'p')]
def hand(c,t,p,A):
    cam=PM.cam(-13,54.5,.62);blit(c,cv2.addWeighted(PM.view(cam),.62,np.full((H,W,4),(58,44,32,255),np.uint8),.38,0));e=pt(cam,-1.2,51.2)
    for i,(lo,la,k) in enumerate(ST):
        x,y=pt(cam,lo,la);a=pop(t,.3+i*.28)
        if a<=0:continue
        u=seg(t,.7+i*.28,1.5+i*.28);c.move_to(x,y);c.line_to(x+(e[0]-x)*u,y+(e[1]-y)*u);c.set_source_rgba(*AMB,.75);c.set_line_width(5);c.set_dash([16,12],-t*60);c.stroke();c.set_dash([])
        c.save();c.translate(x,y);c.scale(a,a);glow(c,0,0,70,AMB,.5)
        if k=='s':warship(c,0,0,.26)
        elif k=='p':biplane(c,0,0,.42,t)
        else:c.rectangle(-5,-40,10,50);c.set_source_rgb(*INK);c.fill();poly(c,[(0,-44),(40,-32),(0,-20)]);shape(c,RED,4);c.arc(0,12,12,0,7);shape(c,AMB,5)
        c.restore()
    glow(c,*e,130,(1,.95,.8),.8);c.arc(*e,17,0,7);shape(c,CREAM,6)
def split(c,t,p,A):
    for i,(kd,bg,wd,cc,g) in enumerate((('us','2f6b4a','GO',hx('2f7a4f'),0),('met','7a2f2a','WAIT',RED,A('split')+1.5))):
        c.save();c.rectangle(i*W/2,0,W/2,H);c.clip();c.translate(i*W/2+W/4,0);rad(c,0,460,900,hx(bg),lerp(hx(bg),INK,.65));c.paint();char(c,kd,0,470,1.6,look=(.8,-.8)[i],brow=(3,-3)[i],mouth=(.7,-.7)[i]);c.translate(0,0);stamp(c,wd,0,950,150,CREAM,cl((t-.5-g)/.16),-.04,cc);c.restore()
    c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill()
def ire(c,t,p,A):
    k=ease(p);cam=PM.cam(*lerp((-9,54),(-9.6,54.15),k),.62+1.5*k);blit(c,cv2.addWeighted(PM.view(cam),.75,np.full((H,W,4),(58,44,32,255),np.uint8),.25,0));x,y=pt(cam,-10.05,54.1)
    for i in range(3):
        u=(t*.6+i/3)%1;c.arc(x,y,20+u*190,0,7);c.set_source_rgba(*RED,1-u);c.set_line_width(7);c.stroke()
    c.arc(x,y,17,0,7);shape(c,RED,6);clab(c,'IRELAND',*pt(cam,-7.7,53.2),46,.9,'35485a',14);clab(c,'ATLANTIC',*pt(cam,-12.6,53.4),46,.6,'35485a',14);box(c,'BLACKSOD',x+50,y-40,56,RED,seg(t,3,3.5))
# ---- section 4
def maureen(c,t,p,A): zoom(c,1+.05*p);close(c,'maureen',t,('6b4a36','241a16'),1240,560,1.7,.3,look=-.2,brow=-1,mouth=1);c.identity_matrix();op.tag(c,'MAUREEN FLAVIN','3 JUNE 1944, HER 21ST BIRTHDAY',110,900,t,.4)
def blacksod(c,t,p,A): zoom(c,1.12-.1*p,1280,600);lighthouse(c,t+2,'dusk');c.identity_matrix();op.tag(c,'BLACKSOD','COUNTY MAYO, IRELAND',110,180,t,.4)
def neutral(c,t,p,A):
    cam=PM.cam(-5.5,53,1.25+.06*p);blit(c,cv2.addWeighted(PM.view(cam),.7,np.full((H,W,4),(58,44,32,255),np.uint8),.3,0));a,b=pt(cam,-10.05,54.1),pt(cam,-.3,51.6);arrow(c,curve(a,b,((a[0]+b[0])/2,a[1]-160),seg(t,2,4.2)),RED,11,[4,26]);clab(c,'IRELAND',*pt(cam,-7.7,52.9),46);clab(c,'BRITAIN',*pt(cam,-1.8,53),46)
    for q,n in((a,'BLACKSOD'),(b,'LONDON')):c.new_path();c.arc(*q,15,0,7);shape(c,RED,6)
    text(c,'BLACKSOD',a[0]-20,a[1]-40,40,hx('f0e2bd'),al='c',sp=5);text(c,'LONDON',b[0]+40,b[1]+56,40,hx('f0e2bd'),al='c',sp=5);stamp(c,'NEUTRAL',*[v-q for v,q in zip(pt(cam,-7.9,53.6),(0,0))],56,hx('2f7a4f'),cl((t-.7)/.16),-.06,hx('efe5cb'))
def baro(c,t,p,A,again=0):
    wall(c,'33261c','2a1f17');zoom(c,1.02+.08*p,1180,540);barometer(c,1200,540,400,(.52-.40*seg(t,1.6,4.2)) if not again else .12,t);c.identity_matrix()
    if not again:op.clock(c,390,500,200,t,(1,0))
def clock1(c,x,y,r): pass
def send(c,t,p,A):
    desk(c);zoom(c,1+.05*p);paper(c,960,540,1060,760,-.03);text(c,'WEATHER REPORT',0,-240,84,INK,'Special Elite',al='c',sp=5);c.move_to(-440,-195);c.line_to(440,-195);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for i,(a,b) in enumerate((('STATION','BLACKSOD'),('TIME','1 AM, 3 JUNE'),('WIND','FORCE 6'),('PRESSURE','FALLING FAST'))):
        y=-90+i*105;text(c,a,-430,y,52,hx('6a5d48'));text(c,b,-90,y,60,RED if i==3 else INK,'Special Elite',n=int((t-.3-i*.6)*22))
    c.identity_matrix()
def ring(c,t,p,A): wall(c,'33261c','2a1f17');zoom(c,1+.12*p,960,560);c.rectangle(-60,800,2100,400);shape(c,hx('51371f'),9);phone(c,960,670,1.6,1 if t>.15 else 0,t);c.identity_matrix()
def call(c,t,p,A):
    n=A('pc1') if 'pc1' in CUR else A('pc2')
    for i,(kd,bg) in enumerate((('operator','31506b'),('maureen','6b4a36'))):
        c.save();c.rectangle(i*W/2,0,W/2,H);c.clip();c.translate(i*W/2+W/4,0);rad(c,0,460,900,hx(bg),lerp(hx(bg),INK,.65));c.paint();talk=.9*abs(math.sin(t*11)) if (i==0 and t>n) else 0;char(c,kd,0,430,1.5,look=(.6,-.6)[i],brow=(1,4)[i],mouth=(talk,-.3)[i],blink=1 if (t+i)%2.7<.12 else 0)
        if i:handset(c,-165,395,1.25,.12)
        c.restore()
    c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill();c.rectangle(0,850,W,230);c.set_source_rgba(.03,.05,.08,.86*seg(t,n-.2,n+.1));c.fill()
    if t>n:text(c,'PLEASE CHECK.',500,985,96,CREAM,'Special Elite',al='c');
    if t>n+.95:text(c,'PLEASE REPEAT.',1420,985,96,AMB,'Special Elite',al='c')
def check(c,t,p,A): baro(c,t,p,A,1);stamp(c,'SAME NUMBERS',440,560,88,CREAM,cl((t-1.2)/.16),-.05,NA)
def mistake(c,t,p,A): zoom(c,1.05+.1*p,1000,480);close(c,'maureen',t,('4a3a36','17120f'),960,560,1.9,.16,look=.2*math.sin(t*3),brow=5,mouth=-1)
def hasnt(c,t,p,A):
    cam=PM.cam(-13,54.5,.8);chart(c,t,cam,[(-30+13*ease(p),53+3*ease(p),52,290,230)],1,.72);x,y=pt(cam,-10.05,54.1);glow(c,x,y,120,AMB,.9);c.arc(x,y,17,0,7);shape(c,AMB,6);box(c,'BLACKSOD',x+45,y+6,50,hx('2b4152'),1);q=pt(cam,-30+13*ease(p),53+3*ease(p));text(c,'L',q[0],q[1]+44,130,RED,al='c')
def nobody(c,t,p,A):
    zoom(c,1+.08*p,1280,650);lighthouse(c,t+9,'night');c.identity_matrix();k=seg(t,A('years')-.1,A('years')+.3)
    if k>0:c.set_source_rgba(0,0,0,.35*k);c.paint();y=1944+min(10,int(max(0,t-A('years'))*5));text(c,str(y)+('+' if y==1954 else ''),520,600,230,CREAM,'Special Elite',a=k,al='c')
# ---- section 5
def room(c,t,p,A): zoom(c,1.12-.08*p,960,480);office(c,t,0);c.identity_matrix();op.tag(c,'4 JUNE, 4:15 AM','BACK IN SOUTHWICK HOUSE',110,960,t,.5)
def calm(c,t,p,A): wall(c);zoom(c,1+.07*p);window(c,t,0);c.identity_matrix()
def coming(c,t,p,A): zoom(c,1.25+.08*p,660,430);office(c,t,0,stg=dict(mouth=.8*abs(math.sin(t*9)) if t<3.4 else -.2),ike=dict(brow=4));c.identity_matrix()
def chair(c,t,p,A): zoom(c,1+.12*ease(p),960,480);close(c,'ike',t,('4a4632','191811'),960,560,1.85,.22,look=.15,brow=3,mouth=-.6)
def perfect(c,t,p,A): wall(c);zoom(c,1.05+.05*p);window(c,t,0,520,30,880,820);back(c,960,690,1.7,OLV,hx('b99a72'));c.identity_matrix()
def stops(c,t,p,A):
    if t<1.15:zoom(c,1.15,960,480);close(c,'ike',t+.5,('4a4632','191811'),960,560,1.85,.22,brow=6,mouth=-.8)
    else:
        cam=DM.cam(-1.35,50.35,1.0+.03*t);blit(c,cv2.convertScaleAbs(DM.view(cam),alpha=.6));ships(c,DM,cam,.2,17,RED,0);stamp(c,'POSTPONED 24 HOURS',960,540,130,CREAM,cl((t-1.3)/.16),-.05,NA)
def pause(c,t,p,A):
    cam=DM.cam(-1.6,50.35,1.05);blit(c,DM.view(cam));u=.2+.03*seg(t,0,1)-.14*seg(t,1.2,3.4);ships(c,DM,cam,u,17,AMB if t<1.2 else lerp(AMB,CREAM,.4),0 if t>.9 else 1)
U2=[(random.Random(i).gauss(0,.1),random.Random(i+99).gauss(0,.055)) for i in range(42)]
def fleet(c,cam,lo,la,col,s=15):
    for dx,dy in U2:
        x,y=pt(cam,lo+dx,la+dy,DM);c.save();c.translate(x,y);glow(c,0,0,s*2.2,col,.5);c.rotate(1.25);c.scale(s/10,s/10);g=C.LinearGradient(-8,0,-46,0);g.add_color_stop_rgba(0,.85,.95,1,.5);g.add_color_stop_rgba(1,.85,.95,1,0);c.set_source(g);poly(c,[(-6,-2),(-46,-9),(-46,9),(-6,2)]);c.fill();c.move_to(13,0);c.curve_to(5,-5,-4,-5,-10,-4);c.line_to(-10,4);c.curve_to(-4,5,5,5,13,0);c.set_source_rgb(*col);c.fill();c.restore()
def convoy(c,t,p,A):
    cam=DM.cam(-1.35,50.15,1.1+.1*p);blit(c,DM.view(cam));ships(c,DM,cam,.04,15,lerp(CREAM,hx('0b1d2e'),.45),0,.8);lo,la=-1.5+.16*p,50.42-.2*p;fleet(c,cam,lo,la,AMB);x,y=pt(cam,lo,la,DM)
    c.arc(x,y,190,0,7);c.set_source_rgba(*RED,seg(t,.5,.9));c.set_line_width(8);c.set_dash([24,16],-t*40);c.stroke();c.set_dash([]);box(c,'138 SHIPS',x+230,y-20,76,RED,seg(t,1.1,1.6));clab(c,'FRANCE',*pt(cam,-.9,49.0,DM),60,.8,'efe5cb',16);clab(c,'ENGLAND',*pt(cam,-1.7,50.95,DM),60,.8,'efe5cb',16)
def seasky(c,t,mood,amp=20,y=560,sp=1.4):
    grad(c,0,620,*{'dull':('5c7384','b8b7a6'),'storm':('151e27','4c5c66'),'dawn':('41597e','e79a6a'),'dusk':('24365a','e08a5c')}[mood]);c.paint();clouds(c,200,t*(1.5 if mood!='storm' else 4),hx({'dull':'7d8f9a','storm':'26323c','dawn':'b97f74','dusk':'8c5a63'}[mood]),.92,11,1.5,9)
SEA={'dull':('3f5b6b','5f8290'),'storm':('1f3240','3f5c6a'),'dawn':('35597a','7d8f97'),'dusk':('243c5c','6d6473')}
def alone(c,t,p,A):
    seasky(c,t,'dull');zoom(c,1+.05*p);sea(c,560,t,SEA['dull'],10,1.2,2,200)
    for i,(x,s) in enumerate(((1480,.5),(1230,.6),(900,.72),(520,.85),(120,1))):lcraft(c,x+30*t,610+i*36+8*math.sin(t*1.7+i),s,.05*math.sin(t*1.5+i))
    sea(c,770,t,SEA['dull'],18,1.3,4);c.identity_matrix()
def race(c,t,p,A):
    seasky(c,t,'dull');sea(c,560,t,SEA['dull'],10,2,2,200)
    for x0,y,s in((-260,650,.85),(-760,735,1.15)):
        x=x0+t*330;warship(c,x,y+9*math.sin(t*2.3+x0),s,-.03+.02*math.sin(t*2.1));c.set_source_rgba(1,1,1,.75)
        for j in range(7):c.arc(x+(225-j*9)*s,y+(22-j*3)*s+6*math.sin(t*9+j),(22-j*2)*s,0,7);c.fill()
    biplane(c,-120+t*430,250+14*math.sin(t*2),1.1,t);sea(c,790,t,SEA['dull'],18,2.2,4)
def night(c,t,p,A): wall(c,'172229','111a20');zoom(c,1+.07*p);window(c,t,1,ts=(.7,3.1));bolt(c,t,(.7,3.1));c.identity_matrix()
def right(c,t,p,A): zoom(c,1.02+.06*p);close(c,'stagg',t,('23323d','0c1318'),960,560,1.8,.1,look=0,brow=-1,mouth=-.5);c.identity_matrix();rain(c,t,90,.16);bolt(c,t,(.1,))
def bigger(c,t,p,A):
    desk(c);a=A('after');k=seg(t,0,3);zoom(c,1.3+.2*k,900,430);calendar(c,t,{d:1 for d in range(1,31) if d not in(5,6,7)}|{5:cl((t-.5)/.35)});c.identity_matrix()
    if t>a:text(c,'6 JUNE?',1300,860,170*max(.01,pop(t,a+1.2)),RED,'Special Elite',al='c') if 0 else stamp(c,'6 JUNE?',1290,860,140,CREAM,cl((t-a-1.5)/.16),-.05,NA)
# ---- section 6
def ship(c,t,p,A):
    seasky(c,t,'storm');zoom(c,1+.1*p,960,600);sea(c,560,t,SEA['storm'],22,1.6,3,300);y=690+34*math.sin(t*1.25);warship(c,960,y,1.05,.09*math.sin(t*1.25+1));k=t-3.6
    if k>0:
        for i in range(4):
            u=(k*.7+i/4)%1;c.arc(958,y-225,30+u*420,-2.5,-.65);c.set_source_rgba(*AMB,(1-u));c.set_line_width(9);c.stroke()
    sea(c,790,t,SEA['storm'],36,1.8,4);c.identity_matrix();rain(c,t,80,.2);op.tag(c,'WEATHER SHIP','600 MILES WEST OF IRELAND',110,180,t,.9)
def up(c,t,p,A): wall(c,'22323a','1a262d');zoom(c,1.05+.08*p);barometer(c,960,560,430,.14+.14*seg(t,.4,1.5),t);c.identity_matrix()
def gap(c,t,p,A):
    k=seg(t,A('cover'),A('cover')+1.8);sh=13*k;cam=PM.cam(-12,54.5,.66);L=[(-8+sh,60+.5*k,46,270,240),(-39+sh,55,46,250,240)];chart(c,t,cam,L,1,1,high=(-23+sh,50,10*seg(t,2,3.4),330))
    for lo,la in((-8+sh,60+.5*k),(-38+sh,55)):x,y=pt(cam,lo,la);text(c,'L',x,y+40,120,RED,al='c') if x>40 else None
    g=seg(t,A('gap')+3.5,A('gap')+4.1);x,y=pt(cam,-22.5+sh,53);c.save();c.translate(x,y);c.rotate(.12);c.scale(1,1.9);glow(c,0,0,230,(.35,.75,.5),.75*g);c.restore();box(c,'THE GAP',x-125,y-20,78,hx('2f7a4f'),g)
    q=pt(cam,-.7,49.4);c.new_path();c.arc(*q,14,0,7);shape(c,RED,5);text(c,'NORMANDY',q[0]+30,q[1]+14,40,hx('9d2a22'),sp=4);stamp(c,'6 JUNE',1640,900,110,CREAM,cl((t-A('cover')-1.5)/.16),-.05,NA)
def goback(c,t,p,A): zoom(c,1.05+.08*p,900,480);office(c,t,1,stg=dict(mouth=.8*abs(math.sin(t*9))),ike=dict(brow=3),ts=(1.2,));c.identity_matrix();op.tag(c,'4 JUNE, NIGHT','THE STORM HAS ARRIVED',110,960,t,.3)
def enough(c,t,p,A): close(c,'ike',t,('4a4632','191811'),960,560,1.8,.2,look=-.5,brow=4,mouth=-.3);rain(c,t,60,.08)
def goes(c,t,p,A):
    w=A('waits')
    c.rectangle(0,0,W/2,H);grad(c,0,H,'2f6b4a','12261c');c.fill();c.rectangle(W/2,0,W/2,H);grad(c,0,H,'7a2f2a','2a100e');c.fill()
    for i,(h,L,s) in enumerate((('GO',['THE GAP CLOSES','THE ARMY IS LOST'],.6),('WAIT',['NO TIDE','NO MOON','THE SECRET GETS OUT'],w+.7))):
        x=W/4+i*W/2;a=1 if i==0 else seg(t,w-.2,w+.2);text(c,h,x,330,210,CREAM,'Special Elite',a=a,al='c')
        for j,q in enumerate(L):
            k=pop(t,(s+j*1.6) if i==0 else (w+1.3+j*.85))
            if k>0:c.save();c.translate(x,520+j*140);c.scale(k,k);c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(76);ww=sum(c.text_extents(z)[4]+5 for z in q);rrect(c,-ww/2-36,-72,ww+72,104,10);shape(c,hx('efe5cb'),7);text(c,q,0,8,76,INK,sp=5,al='c');c.restore()
    c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill()
    if t<w-.2:c.rectangle(W/2+6,0,W/2,H);c.set_source_rgba(0,0,0,.6);c.fill()
def dawn(c,t,p,A):
    if t<2.5:wall(c,'172229','111a20');zoom(c,1.06);window(c,t+5,1,1010,60,760,800,ts=(5.6,));op.clock(c,480,470,270,t+4);c.identity_matrix();bolt(c,t,(.6,))
    else:zoom(c,1+.14*seg(t,2.5,5.6),960,470);close(c,'ike',t,('3a3a30','11110d'),960,560,1.85,.2,look=0,brow=5 if t<4.4 else 0,mouth=-.5)
def ok(c,t,p,A):
    if t<.75:zoom(c,1.18,960,470);close(c,'ike',t+1,('3a3a30','11110d'),960,560,1.85,.2,brow=0,mouth=.6)
    else:
        u=t-.75;cam=DM.cam(*lerp((-1.35,50.35),(-1.2,50.05),ease(u/3)),1.0);blit(c,cv2.convertScaleAbs(DM.view(cam),alpha=.65+.35*cl(u*3)));ships(c,DM,cam,.12+.14*ease(u/3.2),18,AMB);c.set_source_rgba(1,.8,.4,.6*(1-cl(u/.3)));c.paint()
def note(c,t,p,A):
    desk(c);zoom(c,1+.1*p,960,600);c.save();paper(c,960,560,1080,800,-.025,'f3ecd8');r=random.Random(2)
    for i in range(5):
        y=-270+i*74;k=cl((t-.5-i*.75)/.75);L=r.uniform(760,860)
        if k>0:
            c.move_to(-430,y);x=0
            while x<L*k:c.line_to(-430+x,y+11*math.sin(x/9.5)*math.sin(x/37+i)+5*math.sin(x/4.3));x+=3
            c.set_source_rgba(*hx('27345c'),.55);c.set_line_width(4);c.stroke()
    b=A('blame');text(c,'If any blame or fault attaches to',-450,130,50,hx('27345c'),HA,n=int((t-b)*24));text(c,'the attempt it is mine alone.',-450,222,50,hx('27345c'),HA,n=int((t-b)*24)-33);j=A('july');text(c,'July 5',230,320,70,hx('27345c'),HA,a=seg(t,b+2.4,b+2.8))
    q=seg(t,j+.5,j+1)
    if q>0:c.save();c.translate(325,300);c.scale(175,66);c.new_path();c.arc(0,0,1,-1,-1+6.5*q);c.restore();c.set_source_rgb(*RED);c.set_line_width(9);c.stroke();
    if t>j+2.3:text(c,'JUNE!',330,235-170,10,RED) if 0 else text(c,'(it was June)',-80,330,54,RED,HA,al='c',a=seg(t,j+2.3,j+2.7))
    c.restore();c.identity_matrix()
# ---- section 7
def bunker(c,t,p,A,mood='storm'):
    seasky(c,t,'storm' if mood=='storm' else 'dull');sea(c,500,t,SEA['storm'],14,1.5,6);rain(c,t,110,.25) if mood=='storm' else None
    c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(-100,-100,W+200,H+200);rrect(c,150,250,W-300,420,20);c.set_source_rgb(*hx('2b2f31'));c.fill();rrect(c,150,250,W-300,420,20);c.set_source_rgb(*hx('14171a'));c.set_line_width(22);c.stroke();c.restore()
    c.set_source_rgba(1,1,1,.04);[c.rectangle(0,y,W,5) for y in(110,215,720,850,980)];c.fill()
    for x,l in((620,.4),(1300,-.3)):
        c.save();c.translate(x,760+3*math.sin(t+x));c.move_to(-260,400);c.curve_to(-250,140,-170,90,-60,70);c.line_to(60,70);c.curve_to(170,90,250,140,260,400);c.close_path();shape(c,hx('4c554b'),9);rrect(c,-40,10,80,80,10);shape(c,hx('a57f60'),7);c.move_to(-128,30);c.curve_to(-128,-50,-100,-180,0,-184);c.curve_to(100,-180,128,-50,128,30);c.curve_to(60,6,-60,6,-128,30);c.close_path();shape(c,hx('59635a'),9);c.restore()
def germ(c,t,p,A): zoom(c,1+.06*p,960,460);bunker(c,t,p,A);c.identity_matrix();op.tag(c,'NORTHERN FRANCE','THE GERMAN SIDE',110,960,t,.4)
def opp(c,t,p,A):
    close(c,'ger',t,('4a554e','161b18'),1300,580,1.75,.14,look=-.6,brow=-2,mouth=.7);a=A('opp')+2.7;k=pop(t,a)
    if k>0:c.save();c.translate(540,430);c.scale(k,k);rrect(c,-400,-150,800,270,40);shape(c,hx('efe5cb'),9);poly(c,[(330,60),(520,130),(360,-20)]);c.set_source_rgb(*hx('efe5cb'));c.fill();c.move_to(400,-5);c.line_to(520,130);c.line_to(345,118);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();text(c,'Nobody sails',0,-35,92,INK,'Special Elite',al='c');text(c,'in this.',0,65,92,INK,'Special Elite',al='c');c.restore()
def car(c,x,y,s,t,col='59635a'):
    c.save();c.translate(x,y+3*math.sin(t*13));c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.rectangle(-250,-92,30,74);shape(c,hx('3c443d'),7);c.arc(-250,-40,40,0,7);shape(c,hx('1d2125'),8)
    c.move_to(-222,0);c.line_to(-222,-96);c.curve_to(-220,-196,-196,-204,-170,-206);c.line_to(36,-206);c.line_to(60,-112);c.line_to(206,-100);c.line_to(214,-4);c.line_to(214,0);c.close_path();shape(c,hx(col),9)
    for q,w in((-178,84),(-78,92)):rrect(c,q,-186,w,66,6);shape(c,hx('bcd0d6'),6)
    c.move_to(-86,-110);c.line_to(-86,-14);c.move_to(24,-110);c.line_to(24,-14);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    for i in range(6):c.move_to(88+i*18,-84);c.line_to(88+i*18,-46)
    c.stroke();c.rectangle(202,-110,18,96);shape(c,hx('a9b0a6'),6)
    for q in(-140,150):
        c.move_to(q-86,-2);c.curve_to(q-70,-92,q+56,-92,q+84,-6);c.line_to(q+60,-2);c.curve_to(q+40,-56,q-40,-56,q-56,-2);c.close_path();shape(c,hx('434c44'),7)
        c.arc(q,8,48,0,7);shape(c,hx('1d2125'),8);c.arc(q,8,24,0,7);shape(c,hx('8d969a'),5)
        for j in range(4):c.move_to(q,8);c.line_to(q+22*math.cos(t*14+j*1.57),8+22*math.sin(t*14+j*1.57))
        c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    c.rectangle(-60,-6,130,14);shape(c,hx('434c44'),6);c.arc(214,-92,19,0,7);shape(c,hx('ffe9a8'),6);c.restore()
def war(c,t,p,A):
    grad(c,0,760,'6c7f88','c2bda6');c.paint();clouds(c,210,t,hx('8b9aa1'),.9,3,1.4,8)
    for k,(col,h,v) in enumerate((('6d7f6a',150,40),('566a53',100,120))):
        c.move_to(-50,H)
        for x in range(-50,W+90,30):c.line_to(x,720-h*.6-h*.5*math.sin((x+t*v)/(260-k*70)+k*2))
        c.line_to(W+80,H);c.close_path();c.set_source_rgb(*hx(col));c.fill()
    for i in range(7):x=(i*340-t*420)%2400-200;c.rectangle(x-10,560,20,180);c.set_source_rgb(*hx('3d3226'));c.fill();c.arc(x,540,88,0,7);shape(c,hx('42573f'),8)
    c.rectangle(0,730,W,400);c.set_source_rgb(*hx('8d8268'));c.fill();c.set_source_rgb(*hx('6f664f'));[c.rectangle((i*300-t*760)%2300-200,890,160,14) for i in range(8)];c.fill()
    for i in range(3):car(c,480+i*560+40*math.sin(t+i),830,1,t+i)
def rommel(c,t,p,A):
    g=A('rommel')+4.0
    if t<g:close(c,'rommel',t,('5b5a44','1b1b14'),1280,580,1.75,.16,look=-.3,brow=2,mouth=-.2);op.tag(c,'ERWIN ROMMEL','COMMANDER, ARMY GROUP B',110,900,t,.4)
    else:
        k=ease((t-g)/2.2);cam=PM.cam(5.5,49.3,1.5);blit(c,PM.view(cam));a,b=pt(cam,1.6,49.1),pt(cam,9.9,48.4);q=curve(a,b,((a[0]+b[0])/2,a[1]-150),k);arrow(c,q,hx('59635a'),12,[4,28]);clab(c,'FRANCE',*pt(cam,3,47.4),60);clab(c,'GERMANY',*pt(cam,10,50.6),60);c.new_path();c.arc(*a,15,0,7);shape(c,RED,6);c.new_path();c.arc(*b,15,0,7);shape(c,hx('2f7a4f'),6);text(c,'HOME',b[0],b[1]+80,60,hx('2f7a4f'),'Special Elite',al='c');x,y=q[-1];car(c,x,y-26,.5,t)
def shoes(c,t,p,A):
    desk(c);zoom(c,1+.1*p,960,600);c.save();c.translate(960,640);k=seg(t,1.5,2.2);c.rectangle(-330,-120,660,330);shape(c,hx('d8c6a6'),9);c.rectangle(-330,-120,660,60);c.set_source_rgba(0,0,0,.12);c.fill()
    c.save();c.rectangle(-600,-700,1200,580);c.clip()
    for d in(-1,1):
        c.save();c.translate(d*135,-20-285*ease((k-.2)/.8));c.scale(d*1.25,1.25);c.move_to(-100,60);c.curve_to(-60,50,-20,20,10,-30);c.curve_to(40,-66,90,-60,96,-20);c.line_to(104,66);c.line_to(84,66);c.line_to(76,16);c.curve_to(30,50,0,66,-40,70);c.curve_to(-70,74,-104,76,-100,60);c.close_path();shape(c,hx('a8322a'),8);c.restore()
    c.restore();c.translate(-520*k,-165-230*k);c.rotate(-.5*k);c.rectangle(-350,-50,700,96);shape(c,hx('e6d7ba'),9);c.rectangle(-36,-50,72,96);shape(c,RED,7)
    for d in(-1,1):c.move_to(0,-52);c.curve_to(d*70,-160,d*190,-130,d*130,-70);c.curve_to(d*90,-40,d*30,-50,0,-52);c.close_path();shape(c,RED,8)
    c.restore();c.identity_matrix()
def bday(c,t,p,A):
    desk(c);k=seg(t,0,2.4);zoom(c,1.15+.5*k,860,430);calendar(c,t,{},{6:seg(t,.9,1.4)});c.identity_matrix();
# ---- section 8
def invade(c,t,p,A,sick=0):
    seasky(c,t,'storm' if sick else 'dull');zoom(c,1+.06*p);sea(c,540,t,SEA['storm'],20,1.7,3,280)
    if not sick:
        for i,(x,y,s) in enumerate(((1700,560,.35),(1300,575,.42),(300,590,.5))):warship(c,x-12*t,y+6*math.sin(t+i),s,0,'33414d',1)
        for i,(x,y,s) in enumerate(((1380,650,.6),(860,690,.75),(240,730,.95))):lcraft(c,x+46*t,y+22*math.sin(t*1.9+i*2),s,.1*math.sin(t*1.9+i*2+1))
    else:
        y=700+46*math.sin(t*2);lcraft(c,930,y,2.0,.15*math.sin(t*2+1),sick=True);k=(t*1.1)%1
        c.set_source_rgba(.9,.96,1,.75*(1-k))
        for j in range(14):q_=random.Random(j);a=-2.5+j*.16+q_.uniform(-.2,.2);v_=q_.uniform(.5,1.3);c.arc(1260+math.cos(a)*300*k*v_,y-50+math.sin(a)*330*k*v_+240*k*k,q_.uniform(7,22)*(1-k*.6),0,7);c.fill()
    sea(c,800,t,SEA['storm'],38,2,4);c.identity_matrix();rain(c,t,60,.15)
def sick(c,t,p,A): invade(c,t,p,A,1)
def para(c,t,p,A): moon(c,t,p,A,1)
def cloudf(c,t,p,A):
    beach(c,t,.35,'grey',amp=16,sun=False);k=seg(t,.3,2.2);c.save();g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgba(0,1,.95,.75,.75*k);g.add_color_stop_rgba(.73,1,.95,.75,0)
    for x in(700,980,1260):c.set_source(g);poly(c,[(x-40,0),(x+50,0),(x+230,800),(x-210,800)]);c.fill()
    c.restore();clouds(c,60,t,hx('6a777e'),.95*(1-.35*k),4,1.7,9)
def ashore(c,t,p,A):
    cam=DM.cam(-.75,49.42,1.7+.15*p);blit(c,DM.view(cam));ships(c,DM,cam,.93,20,AMB,0)
    for i,b in enumerate(BEACH):
        x,y=pt(cam,b[0],b[1]-.03,DM);k=seg(t,.3+i*.18,1.4+i*.18)
        if k>0:arrow(c,[(x,y+q*8) for q in range(int(16*k)+1)],CREAM,17)
    clab(c,'NORMANDY',*pt(cam,-.6,49.02,DM),70,.85,'efe5cb',18)
def gotright(c,t,p,A):
    cam=PM.cam(-1.0,57.7,.6);chart(c,t,cam,[(-3,60.3,50,330,250)]);L0,LF=pt(cam,-3,60.3),pt(cam,7.5,63.4);arrow(c,[lerp(L0,LF,.16+.84*i/40) for i in range(41)],hx('1f3a52'),13,[2,27]);text(c,'L',L0[0],L0[1]+34,104,RED,al='c');stamp(c,'SPOT ON',960,560,230,CREAM,cl((t-.6)/.16),-.07,hx('2f7a4f'))
def didhe(c,t,p,A): zoom(c,1.05+.08*p,960,470);close(c,'stagg',t+1,('23323d','0c1318'),960,560,1.85,.08,look=-.7 if t>.5 else 0,brow=4,mouth=-.7)
# ---- section 9
def pers(c,t,p,A):
    desk(c);zoom(c,1+.06*p);r=random.Random(9)
    for i in range(7):
        k=ease(cl((t-i*.3)/.4));sheet(c,i,lerp((2300,),(380+r.uniform(0,900),),k)[0],330+r.uniform(0,420),560,r.uniform(-.2,.2),'4 JUNE 1944')
    c.identity_matrix();c.rectangle(0,820,W,260);c.set_source_rgba(.04,.06,.09,.82*seg(t,1.2,1.6));c.fill();op.tag(c,'ANDERS PERSSON','METEOROLOGIST, SWEDEN. PAPER PUBLISHED IN 2020',110,950,t,1.4)
CH9=PM.cam(0,57.3,.64)
def strange(c,t,p,A):
    def base(cc):chart(cc,3,CH9,[(-3,60.3,52,330,250)])
    base(c);c.set_source_rgba(0,0,0,.35);c.paint();x,y=lerp((600,),(1000,),ease(p))[0],620-160*ease(p);c.save();c.arc(x,y,230,0,7);c.clip();c.translate(x,y);c.scale(1.7,1.7);c.translate(-x,-y);base(c);c.restore();c.new_path();c.arc(x,y,236,0,7);c.set_source_rgb(*hx('8a6a35'));c.set_line_width(26);c.stroke();c.save();c.translate(x,y);c.rotate(.8);rrect(c,245,-24,260,48,20);shape(c,hx('51371f'),8);c.restore()
def track(c,t,p,A):
    cam=CH9;L0,LF,LA=pt(cam,-3,60.3),pt(cam,8,63.6),pt(cam,6,56.2);ctl=pt(cam,3.5,59.6);T1=A('turn') if 'turn' in M else 0;fcast=seg(t,A('fc')+1.6,A('fc')+3.9);sl=seg(t,A('slide')+.2,A('slide')+1.4);nh=t>A('nothap');mv=seg(t,T1+.3,T1+2.6);nv=seg(t,A('never')+.3,A('never')+.9)
    g=fcast*(1-seg(t,A('nothap')-.3,A('nothap')+.3)) if not nh else 0
    if not nh:lo,la=lerp((-3,60.3),(6.5,63.0),fcast)
    else:lo,la=0,0
    if nh:
        b=1-seg(t,A('nothap'),A('nothap')+.3);u=mv;px=[(1-u)**2*a+2*u*(1-u)*m_+u*u*z for a,m_,z in zip((-3,60.3),(3.5,59.6),(6,56.2))];lo,la=px
    hi=(-10,49.5,12*sl*(1-nv),380) if sl*(1-nv)>0 else None
    chart(c,t,cam,[(lo,la,52,330,250)],1,1-.22*mv,high=hi);x,y=pt(cam,lo,la);text(c,'L',x-70*mv,y+34+42*mv,110,RED,al='c');clab(c,'NORWAY',*pt(cam,9.5,60.6),42);clab(c,'ENGLAND',*pt(cam,-1.3,52.3),34)
    q=pt(cam,-.7,49.4);c.new_path();c.arc(*q,14,0,7);shape(c,RED,5);text(c,'LANDINGS',q[0]+30,q[1]+14,40,hx('9d2a22'),sp=4)
    fa=1 if not nh else .45;n=int(40*fcast)
    if n>2:arrow(c,[lerp(L0,LF,.1+.9*i/40) for i in range(n+1)],hx('1f3a52'),13,[2,27],fa);box(c,'THE FORECAST',LF[0]+60,LF[1]-30,50,hx('1f3a52'),seg(t,A('fc')+3.5,A('fc')+3.9))
    ca=sl*(1 if t<A('never') else max(.0,1-.0*nv))
    if ca>0:
        x,y=pt(cam,-11+5*sl,50.2);c.save();c.translate(x,y);c.scale(1.5,1);glow(c,0,0,240,(.35,.75,.5),.7*ca*(1-nv));c.restore()
        if nv<1 or 1:
            c.save();c.translate(x-150,y);box(c,'CALM AIR',0,0,66,lerp(hx('2f7a4f'),hx('6b6f72'),nv),1);c.restore()
            if nv>0:c.move_to(x-185,y+38);c.line_to(x-185+285*nv,y+38-92*nv);c.set_source_rgb(*RED);c.set_line_width(16);c.stroke()
    if mv>0:
        n=max(3,int(50*mv));arrow(c,curve(L0,LA,ctl,mv),RED,17);box(c,'WHAT HAPPENED',LA[0]+90,LA[1]+10,66,RED,seg(t,T1+2.4,T1+2.8))
    if nh:
        k=1-cl((t-A('nothap'))/.2);c.set_source_rgba(1,1,1,.5*k);c.paint()
def wind(c,t,p,A):
    beach(c,t*1.6,.4,'grey',amp=26,sun=False);c.move_to(1500,820);c.line_to(1500,260);c.set_source_rgb(*INK);c.set_line_width(22);c.stroke();c.move_to(1500,820);c.line_to(1500,260);c.set_source_rgb(*hx('8d8268'));c.set_line_width(11);c.stroke()
    n=20;up_=[(1500+i*19,285+(10+i*1.5)*math.sin(t*11-i*.55)) for i in range(n)];lo=[(x,y+150-i*3) for i,(x,y) in enumerate(up_)];poly(c,up_+lo[::-1]);shape(c,RED,8)
    c.set_source_rgba(1,1,1,.4);c.set_line_width(6)
    for i in range(14):y=90+i*70;x=(i*510+t*1500)%2700-500;c.move_to(x,y);c.curve_to(x+120,y-18,x+240,y+18,x+360,y)
    c.stroke()
    for i,(a,b,col) in enumerate((('FORECAST','FORCE 3 TO 4',hx('1f3a52')),('ACTUAL','FORCE 3 TO 5',RED))):box(c,a+': '+b,110,180+i*130,76,col,seg(t,.3+i*1.1,.7+i*1.1))
def lift(c,t,p,A): cloudf(c,t+.2,p,A)
def reason(c,t,p,A): close(c,'stagg',t,('23323d','0c1318'),960,560,1.8,.1,look=.3,brow=5,mouth=0);k=pop(t,.5);text(c,'?',1480,500,330*max(.01,k),AMB,'Special Elite',al='c');text(c,'?',440,620,250*max(.01,pop(t,.8)),AMB,'Special Elite',al='c')
def answer(c,t,p,A):
    desk(c);zoom(c,1+.06*p);paper(c,960,540,1080,800,-.025,'f3ecd8');text(c,'D-DAY FORECAST',0,-240,88,INK,'Special Elite',al='c');c.set_line_cap(C.LINE_CAP_ROUND)
    for i,(s,a) in enumerate((('ANSWER',.5),('WORKING OUT',1.6))):
        y=-40+i*210;text(c,s,-430,y,92,INK,'Special Elite');k=cl((t-a)/.3)
        if k>0:
            if i==0:poly(c,[(290,y-40),(335,y+10),(335+95*k,y+10-120*k)],False);c.set_source_rgb(*hx('2f7a4f'))
            else:c.move_to(290,y-90);c.line_to(290+120*k,y-90+120*k);c.move_to(410,y-90);c.line_to(410-120*k,y-90+120*k);c.set_source_rgb(*RED)
            c.set_line_width(26);c.stroke()
    c.identity_matrix()
def germ2(c,t,p,A): zoom(c,1.1+.06*p,960,460);bunker(c,t+20,p,A);c.identity_matrix()
def codes(c,t,p,A):
    c.set_source_rgb(*hx('1c2420'));c.paint();glow(c,960,480,1100,(.8,.9,.6),.18);paper(c,960,540,1180,820,.015,'d9d6bd');r=random.Random(5);k=cl((t-1.2)/2.4)
    c.save();c.rectangle(-560,-380,1120,760);c.clip()
    for y in range(9):
        for x in range(7):
            s=f'{r.randrange(100000):05d}'
            if (x*9+y)/63<k:s=''.join(random.Random(int(t*20)+x*7+y+i).choice('0123456789') for i in range(5))
            text(c,s,-480+x*160,-290+y*84,50,INK,'Special Elite',a=.85*(1-seg(t,2.2,3.6)),al='c')
    a=seg(t,2.4,3.8)
    if a>0:c.save();c.scale(1120/W,760/H);c.translate(-W/2,-H/2);c.set_source_surface(mini(2));c.paint_with_alpha(a);c.restore()
    c.restore();c.identity_matrix();op.tag(c,"PERSSON'S THEORY",'LIKELY, BUT NOT PROVEN',110,960,t,1.5)
def same(c,t,p,A):
    desk(c);k=ease(t/.5);sheet(c,2,lerp((-600,),(500,),k)[0],520,760,-.02,'THE ALLIES');sheet(c,2,lerp((2500,),(1420,),k)[0],520,760,.02,'THE GERMANS')
def believe(c,t,p,A): zoom(c,1+.05*p);close(c,'ger',t,('4a554e','161b18'),960,580,1.8,.12,look=.5,brow=-3,mouth=-.3)
def diff(c,t,p,A):
    for i,(kd,bg) in enumerate((('ike','4a4632'),('ger','4a554e'))):
        c.save();c.rectangle(i*W/2,0,W/2,H);c.clip();c.translate(i*W/2+W/4,0);rad(c,0,460,900,hx(bg),lerp(hx(bg),INK,.65));c.paint();char(c,kd,0,500,1.65,look=(.7,-.7)[i],brow=2,mouth=-.3,blink=1 if (t+i*.8)%2.6<.12 else 0);c.restore()
    c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill()
def risk(c,t,p,A): zoom(c,1+.25*ease(p),960,470);close(c,'ike',t,('5a5638','15140d'),960,560,1.8,.3,look=0,brow=1,mouth=.1)
# ---- section 10
def last(c,t,p,A): seasky(c,t,'dusk');zoom(c,1+.05*p);sea(c,560,t,SEA['dusk'],9,.8,6)
def rem(c,t,p,A):
    desk(c);k=seg(t,.6,2.4);c.translate(0,-230*k);zoom(c,1.06+.25*k,900,640);calendar(c,t,{},{d:seg(t,2+i*.25,2.4+i*.25) for i,d in enumerate((19,20,21))})
def storm19(c,t,p,A):
    seasky(c,t,'storm');zoom(c,1.04+.04*p);sea(c,520,t,SEA['storm'],42,2.2,3,300);lcraft(c,520,690+70*math.sin(t*1.7),1.2,.28*math.sin(t*1.7+1),men=False);warship(c,1340,670+50*math.sin(t*1.4),.95,.12*math.sin(t*1.4+1));sea(c,790,t,SEA['storm'],66,2.5,4);c.identity_matrix();rain(c,t,200,.4,-.6);bolt(c,t,(.6,3.2,6.0));stamp(c,'19 JUNE',400,190,120,CREAM,cl((t-.5)/.16),-.05,NA);box(c,'ONCE IN 40 YEARS',1150,190,72,RED,seg(t,A('forty')+1.8,A('forty')+2.3))
def harbour(c,t,p,A):
    seasky(c,t,'storm');k=seg(t,2.6,4.6);sea(c,540,t,SEA['storm'],30,2.2,3,280);r=random.Random(3)
    for i in range(9):
        br=k*(1 if i in(2,3,4,6,7) else .25);x=160+i*205;y=690+12*math.sin(t*1.8+i)+br*r.uniform(40,150);c.save();c.translate(x+br*r.uniform(-60,60),y);c.rotate(br*r.uniform(-.7,.7)+.015*math.sin(t*2+i));c.rectangle(-96,-120,192,170);shape(c,hx('7d8587'),8);[(c.move_to(q,-112),c.line_to(q,44)) for q in(-64,-32,0,32,64)];c.set_source_rgba(*INK,.35);c.set_line_width(6);c.stroke();c.rectangle(-104,-136,208,22);shape(c,hx('969d9d'),7);(c.rectangle(-26,-170,52,36),shape(c,hx('6a7274'),6),c.move_to(20,-158),c.line_to(62,-184),c.set_source_rgb(*INK),c.set_line_width(8),c.stroke()) if i%3==1 else None;c.restore()
    sea(c,750,t,SEA['storm'],62,2.6,4);c.set_source_rgba(.92,.97,1,.7)
    for i in range(5):
        u=(t*.7+i*.21)%1;x=(i*431)%1900
        for j in range(8):q_=random.Random(i*9+j);a=-2.6+j*.3+q_.uniform(-.2,.2);v_=q_.uniform(.5,1.2);c.arc(x+math.cos(a)*210*u*v_,760+math.sin(a)*400*u*v_+200*u*u,q_.uniform(6,20)*(1-u),0,7);c.fill()
    rain(c,t,200,.4,-.6);bolt(c,t,(2.5,))
def memo(c,t,p,A):
    desk(c);zoom(c,1+.12*p,960,620);paper(c,960,560,1180,840,-.015,'f3ecd8');text(c,'MEMO TO GENERAL EISENHOWER',0,-300,62,INK,'Special Elite',al='c');c.set_source_rgba(*INK,.5)
    r=random.Random(4);[c.rectangle(-480,-220+i*52,r.uniform(700,950),13) for i in range(5)];c.fill();g=A('gods');k=int((t-g)*15)
    text(c,'I thank the gods of war',-470,170,74,hx('27345c'),HA,n=k);text(c,'we went when we did.',-470,310,74,hx('27345c'),HA,n=int((t-A('went'))*15));c.identity_matrix()
def end(c,t,p,A):
    seasky(c,t+6,'dusk');sea(c,560,t,SEA['dusk'],9,.8,6)
    for i,(x,y,s) in enumerate(((1500,585,.3),(1180,592,.36),(760,600,.42),(380,610,.46))):warship(c,x+9*t,y+3*math.sin(t+i),s)
    sea(c,640,t,SEA['dusk'],12,.8,5)
L=[('land',land),('tide',tide),('high',high),('moon',moon),('cal',cal),('miss',miss),('men',men),('secret',secret),('pick',pick),('decent',decent),('stagg',stagg),('teams',teams),('one',one),('usa',usa),('usago',usago),('brit',brit),('nosat',nosat),('hand',hand),('split',split),('ire',ire),('maureen',maureen),('blacksod',blacksod),('neutral',neutral),('baro',baro),('send',send),('ring',ring),('eng',call),('check',check),('again',ring),('pc2',call),('mistake',mistake),('hasnt',hasnt),('nobody',nobody),('room',room),('calm',calm),('coming',coming),('chair',chair),('perfect',perfect),('stops',stops),('pause',pause),('convoy',convoy),('alone',alone),('race',race),('night',night),('right',right),('bigger',bigger),('ship',ship),('up',up),('gap',gap),('goback',goback),('enough',enough),('goes',goes),('dawn',dawn),('ok',ok),('note',note),('germ',germ),('opp',opp),('war',war),('rommel',rommel),('shoes',shoes),('bday',bday),('invade',invade),('sick',sick),('para',para),('cloud',cloudf),('ashore',ashore),('gotright',gotright),('didhe',didhe),('pers',pers),('strange',strange),('fc',track),('wind',wind),('lift',lift),('reason',reason),('answer',answer),('germ2',germ2),('codes',codes),('same',same),('believe',believe),('diff',diff),('risk',risk),('last',last),('rem',rem),('june19',storm19),('harbour',harbour),('memo',memo)]
ST_=[m(n)-.22 for n,_ in L]+[m('went',1)+.9];L.append(('end',end));SECS=[v-.45 for k,v in CH.items() if k!='open'];CUR=''
def frame(t):
    global CUR
    if t<SECS[0]:
        o=oldt(t);f=[g for a,g in op.SH if o>=a-1e-6][-1];a,s=surf();c=C.Context(s);f(c,o);k=1
        if t<.25:k=.5+2*t
    else:
        i=max(0,int(np.searchsorted(ST_,t,'right'))-1);t0=max(ST_[i],SECS[0]) if i else SECS[0];t1=ST_[i+1] if i+1<len(ST_) else TT;n,f=L[i];CUR=n if n!='eng' else 'pc1';a,s=surf();c=C.Context(s);A=lambda q:(M[q][0]-t0) if q in M else 0
        f(c,t-t0,cl((t-t0)/(t1-t0)),A);k=1
        for z in SECS:
            if z-.45<t<z+.4:k=min(k,abs(t-z-(0))/.4 if t>=z else (z-t)/.45)
        k=min(k,cl((TT-t)/1.2))
    s.flush();im=cv2.multiply(a[:,:,:3].copy(),VIG,scale=1/255);im=cv2.add(im,GR[int(t*12)%5])
    return im if k>=1 else cv2.convertScaleAbs(im,alpha=max(0,k))
if __name__=='__main__':
    if sys.argv[1]=='s':
        o=sys.argv[2];N=[]
        for x in sys.argv[3:]:
            if '+' in x:n,d_=x.split('+');N.append(ST_[[q[0] for q in L].index(n)]+float(d_))
            else:N.append(float(x))
        ims=[cv2.resize(frame(x),(640,360),interpolation=cv2.INTER_AREA) for x in N];
        while len(ims)%3:ims.append(ims[0]*0)
        cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-maxrate','9M','-bufsize','18M','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename('tmp_'+o,o)
