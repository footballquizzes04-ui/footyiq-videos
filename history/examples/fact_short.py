from lib import *
import textwrap
d=json.load(open('job/t.json'));m=d['M'];T=d['T'];PW,PH=1080,1920;GOLD=(1,.78,.2);FT=960/211
def out(c,s,x,y,size,col,lw):
    c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(size);w=c.text_extents(s)[4];c.new_path();c.move_to(x-w/2,y);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke_preserve();c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(size*.02);c.stroke()
WH=hx('f1ead8');WD=hx('b98a52')
def flyer(c,x,y,s,t,rot=0,pilot=True):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);dx,dy=190,-78
    def wing(X,Y,w,q=1,lw=7):poly(c,[(X,Y),(X+w,Y-5),(X+w+dx*q,Y-5+dy*q),(X+dx*q,Y+dy*q)]);shape(c,WH,lw);[(c.move_to(X+dx*q*i/6,Y+dy*q*i/6),c.line_to(X+w+dx*q*i/6,Y-5+dy*q*i/6)) for i in range(1,6)];c.set_source_rgba(*INK,.25);c.set_line_width(3);c.stroke()
    def line(*p,w=7,col=WD):
        poly(c,p,False);c.set_source_rgb(*INK);c.set_line_width(w+7);c.stroke();poly(c,p,False);c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
    # rear rudder and booms
    for q in(.3,.62):line((-60+dx*q,20+dy*q),(-250+dx*.45,-30+dy*.45));line((-60+dx*q,-92+dy*q),(-250+dx*.45,-52+dy*.45))
    for q in(.38,.56):poly(c,[(-268+dx*q,-104+dy*q),(-224+dx*q,-104+dy*q),(-224+dx*q,22+dy*q),(-268+dx*q,22+dy*q)]);shape(c,WH,6)
    # front elevator
    for q in(.3,.62):line((40+dx*q,30+dy*q),(250+dx*q,4+dy*q));line((-70+dx*q,48+dy*q),(90+dx*q,52+dy*q),(250+dx*q,4+dy*q))
    wing(214,18,46,.85,6);wing(214,-18,46,.85,6)
    wing(-70,26,130)
    if pilot:
        line((-54+dx*.45,0+dy*.45),(30+dx*.45,-4+dy*.45),w=24,col=hx('2d3644'));X,Y=52+dx*.45,-14+dy*.45;c.arc(X,Y,19,0,7);shape(c,SK1,6);c.move_to(X-20,Y-6);c.curve_to(X-18,Y-30,X+16,Y-30,X+20,Y-8);c.line_to(X+32,Y-6);c.close_path();shape(c,hx('4d5566'),5)
    for q in(0,.33,.67,1):line((-52+dx*q,22+dy*q),(-52+dx*q,-84+dy*q),w=5);line((44+dx*q,18+dy*q),(44+dx*q,-88+dy*q),w=5)
    for q in(.25,.75):
        c.save();c.translate(-92+dx*q,-30+dy*q);c.scale(9,58*abs(math.sin(t*33+q*3))+8);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.55,.4,.22,.65);c.fill()
    wing(-70,-84,130);c.restore()
def dunes(c,t,x0=0,y=1180):
    g=C.LinearGradient(0,0,0,y);g.add_color_stop_rgb(0,*hx('6fa6c8'));g.add_color_stop_rgb(1,*hx('f3dfb6'));c.set_source(g);c.paint();glow(c,830,420,460,(1,.93,.7),.7);c.arc(830,420,70,0,7);c.set_source_rgb(1,.95,.78);c.fill();clouds(c,330,t*2+9,(1,1,.98),.85,4,1,6)
    c.rectangle(-50,y-70,1200,120);c.set_source_rgb(*hx('4f8ca6'));c.fill();c.set_source_rgba(1,1,1,.4);[c.rectangle((i*263-x0*.2+t*9)%1300-120,y-52+i%4*16,90,5) for i in range(9)];c.fill()
    for k,(col,h,v) in enumerate((('d9bd85',46,.5),('e8d09a',26,1))):
        c.move_to(-60,PH+60)
        for x in range(-60,PW+100,20):c.line_to(x,y+k*70-h*math.sin((x+x0*v)/(230-k*40)+k*2)-h*.4*math.sin((x+x0*v)/83))
        c.line_to(PW+80,PH+60);c.close_path();c.set_source_rgb(*hx(col));c.fill()
    c.set_source_rgb(*hx('8f9a5c'));c.set_line_width(6)
    for i in range(10):
        X=(i*191-x0)%1500-200;Y=y+150+(i*67)%330
        for q in(-18,-7,6,19):c.move_to(X,Y);c.curve_to(X+q*.4,Y-22,X+q,Y-36,X+q*1.7+4*math.sin(t*4+i),Y-52)
        c.stroke()
def jet(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s*FT,s*FT);c.set_line_join(C.LINE_JOIN_ROUND);g=hx('e9edf0');b=hx('c6d0d7')
    poly(c,[(-9,-18),(-105.5,48),(-105.5,56),(-9,24),(9,24),(105.5,56),(105.5,48),(9,-18)]);shape(c,b,2.2)
    for d_ in(-1,1):
        for X,Y in((39,4),(70,25)):rrect(c,d_*X-4,Y-13,8,19,3.5);shape(c,g,1.8)
        poly(c,[(d_*6,86),(d_*36,108),(d_*36,114),(d_*6,105)]);shape(c,b,2)
    c.move_to(0,-116);c.curve_to(9,-110,10.5,-98,10.5,-84);c.line_to(10.5,70);c.curve_to(10,95,4,112,0,117);c.curve_to(-4,112,-10,95,-10.5,70);c.line_to(-10.5,-84);c.curve_to(-10.5,-98,-9,-110,0,-116);c.close_path();shape(c,g,2.2)
    c.move_to(-6,-100);c.curve_to(-3,-105,3,-105,6,-100);c.line_to(5,-95);c.line_to(-5,-95);c.close_path();shape(c,hx('2f3f4d'),1);poly(c,[(-1.6,82),(1.6,82),(1,118),(-1,118)]);shape(c,RED,1.2);c.restore()
def topfly(c,x,y,t):
    c.save();c.translate(x,y);s=FT;c.set_source_rgb(*INK);c.set_line_width(5)
    for q in(-18,18):c.move_to(-12*s,q);c.line_to(13*s,q)
    c.stroke();c.rectangle(12*s,-8*s,3.5*s,16*s);shape(c,WH,4);c.rectangle(-14*s,-3*s,4*s,6*s);shape(c,WH,4);c.rectangle(-3.5*s,-20*s,7*s,40*s);shape(c,WH,6);[(c.move_to(-3.5*s,j*s),c.line_to(3.5*s,j*s)) for j in range(-15,20,5)];c.set_source_rgba(*INK,.3);c.set_line_width(2);c.stroke();c.arc(2,-8,9,0,7);shape(c,SK1,4);c.restore()
def sky(c,t):
    grad(c,0,PH,'2f78ad','7db9d9');c.paint()
    r=random.Random(3)
    for i in range(9):
        x=r.uniform(-100,1150);y=(r.uniform(0,2300)+t*260)%2500-300
        for dx,dy,q in((-70,8,50),(0,-14,72),(74,8,54)):c.arc(x+dx,y+dy,q,0,7);c.set_source_rgba(1,1,1,.28);c.fill()
def compare(c,t,k,labels):
    sky(c,t);jet(c,540,950);y=970;x0=60;L=120*FT;x=x0+L*k
    c.move_to(x0,y);c.line_to(max(x0+1,x),y);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke();c.move_to(x0,y);c.line_to(max(x0+1,x),y);c.set_source_rgb(*RED);c.set_line_width(11);c.set_dash([26,14]);c.stroke();c.set_dash([])
    topfly(c,x,y,t)
    if labels:
        a=seg(t,.3,.7);c.set_source_rgba(*INK,a);c.set_line_width(9);Y=1300;c.move_to(60,Y);c.line_to(1020,Y);[(c.move_to(q,Y-26),c.line_to(q,Y+26)) for q in(60,1020)];c.stroke();box(c,'747: 211 FEET',330,Y+4,74,hx('1f3a52'),a);box(c,'FIRST FLIGHT: 120 FEET',92,715,66,RED,seg(t,1.2,1.6))
def hook(c,t,p,A): compare(c,t,seg(t,.1,3.3)*.999,0);
def day(c,t,p,A):
    k=max(0,t-1.1);dunes(c,t,k*60);x=250+ease(k/3.8)*330;y=1150-150*seg(k,.6,2.6)
    rx=40-k*60;c.rectangle(rx,1238,620,16);shape(c,hx('8a6236'),6);[c.rectangle(rx+20+i*95,1254,14,24) for i in range(7)];c.set_source_rgb(*hx('6d4c28'));c.fill()
    flyer(c,x,y,1.45,t,-.05*seg(k,.4,1.2)+.02*math.sin(t*3));X=880-k*95;c.save();c.translate(X,1235);st=math.sin(t*9)
    for q in(-1,1):c.move_to(0,20);c.line_to(q*34*st,110);c.set_source_rgb(*INK);c.set_line_width(30);c.stroke();c.move_to(0,20);c.line_to(q*34*st,108);c.set_source_rgb(*hx('39414f'));c.set_line_width(18);c.stroke()
    rrect(c,-34,-90,68,120,22);shape(c,hx('39414f'),7);c.move_to(18,-66);c.line_to(64,-20+10*st);c.set_source_rgb(*INK);c.set_line_width(26);c.stroke();c.arc(0,-124,33,0,7);shape(c,SK1,7);c.move_to(-36,-132);c.curve_to(-34,-176,34,-176,36,-132);c.line_to(-60,-128);c.close_path();shape(c,hx('4d5566'),6);c.restore()
    stamp(c,'17 DEC 1903',540,400,112,CREAM,cl((t-.25)/.16),-.05,hx('b5312a'))
def land(c,t,p,A):
    k=min(t,2.1);dunes(c,t,300+k*150);y=1000+170*ease(k/2)+(8*math.sin(t*30) if 1.9<t<2.3 else 0);flyer(c,400,y,1.45,t if t<2.6 else 0,.05*seg(t,0,1.4)-.05*seg(t,1.8,2.1))
    if t>1.9:
        r=random.Random(2);u=cl((t-1.9)/1)
        for i in range(16):c.arc(300+i*26-60*u+r.uniform(-20,20),1270-r.uniform(10,110)*u,r.uniform(12,34)*(.4+u),0,7);c.set_source_rgba(*hx('e8d09a'),.8*(1-u));c.fill()
    n=12*seg(t,0,2.0);c.save();c.translate(540,470);rrect(c,-24,-228,48,40,8);shape(c,hx('c9a14a'),7);c.arc(0,0,190,0,7);shape(c,hx('c9a14a'),9);c.arc(0,0,160,0,7);shape(c,hx('f4ecd6'),7);c.move_to(0,0);c.arc(0,0,142,-math.pi/2,-math.pi/2+n/60*6.283);c.close_path();c.set_source_rgba(*RED,.85);c.fill();text(c,str(int(n+.01)),0,52,150,INK,al='c');text(c,'SECONDS',0,104,38,INK,al='c',sp=4);c.restore()
def feet(c,t,p,A):
    dunes(c,t,615);flyer(c,690,1170,1.0,0,0);c.rectangle(-20,1208,180,14);shape(c,hx('8a6236'),5);k=seg(t,.2,1.2);x=120+600*k;c.set_source_rgb(*INK);c.set_line_width(22);c.move_to(120,1330);c.line_to(x,1330);c.stroke();c.set_source_rgb(*RED);c.set_line_width(12);c.move_to(120,1330);c.line_to(x,1330);c.stroke()
    for q in(120,x):c.rectangle(q-7,1296,14,68);shape(c,RED,5)
    q=pop(t,.9)
    if q>0:c.save();c.translate(540,520);c.scale(max(.01,q),max(.01,q));out(c,'120 FEET',0,60,250,GOLD,34);c.restore()
def wing(c,t,p,A): compare(c,t,seg(t,.9,3.4),1)
def age(c,t,p,A):
    dunes(c,t,200);flyer(c,900-t*45,690-12*math.sin(t*2),.75,t,-.03);u=cl(t/.4)
    person(c,540,1060,2.1,hx('f4c6a0'),hx('6b4226'),hx('7a4f35'),'plain',look=.6,brow=4,mouth=1,blink=1 if 1.9<t<2.02 else 0)
    c.save();c.translate(540,1060);c.scale(2.1,2.1);c.move_to(-106,-116);c.curve_to(-120,-200,120,-200,106,-116);c.line_to(128,-100);c.curve_to(60,-122,-60,-122,-106,-116);c.close_path();shape(c,hx('59616d'),7);c.restore();k=t-A('age')
    stamp(c,'1903: AGE 10',540,400,112,CREAM,cl((t-1.7)/.16),-.04,hx('b5312a'))
def old(c,t,p,A):
    c.set_source_rgb(*hx('241d2b'));c.paint();[c.rectangle(x,0,50,1920) for x in range(0,1100,100)];c.set_source_rgba(1,1,1,.025);c.fill();f=.75+.12*math.sin(t*17)+.06*math.sin(t*41)
    glow(c,540,560,820,(.6,.75,1),.4*f);rrect(c,230,280,620,470,40);shape(c,hx('6b4528'),10);rrect(c,280,320,430,380,50);shape(c,hx('0d131b'),8);c.save();rrect(c,284,324,422,372,48);c.clip();c.set_source_rgb(*hx('0a0e15'));c.paint()
    c.move_to(200,700);c.line_to(200,590);[c.line_to(x,590+10*math.sin(x/31)) for x in range(200,760,12)];c.line_to(760,700);c.close_path();c.set_source_rgb(*hx('a9b0b5'));c.fill();lander(c,520,600,.62);astro(c,370,568,.34,False)
    c.set_source_rgba(1,1,1,.05);[c.rectangle(280,y,440,3) for y in range(320,700,9)];c.fill();c.restore()
    for q in(400,480):c.arc(778,q,24,0,7);shape(c,hx('d9c79a'),6)
    person(c,540,1130,1.9,hx('eebf9c'),hx('d4d2cc'),hx('54705f'),'plain',look=0,brow=4,mouth=.8,blink=1 if 1.2<t<1.32 else 0)
    c.save();c.translate(540,1130);c.scale(1.9,1.9)
    for q in(-1,1):c.arc(q*34,-42,25,0,7);c.set_source_rgba(.7,.85,1,.35*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();c.move_to(q*14,14);c.curve_to(q*26,24,q*30,36,q*28,46);c.set_source_rgba(*INK,.35);c.set_line_width(4);c.stroke()
    c.move_to(-9,-44);c.line_to(9,-44);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();c.restore();stamp(c,'1969: AGE 75',540,190,104,CREAM,cl((t-.35)/.16),-.04,hx('1f3a52'))
def lander(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    for q in(-1,1):c.move_to(q*60,-60);c.line_to(q*128,0);c.move_to(q*40,-30);c.line_to(q*128,0);c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();rrect(c,q*128-26,-6,52,12,5);shape(c,hx('c9a14a'),5)
    poly(c,[(-84,-92),(84,-92),(84,-34),(60,-20),(-60,-20),(-84,-34)]);shape(c,hx('d8a73e'),7);poly(c,[(-62,-94),(-76,-140),(-40,-196),(40,-196),(76,-140),(62,-94)]);shape(c,hx('c8ced3'),7);poly(c,[(-46,-160),(-14,-160),(-22,-132)]);shape(c,INK,3);poly(c,[(46,-160),(14,-160),(22,-132)]);shape(c,INK,3);c.move_to(0,-196);c.line_to(0,-232);c.stroke();c.arc(0,-236,10,0,7);shape(c,hx('c8ced3'),5);c.restore()
def astro(c,x,y,s,hold=True,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);w=hx('eef1f2')
    rrect(c,-130,-40,260,250,40);shape(c,hx('c3cbd0'),9);c.move_to(-118,900);c.line_to(-118,420);c.curve_to(-150,200,-140,70,-70,50);c.line_to(70,50);c.curve_to(140,70,150,200,118,420);c.line_to(118,900);c.close_path();shape(c,w,10);c.move_to(0,430);c.line_to(0,900);c.stroke()
    rrect(c,-62,150,124,84,12);shape(c,hx('b9c2c8'),7);[ (c.arc(q,178,9,0,7),shape(c,k,4)) for q,k in((-34,RED),(0,hx('3d6be0')),(34,hx('d8a73e')))]
    c.arc(0,-50,118,0,7);shape(c,w,10);c.save();c.translate(0,-48);c.scale(92,78);c.arc(0,0,1,0,7);c.restore();c.save();c.clip_preserve();grad(c,-126,30,'ffe08a','c27b1e');c.paint();c.restore();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.move_to(-58,-78);c.curve_to(-40,-104,-10,-112,14,-110);c.set_source_rgba(1,1,1,.8);c.set_line_width(10);c.stroke()
    if hold:
        for q in(-1,1):c.move_to(q*120,130);c.curve_to(q*190,200,q*170,290,q*92,300);c.set_source_rgb(*INK);c.set_line_width(76);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();c.move_to(q*120,130);c.curve_to(q*190,200,q*170,290,q*92,300);c.set_source_rgb(*w);c.set_line_width(58);c.stroke()
    c.restore()
def piece(c,t,p,A):
    c.set_source_rgb(*hx('070b12'));c.paint();r=random.Random(6)
    for i in range(110):c.set_source_rgba(1,1,1,r.uniform(.3,.9));c.arc(r.uniform(0,1080),r.uniform(0,1100),r.uniform(1,3.2),0,7);c.fill()
    glow(c,850,330,260,(.4,.7,1),.5);c.arc(850,330,110,0,7);shape(c,hx('3f86bd'),7);c.save();c.arc(850,330,106,0,7);c.clip();c.set_source_rgb(*hx('5f9a5a'));[(c.arc(850+a,330+b,q,0,7),c.fill()) for a,b,q in((-50,-30,44),(20,40,38),(60,-50,30))];c.set_source_rgba(1,1,1,.6);c.set_line_width(13);c.move_to(740,320);c.curve_to(800,280,880,350,970,300);c.stroke();c.restore()
    c.move_to(-50,1980);c.line_to(-50,1130);[c.line_to(x,1130+26*math.sin(x/170)+8*math.sin(x/47)) for x in range(-50,1150,20)];c.line_to(1150,1980);c.close_path();c.set_source_rgb(*hx('a3a9ad'));c.fill()
    for x,y,q in((130,1290,70),(900,1420,100),(980,1230,44),(300,1620,90)):c.save();c.translate(x,y);c.scale(q,q*.32);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx('868d92'));c.fill()
    lander(c,190,1180,1.0);z=1+.05*p;c.save();zoom(c,z,560,1000);astro(c,570,900,1.35)
    glow(c,570,1290,260,(1,.85,.5),.6);c.translate(570,1290);c.rotate(-.06+.02*math.sin(t*2));c.rectangle(-95,-62,190,124);shape(c,WH,8);[(c.move_to(-95+i*16,-62),c.line_to(-95+i*16,62)) for i in range(1,12)];[(c.move_to(-95,-62+i*16),c.line_to(95,-62+i*16)) for i in range(1,8)];c.set_source_rgba(.5,.4,.25,.3);c.set_line_width(2);c.stroke();c.rotate(.5);rrect(c,-74,-12,148,24,6);shape(c,WD,6);c.restore()
    stamp(c,'1969: THE MOON',500,170,92,CREAM,cl((t-.2)/.16),-.04,hx('1f3a52'))
SHOTS=[('hook',hook),('day',day),('land',land),('feet',feet),('wing',wing),('age',age),('old',old),('piece',piece)]
ST=[max(0,m[n][0]-.15) for n,_ in SHOTS];ST[0]=0
y_,x_=np.mgrid[0:PH,0:PW].astype('f4');q_=((x_-PW/2)/(PW*.8))**2+((y_-PH/2)/(PH*.68))**2;VG=np.repeat((255*np.clip(1.06-.42*q_,.4,1)).astype('u1')[:,:,None],3,2)
CAP=[]
for sec,pc in d['caps']:
    for n,tx in pc:
        for q0,q1 in (('nineteen oh three','1903'),('a hundred and twenty feet','120 feet'),('seven forty-seven','747'),('ten years','10 years'),('seventy-five','75')):tx=tx.replace(q0,q1)
        G=[];cur=[]
        for z in tx.split():
            cur.append(z)
            if len(' '.join(cur))>=14 or z[-1] in '.,?':G.append(' '.join(cur));cur=[]
        if cur:G.append(' '.join(cur)) if len(G)==0 or len(' '.join(cur))>5 else G.__setitem__(-1,G[-1]+' '+' '.join(cur))
        L=[len(g)+4*(g[-1] in '.,')for g in G];a,b=m[n];t=a
        for g,l in zip(G,L):e=t+(b-a)*l/sum(L);CAP.append((t,e,g));t=e
CAP[0]=(0,)+CAP[0][1:];CAP=[(a,(CAP[i+1][0] if i+1<len(CAP) and CAP[i+1][0]-b<.7 else b+.35),g) for i,(a,b,g) in enumerate(CAP)]
REP={'nineteen oh three':'1903','a hundred and twenty':'120'}
def frame(t):
    i=max(j for j,a in enumerate(ST) if t>=a);t0=ST[i];t1=ST[i+1] if i+1<len(ST) else T;n,f=SHOTS[i]
    a=np.zeros((PH,PW,4),np.uint8);s=C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,PW,PH);c=C.Context(s);f(c,t-t0,cl((t-t0)/(t1-t0)),lambda q:m[q][0]-t0);s.flush();a[:,:,:3]=cv2.multiply(a[:,:,:3].copy(),VG,scale=1/255);c=C.Context(s)
    if n=='hook':out(c,'THE FIRST FLIGHT',540,250,138,CREAM,20);out(c,'WAS SHORTER THAN THIS',540,372,108,GOLD,18)
    for a0,b0,g in CAP:
        if a0<=t<b0:
            k=1+.12*(1-cl((t-a0)/.1));L=textwrap.wrap(g.rstrip(',.'),19);c.save();c.translate(540,1500);c.scale(k,k);[out(c,l.upper(),0,(j-(len(L)-1)/2)*118,106,(1,1,1),22) for j,l in enumerate(L)];c.restore();break
    s.flush();return a[:,:,:3]
if __name__=='__main__':
    if sys.argv[1]=='s':
        ims=[cv2.resize(frame(float(z)),(378,672),interpolation=cv2.INTER_AREA) for z in sys.argv[2:]];cv2.imwrite('job/sheet.jpg',np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(np.ascontiguousarray(frame(i/30)).tobytes())
        p.stdin.close();assert p.wait()==0
