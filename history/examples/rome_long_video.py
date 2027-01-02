# How Rome Fed a Million People (and Made a Hill of Trash) - long video, 1920x1080
from lib import *
import op
m=M;T=TT
import lib as _lib
_g0=op.glow;_t0=op.text
def glow(c,*a,**k):c.new_path();_g0(c,*a,**k)
def text(c,*a,**k):
    r=_t0(c,*a,**k);c.new_path();return r
op.glow=_lib.glow=glow;op.text=_lib.text=text
TC=hx('c0683c');TD=hx('8f4a2a');GRS=hx('6f9a4a');STN=hx('d9cdb0');PUR=hx('6b2d5c');TOGA=hx('ece3cc');GOLD=(1,.78,.2);GRN=hx('2f7a4f');NA=hx('b5312a')
sh=lambda f,k:tuple(min(1,v*k) for v in f)
# ---------------- people
RK=dict(
 citizen=dict(skin=SK1,hair=hx('3b2a20'),tunic=hx('9a7b52')),
 citizen2=dict(skin=hx('d9a47c'),hair=hx('221a14'),tunic=hx('7d6a4a'),toga=1),
 woman=dict(skin=hx('f3c6a2'),hair=hx('5b3b24'),tunic=hx('8a5a6a'),woman=1),
 sailor=dict(skin=hx('c98f62'),hair=hx('2a1f16'),tunic=hx('6b7a80')),
 gracchus=dict(skin=SK1,hair=hx('4a3020'),tunic=hx('c9b994'),toga=1,stripe=PUR),
 clodius=dict(skin=hx('edb993'),hair=hx('1f1812'),tunic=hx('c9b994'),toga=1,stripe=PUR),
 caesar=dict(skin=SK1,hair=hx('6b5a48'),tunic=hx('c9b994'),toga=1,stripe=PUR,wreath=1,bald=1),
 augustus=dict(skin=hx('f2c29c'),hair=hx('8a6a3a'),tunic=hx('c9b994'),toga=1,stripe=PUR,wreath=1),
 claudius=dict(skin=hx('f0bd95'),hair=hx('9a8f80'),tunic=hx('c9b994'),toga=1,stripe=PUR,wreath=1),
 tiberius=dict(skin=hx('eab48e'),hair=hx('5a4634'),tunic=hx('c9b994'),toga=1,stripe=PUR,wreath=1),
 germanicus=dict(skin=hx('f2c29c'),hair=hx('3b2a20'),tunic=hx('7a2a24'),cloak=hx('a8322a')),
 vesp=dict(skin=hx('e3a57c'),hair=hx('8b8378'),tunic=hx('7a2a24'),cloak=hx('a8322a'),bald=1),
 aurelian=dict(skin=hx('e3a57c'),hair=hx('2a2018'),tunic=hx('7a2a24'),cloak=hx('6b2d5c'),wreath=1,beard=hx('2a2018')),
 constantine=dict(skin=hx('f0bd95'),hair=hx('4a3020'),tunic=hx('6b2d5c'),cloak=hx('d8b25a'),wreath=1),
 juvenal=dict(skin=hx('eab48e'),hair=hx('3b2a20'),tunic=hx('8d8268'),toga=1,beard=hx('3b2a20')),
 tacitus=dict(skin=SK1,hair=hx('6b5a48'),tunic=hx('c9b994'),toga=1,stripe=PUR),
 heron=dict(skin=hx('d69a6e'),hair=hx('d8d2c4'),tunic=hx('6b7a80'),bald=1,beard=hx('e6e0d2')),
 senator=dict(skin=hx('eab48e'),hair=hx('6b5a48'),tunic=hx('c9b994'),toga=1,stripe=PUR),
 vandal=dict(skin=hx('f0c8a6'),hair=hx('c9a050'),tunic=hx('5e6240'),beard=hx('c9a050'),helmet=1),
 merchant=dict(skin=hx('d9a47c'),hair=hx('3b2a20'),tunic=hx('4f6a5a'),beard=hx('3b2a20')),
)
def roman(c,kind,x,y,s,look=0,brow=0,blink=0,mouth=0,bob=0):
    P=RK[kind];sk=P['skin']
    c.save();c.translate(x,y+bob);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(-175,660);c.curve_to(-185,150,-160,95,-58,62);c.line_to(58,62);c.curve_to(160,95,185,150,175,660);c.close_path();shape(c,P['tunic'])
    poly(c,[(-42,30),(42,30),(40,85),(0,120),(-40,85)]);shape(c,sh(sk,.86))
    if P.get('woman'):
        c.move_to(-175,660);c.curve_to(-170,300,-150,140,-100,90);c.curve_to(-60,150,-20,260,-10,660);c.close_path();shape(c,sh(P['tunic'],1.2),6)
    if P.get('toga'):
        c.move_to(-168,130);c.curve_to(-120,72,-60,60,-22,66);c.curve_to(40,200,110,380,176,520);c.line_to(176,660);c.line_to(60,660);c.curve_to(20,420,-60,250,-168,130);c.close_path();shape(c,TOGA)
        c.set_source_rgba(0,0,0,.12);c.set_line_width(6)
        for k in(0.3,0.55,0.8):c.move_to(-150+120*k,140+40*k);c.curve_to(-60+90*k,260,20+80*k,420,60+90*k,650);c.stroke()
        if P.get('stripe'):c.move_to(-22,66);c.curve_to(40,200,110,380,176,520);c.set_source_rgb(*P['stripe']);c.set_line_width(24);c.stroke()
    if P.get('cloak'):
        c.move_to(60,62);c.curve_to(150,80,190,150,182,660);c.line_to(120,660);c.curve_to(130,300,110,160,60,62);c.close_path();shape(c,P['cloak'])
        c.arc(58,74,16,0,7);shape(c,GOLD,5)
    op._rest(c,sk,P['hair'],P['tunic'],'ike' if P.get('bald') else 'plain',look,brow,blink,mouth)
    c.save();c.translate(x,y+bob);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    if P.get('beard'):
        c.move_to(-88,-34);c.curve_to(-86,60,-40,112,0,116);c.curve_to(40,112,86,60,88,-34);c.curve_to(70,20,48,40,30,44);c.curve_to(10,52+mouth*6,-10,52+mouth*6,-30,44);c.curve_to(-48,40,-70,20,-88,-34);c.close_path();shape(c,P['beard'],6)
    if P.get('wreath'):
        for i in range(13):
            if 5<=i<=7:continue
            a=math.pi*(1.02+.96*i/12);lx,ly=98*math.cos(a)+look*4,-74+100*math.sin(a);c.save();c.translate(lx,ly);c.rotate(a+math.pi/2+(.5 if i<6 else -.5));c.scale(24,11);c.arc(0,0,1,0,7);c.restore();shape(c,hx('5f8a3c'),4)
    if P.get('helmet'):
        c.move_to(-100,-96);c.curve_to(-100,-200,-30,-238,0,-240);c.curve_to(30,-238,100,-200,100,-96);c.close_path();shape(c,hx('8d969a'));c.rectangle(-104,-110,208,26);shape(c,hx('6f777b'),6)
    c.restore()
def rclose(c,kind,t,bg=('6b4a36','241a16'),x=960,y=560,s=1.75,lamp=.2,**kw):
    rad(c,x,y,1300,hx(bg[0]),hx(bg[1]));c.paint();glow(c,x,y-60,760,(1,.75,.4),lamp);roman(c,kind,x,y,s,blink=1 if (t+.9)%3.4<.12 else 0,**kw)
def split2(c,t,L,R):
    for i,(kd,bg,kw) in enumerate((L,R)):
        c.save();c.rectangle(i*W/2,0,W/2,H);c.clip();c.translate(i*W/2+W/4,0);rad(c,0,460,900,hx(bg),lerp(hx(bg),INK,.65));c.paint();roman(c,kd,0,470,1.55,blink=1 if (t+i)%2.9<.12 else 0,**kw);c.restore()
    c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill()
def crowdR(c,t,rows=4,y0=380,kinds=('citizen','citizen2','woman','citizen','sailor'),cheer=0,look=0):
    for row in range(rows):
        s=.42+row*.17;y=y0+row*150;n=12-row
        for i in range(n+2):
            x=(i-.5+(row%2)*.5)*W/n-40;k=kinds[(i*3+row)%len(kinds)];j=cheer*abs(math.sin(t*5+i*1.3+row))*-30
            roman(c,k,x+6*math.sin(i*3+row),y+4*math.sin(t*1.5+i*2.1+row)+j,s,look=look+.5*math.sin(i*7+row),blink=1 if (t*.7+i*.37+row*.61)%2.6<.1 else 0,mouth=.6 if cheer else -.1)
        c.set_source_rgba(.1,.08,.06,.14*(rows-1-row)/rows+.02);c.paint()
# ---------------- objects
def amphora(c,x,y,s,rot=0,fill=0,col=TC,lab=0,t=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    for d in(-1,1):c.move_to(d*34,-150);c.curve_to(d*100,-160,d*104,-110,d*70,-86);c.set_source_rgb(*INK);c.set_line_width(30);c.stroke();c.move_to(d*34,-150);c.curve_to(d*100,-160,d*104,-110,d*70,-86);c.set_source_rgb(*col);c.set_line_width(16);c.stroke()
    c.rectangle(-36,-176,72,70);shape(c,col,7);c.rectangle(-46,-190,92,24);shape(c,sh(col,1.1),7)
    c.move_to(-36,-110);c.curve_to(-170,-90,-180,120,-60,160);c.curve_to(-30,172,30,172,60,160);c.curve_to(180,120,170,-90,36,-110);c.close_path();shape(c,col,8)
    if fill>0:
        c.save();c.move_to(-36,-110);c.curve_to(-170,-90,-180,120,-60,160);c.curve_to(-30,172,30,172,60,160);c.curve_to(180,120,170,-90,36,-110);c.close_path();c.clip();yy=170-290*fill
        c.move_to(-200,yy);[c.line_to(x_,yy+6*math.sin(x_/20+t*6)) for x_ in range(-200,210,20)];c.line_to(200,200);c.line_to(-200,200);c.close_path();c.set_source_rgba(*hx('d9a820'),.88);c.fill();c.restore()
        c.move_to(-36,-110);c.curve_to(-170,-90,-180,120,-60,160);c.curve_to(-30,172,30,172,60,160);c.curve_to(180,120,170,-90,36,-110);c.close_path();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    c.move_to(-14,166);c.curve_to(-10,200,10,200,14,166);shape(c,col,6)
    c.move_to(-110,-40);c.curve_to(-120,20,-100,70,-70,100);c.set_source_rgba(1,1,1,.22);c.set_line_width(14);c.stroke()
    if lab>0:
        c.set_source_rgba(*hx('2a1a12'),.85)
        for i,(w_,yy) in enumerate(((120,-60),(90,-20),(140,20),(70,60))):
            k=cl(lab*4-i)
            if k>0:c.rectangle(-w_/2,yy,w_*k,9);c.fill()
    c.restore()
def shard(c,x,y,s,rot,col=TC):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.move_to(-50,-10);c.curve_to(-20,-34,30,-34,52,-8);c.line_to(40,10);c.curve_to(20,-10,-20,-10,-38,14);c.close_path();shape(c,col,4);c.restore()
def mkshards(w,h,seed=1):
    a,s=surf(w,h);q=C.Context(s);q.set_source_rgb(*hx('7a4226'));q.paint();r=random.Random(seed)
    for i in range(int(w*h/900)):shard(q,r.uniform(0,w),r.uniform(0,h),r.uniform(.5,1.1),r.uniform(0,6.3),lerp(TC,hx('e0a070'),r.uniform(0,.5)) if r.random()<.8 else hx('d9c9a8'))
    return a
SHT=mkshards(W,H)
def blitsurf(c,img,x=0,y=0,a=1):
    s=C.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)).cast("B"),C.FORMAT_ARGB32,img.shape[1],img.shape[0]);c.set_source_surface(s,x,y);c.paint_with_alpha(a)
def hillpath(c,x,y,w,h):
    c.move_to(x-w/2-80,y);c.curve_to(x-w*.35,y-h*.3,x-w*.28,y-h,x-w*.05,y-h);c.curve_to(x+w*.15,y-h*1.02,x+w*.3,y-h*.6,x+w/2+60,y);c.close_path()
def hill(c,x,y,w,h,t,cut=0,grass=1):
    hillpath(c,x,y,w,h);c.set_source_rgb(*lerp(hx('7a4226'),GRS,grass));c.fill()
    c.save();hillpath(c,x,y,w,h);c.clip()
    if cut>0:
        c.rectangle(x-w,y-h*cut*1.05,w*2,h*1.2);c.clip();blitsurf(c,SHT,0,0);c.reset_clip();hillpath(c,x,y,w,h);c.clip()
        c.move_to(x-w,y-h*cut*1.05);c.line_to(x+w,y-h*cut*1.05);c.set_source_rgba(*INK,.8);c.set_line_width(8);c.stroke()
    r=random.Random(3);c.set_source_rgba(.2,.35,.15,.35*grass)
    for i in range(70):X=r.uniform(x-w/2,x+w/2);Y=r.uniform(y-h,y);c.move_to(X,Y);c.line_to(X+4+3*math.sin(t*2+i),Y-14);c.set_line_width(4);c.stroke()
    c.restore();hillpath(c,x,y,w,h);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def tree(c,x,y,s,t,col='4f7a3a',kind='pine'):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-8,-120,16,120);shape(c,hx('5a3d24'),5)
    if kind=='pine':c.save();c.translate(0,-150);c.scale(1,.45);c.arc(4*math.sin(t),0,100,0,7);c.restore();shape(c,hx(col),6)
    else:c.arc(0,-150,60,0,7);shape(c,hx(col),6)
    c.restore()
def building(c,x,y,w,h,col,kind=0):
    if kind==0:
        c.rectangle(x,y-h,w,h);shape(c,col,5);c.set_source_rgba(0,0,0,.35)
        for i in range(int(h/44)):
            for j in range(int(w/36)):c.rectangle(x+10+j*36,y-h+14+i*44,14,20)
        c.fill()
    elif kind==1:
        poly(c,[(x,y-h),(x+w/2,y-h-w*.22),(x+w,y-h)]);shape(c,sh(col,1.05),5);c.rectangle(x,y-h,w,h*.12);shape(c,col,5)
        for i in range(6):c.rectangle(x+w*.06+i*w*.16,y-h*.88,w*.07,h*.88);shape(c,sh(col,1.08),4)
        c.rectangle(x-6,y-10,w+12,10);shape(c,col,4)
    else:
        c.rectangle(x,y-h*.6,w,h*.6);shape(c,col,5);c.arc(x+w/2,y-h*.6,w/2,math.pi,0);shape(c,sh(col,.9),5)
def mkcity(mood='day',hillc=True):
    a,s=surf();c=C.Context(s)
    grad(c,0,H,*{'day':('8fc3dd','f3e2b8'),'dusk':('2a3f63','e6a070'),'old':('9cc5d8','f1dcae')}[mood]);c.paint()
    if mood!='dusk':glow(c,1500,260,380,(1,.95,.8),.7)
    c.move_to(-50,H);[c.line_to(x,640-60*math.sin(x/300)-30*math.sin(x/120)) for x in range(-50,W+100,40)];c.line_to(W+50,H);c.close_path();c.set_source_rgb(*hx('9bb08a' if mood!='dusk' else '4a5a62'));c.fill()
    r=random.Random(4 if hillc else 7)
    for i in range(28):
        x=r.uniform(-60,W);w=r.uniform(90,190);h=r.uniform(120,300);col=lerp(hx('d8c39c' if mood!='dusk' else '8a6a62'),hx('c98a5c' if mood!='dusk' else '6a4a4a'),r.random());k=r.choice((0,0,0,1,2)) if not hillc else 0
        building(c,x,780,w,h,col,k)
    if hillc:
        c.move_to(-50,H);c.line_to(-50,820);[c.line_to(x,805+10*math.sin(x/90)) for x in range(-50,W+60,30)];c.line_to(W+50,H);c.close_path();c.set_source_rgb(*hx('b6a07a' if mood!='dusk' else '5a4a4a'));c.fill()
    return a
CITY=mkcity('day');CITYD=mkcity('dusk');OLDR=mkcity('old',False)
def cityhill(c,t,mood='day',cut=0,z=1,cx=960,cy=540,people=0):
    zoom(c,z,cx,cy);blit(c,CITY if mood=='day' else CITYD);clouds(c,160,t,(1,1,.97) if mood=='day' else hx('c98a7a'),.75,5,1,4)
    hill(c,960,880,1100,430,t,cut)
    for x,s in((330,1),(1560,1.1),(1700,.8),(230,.8)):tree(c,x,900,s,t)
    c.move_to(-50,H+10);c.line_to(-50,880);c.line_to(W+50,880);c.line_to(W+50,H+10);c.close_path();c.set_source_rgb(*hx('8a7a5c' if mood=='day' else '3e3434'));c.fill()
    if mood!='day':c.set_source_rgba(.18,.08,.14,.3);c.paint()
    if people:
        for i in range(5):
            u=(t*.03+i*.2)%1;X,Y=700+500*u,880-430*math.sin(math.pi*u)**.6+8;roman(c,('citizen','woman','sailor','citizen2','woman')[i],X,Y-26,.07,bob=-3*abs(math.sin(t*6+i)))
def romship(c,x,y,s,t,tilt=0,sail=1,col='8a5a34',big=1):
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-20,-40);c.line_to(-20,-470);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke();c.move_to(-20,-40);c.line_to(-20,-470);c.set_source_rgb(*hx('6b4a2a'));c.set_line_width(10);c.stroke()
    c.move_to(-230,-440);c.line_to(190,-440);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
    if sail>0:
        bw=28*math.sin(t*1.3)*sail;c.move_to(-220,-430);c.line_to(180,-430);c.curve_to(200+bw,-300,200+bw,-200,170,-110);c.line_to(-210,-110);c.curve_to(-180+bw,-200,-180+bw,-300,-220,-430);c.close_path();shape(c,hx('efe3c6'),8)
        c.set_source_rgba(*hx('a8322a'),.8);c.rectangle(-210,-320,390,26);c.fill()
    c.move_to(230,-80);c.line_to(360,-230);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    if sail>0:poly(c,[(350,-220),(240,-100),(330,-100)]);shape(c,hx('efe3c6'),6)
    c.move_to(-330,-90);c.curve_to(-380,-200,-440,-220,-420,-300);c.curve_to(-400,-330,-360,-300,-372,-270);c.set_source_rgb(*INK);c.set_line_width(26);c.stroke();c.move_to(-330,-90);c.curve_to(-380,-200,-440,-220,-420,-300);c.curve_to(-400,-330,-360,-300,-372,-270);c.set_source_rgb(*hx(col));c.set_line_width(14);c.stroke()
    c.move_to(-340,-100);c.line_to(320,-100);c.curve_to(300,-10,240,50,180,70);c.line_to(-250,70);c.curve_to(-310,30,-340,-30,-340,-100);c.close_path();shape(c,hx(col),9)
    for q in(-40,10):c.move_to(-330,q);c.line_to(300,q-20);c.set_source_rgba(0,0,0,.25);c.set_line_width(6);c.stroke()
    rrect(c,-300,-150,110,52,8);shape(c,sh(hx(col),1.2),6)
    c.move_to(-280,-60);c.line_to(-300,110);c.set_source_rgb(*INK);c.set_line_width(14);c.stroke()
    c.restore()
def loaf(c,x,y,s,rot=0,a=1):
    c.new_path();c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.push_group();c.arc(0,0,60,0,7);shape(c,hx('c98a3c'),6);c.arc(0,0,38,0,7);c.set_source_rgba(1,.9,.6,.25);c.fill()
    for i in range(8):a_=i*math.pi/4;c.move_to(8*math.cos(a_),8*math.sin(a_));c.line_to(56*math.cos(a_),56*math.sin(a_))
    c.set_source_rgb(*hx('6a3f18'));c.set_line_width(5);c.stroke();c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def sack(c,x,y,s,lab='',rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.move_to(-90,80);c.curve_to(-120,0,-100,-90,-50,-110);c.curve_to(-30,-130,30,-130,50,-110);c.curve_to(100,-90,120,0,90,80);c.curve_to(40,96,-40,96,-90,80);c.close_path();shape(c,hx('c9b07a'),7)
    c.move_to(-46,-104);c.curve_to(-20,-92,20,-92,46,-104);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    for i in range(7):c.arc(-30+i*10,-128-6*math.sin(i),7,0,7);shape(c,hx('e0c060'),3)
    if lab:text(c,lab,0,20,46,hx('6a4a2a'),'Special Elite',al='c')
    c.restore()
def xmark(c,x,y,r,k,col=RED,w=22):
    if k<=0:return
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*col);c.set_line_width(w);a=cl(k*2);b=cl(k*2-1)
    c.move_to(x-r,y-r);c.line_to(x-r+2*r*a,y-r+2*r*a);c.stroke()
    if b>0:c.move_to(x+r,y-r);c.line_to(x+r-2*r*b,y-r+2*r*b);c.stroke()
def tick_(c,x,y,r,k,col=GRN):
    if k<=0:return
    pts=[(x-r,y),(x-r*.3,y+r*.7),(x+r,y-r*.8)];L=k*2
    c.move_to(*pts[0]);c.line_to(*lerp(pts[0],pts[1],cl(L)));(c.line_to(*lerp(pts[1],pts[2],cl(L-1))) if L>1 else None);c.set_source_rgb(*col);c.set_line_width(r*.3);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def num(v):return f'{int(v):,}'
def counter(c,v,x,y,size,col=CREAM,suf='',font='Special Elite',a=1):text(c,num(v)+suf,x,y,size,col,font,a=a,al='c')
def coin(c,x,y,s):c.new_path();c.arc(x,y,26*s,0,7);shape(c,GOLD,5*s);c.arc(x,y,16*s,0,7);c.set_source_rgba(*INK,.4);c.set_line_width(3*s);c.stroke()
def pig(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s)
    for d in(-60,-20,30,70):c.rectangle(d-10,40,22,60);shape(c,hx('e6a9a0'),6)
    c.save();c.scale(1.5,1);c.arc(0,0,80,0,7);c.restore();shape(c,hx('f0b8ae'),7);c.arc(120,-20,56,0,7);shape(c,hx('f0b8ae'),7)
    c.save();c.translate(170,-10);c.scale(1,.75);c.arc(0,0,22,0,7);c.restore();shape(c,hx('e6a09a'),5);[(c.arc(164+d,-10,4,0,7),c.set_source_rgb(*INK),c.fill()) for d in(-6,8)]
    c.arc(128,-40,7,0,7);c.fill();poly(c,[(100,-64),(92,-104),(124,-74)]);shape(c,hx('e6a09a'),5)
    c.move_to(-118,-10);c.curve_to(-150,-40+8*math.sin(t*8),-160,10,-140,-14);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke();c.restore()
def medmap(cam,dim=0):
    img=MM.view(cam)
    return img if dim<=0 else cv2.addWeighted(img,1-dim,np.full_like(img,(58,44,32,255)),dim,0)
MM=Map(-16,50,18,52,3300,'paper')
def _tint(img):
    b=img[:,:,:3].astype(np.int16);bg=np.array([0xbd,0xe2,0xf0]);d=np.abs(b-bg).sum(2)
    k=np.clip(1-d/60,0,1)[:,:,None];sea_=np.array([0xd8,0xc8,0x9c]);img[:,:,:3]=(b*(1-k)+sea_*k).astype(np.uint8);return img
MM.img=_tint(MM.img)
def P_(cam,lo,la):return pt(cam,lo,la,MM)
ROMEP=(12.5,41.9);ALEX=(29.9,31.2);CARTH=(10.3,36.85);SIC=(14.2,37.5);BAET=(-5.9,37.4);CONST=(28.97,41.0);OSTIA=(12.29,41.75);PUT=(14.1,40.82)
def dot(c,xy,col=RED,r=15):c.new_path();c.arc(*xy,r,0,7);shape(c,col,6)
def mlabel(c,s,xy,size=40,dx=0,dy=-30,col='35485a',a=1):text(c,s,xy[0]+dx,xy[1]+dy,size,hx(col),a=a,sp=5,al='c')
def route(c,a,b,bend,k,col=RED,w=10,dash=(4,22)):
    if k<=0:return
    arrow(c,curve(a,b,((a[0]+b[0])/2+bend[0],(a[1]+b[1])/2+bend[1]),k),col,w,list(dash))
def mini_ships(c,a,b,bend,t,n=5,s=.09,sp=.06,col='8a5a34'):
    for i in range(n):
        u=(t*sp+i/n)%1;q=curve(a,b,((a[0]+b[0])/2+bend[0],(a[1]+b[1])/2+bend[1]),1,60);j=int(u*60);x,y=q[j];romship(c,x,y,s,t+i,0,1,col)
def seasky(c,t,mood,y=560):
    grad(c,0,620,*{'dull':('5c7384','b8b7a6'),'storm':('151e27','4c5c66'),'day':('7fb6d6','e8dcb8'),'dusk':('24365a','e08a5c')}[mood]);c.paint()
    if mood=='day':glow(c,1500,240,380,(1,.95,.8),.7)
    clouds(c,200,t*(1.5 if mood!='storm' else 4),hx({'dull':'7d8f9a','storm':'26323c','day':'fbf6ea','dusk':'8c5a63'}[mood]),.9,11,1.4,7 if mood!='storm' else 10)
SEA={'dull':('3f5b6b','5f8290'),'storm':('1f3240','3f5c6a'),'day':('3f87a6','5fa9bb'),'dusk':('243c5c','6d6473')}
def seaship(c,t,p,mood='day',s=.75,x=None,amp=14):
    seasky(c,t,mood);sea(c,590,t,SEA[mood],amp*.6,1.2,2,200);X=x if x is not None else 760+60*t;romship(c,X,690+10*math.sin(t*1.5),s,t,.04*math.sin(t*1.3));sea(c,760,t,SEA[mood],amp,1.4,4)
def columns(c,t,col='d9cdb0'):
    grad(c,0,H,'8fb8cc','eadbb6');c.paint();building(c,240,760,620,520,hx(col),1);building(c,1060,760,620,520,hx('cfc2a2'),1)
    c.rectangle(0,760,W,320);c.set_source_rgb(*hx('b9a886'));c.fill();c.set_source_rgba(0,0,0,.12);[c.rectangle(0,y,W,4) for y in(820,900,990)];c.fill()
def desk2(c):desk(c)
def scroll(c,x,y,w,h,rot=0,lines=5,k=1):
    c.save();c.translate(x,y);c.rotate(rot);c.rectangle(-w/2,-h/2,w,h);shape(c,hx('efe3c6'),6)
    for d in(-1,1):rrect(c,-w/2-20,d*h/2-18,w+40,36,16);shape(c,hx('b99a62'),6)
    r=random.Random(int(w));c.set_source_rgba(*INK,.55)
    for i in range(lines):
        L=r.uniform(.6,.9)*(w-80)*cl(k*lines-i)
        if L>0:c.rectangle(-w/2+40,-h/2+60+i*(h-100)/max(1,lines),L,10);c.fill()
    c.restore()
def scalebal(c,x,y,tilt,L,R,a=1):
    c.save();c.translate(x,y);poly(c,[(-90,380),(90,380),(20,300),(-20,300)]);shape(c,hx('8a6a35'),7);c.rectangle(-14,0,28,300);shape(c,hx('a88a4a'),6)
    c.rotate(tilt);c.rectangle(-460,-12,920,24);shape(c,hx('a88a4a'),6)
    for d,s in((-1,L),(1,R)):
        c.save();c.translate(d*440,0);c.rotate(-tilt);c.move_to(0,0);c.line_to(-120,200);c.move_to(0,0);c.line_to(120,200);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke();c.move_to(-160,200);c.curve_to(-120,270,120,270,160,200);c.close_path();shape(c,hx('c9a94a'),6);text(c,s,0,170,80,CREAM,'Special Elite',al='c');c.restore()
    c.restore()
def icon_truck(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-140,-100,180,110);shape(c,hx('c9523a'),7);poly(c,[(40,-70),(110,-70),(140,-20),(140,10),(40,10)]);shape(c,hx('e0d3b2'),7);[(c.arc(q,20,26,0,7),shape(c,INK,4)) for q in(-90,90)];c.restore()
def icon_train(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-140,-80,220,100);shape(c,hx('33486b'),7);c.rectangle(40,-140,60,60);shape(c,hx('33486b'),7);c.rectangle(-120,-130,40,50);shape(c,hx('222222'),6);[(c.arc(q,30,24,0,7),shape(c,INK,4)) for q in(-100,-30,40)];poly(c,[(80,20),(140,20),(120,-40)]);shape(c,hx('c9523a'),6);c.restore()
def icon_fridge(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-70,-150,140,240,14);shape(c,hx('e6ecef'),7);c.move_to(-70,-60);c.line_to(70,-60);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();[c.rectangle(44,q,10,40) for q in(-130,-40)];c.fill();c.restore()
def pyramids(c,t):
    grad(c,0,H,'e9c89a','f6e6c2');c.paint();glow(c,1500,260,360,(1,.9,.6),.7)
    for x,w,h in((1240,560,380),(760,420,280),(480,260,170)):poly(c,[(x-w/2,760),(x,760-h),(x+w/2,760)]);shape(c,hx('d9b27a'),7);poly(c,[(x,760-h),(x+w/2,760),(x+w*.12,760)]);c.set_source_rgba(0,0,0,.14);c.fill()
    c.rectangle(0,750,W,330);c.set_source_rgb(*hx('e0c08a'));c.fill()
def palm(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,0);c.curve_to(10,-100,-10,-200,14,-300);c.set_source_rgb(*INK);c.set_line_width(26);c.stroke();c.move_to(0,0);c.curve_to(10,-100,-10,-200,14,-300);c.set_source_rgb(*hx('8a6a40'));c.set_line_width(14);c.stroke()
    for i in range(7):a=-2.9+i*.62+.05*math.sin(t*2+i);c.move_to(14,-300);c.curve_to(14+80*math.cos(a-.3),-300+80*math.sin(a-.3)-30,14+150*math.cos(a),-300+150*math.sin(a),14+170*math.cos(a+.25),-300+170*math.sin(a+.25)+30);c.set_source_rgb(*hx('4f7a3a'));c.set_line_width(22);c.stroke()
    c.restore()
def nilebank(c,t,flood=0,grow=0,mud=0):
    grad(c,0,520,'86bcd8','f0dfb8');c.paint();glow(c,1400,220,300,(1,.95,.8),.6)
    c.rectangle(0,470,W,610);c.set_source_rgb(*lerp(hx('d9b27a'),hx('4a3a2c'),mud));c.fill()
    wy=700-260*flood;c.move_to(-20,wy);[c.line_to(x,wy+8*math.sin(x/90+t*2)) for x in range(-20,W+40,40)];c.line_to(W+20,1100);c.line_to(-20,1100);c.close_path();c.set_source_rgb(*hx('4f8aa6'));c.fill()
    if grow>0:
        r=random.Random(2)
        for i in range(120):
            x=r.uniform(0,W);y=r.uniform(490,560);hh=70*grow*r.uniform(.6,1.1);c.move_to(x,y);c.line_to(x+6*math.sin(t*2+i),y-hh);c.set_source_rgb(*hx('c9a94a'));c.set_line_width(5);c.stroke();c.save();c.translate(x+6*math.sin(t*2+i),y-hh);c.scale(5,12);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx('e0c060'));c.fill()
    for x in(160,1780):palm(c,x,560,.9,t)
def granary(c,t,open_=0,full=1):
    c.set_source_rgb(*hx('3a2c22'));c.paint();glow(c,960,500,900,(1,.75,.4),.22);c.rectangle(360,140,1200,700);shape(c,hx('8a6a4a'),9)
    for i in range(7):c.move_to(360,200+i*100);c.line_to(1560,200+i*100);c.set_source_rgba(0,0,0,.2);c.set_line_width(5);c.stroke()
    c.rectangle(0,840,W,240);c.set_source_rgb(*hx('5a4632'));c.fill()
    if full>0:
        c.move_to(420,840);c.curve_to(600,840-420*full,1300,840-420*full,1500,840);c.close_path();shape(c,hx('d9b24a'),8)
    if open_>0:
        for d in(-1,1):c.save();c.translate(960+d*300,500);c.scale(1-open_*.85,1);c.rectangle(-300 if d<0 else 0,-360,300,700);c.restore();shape(c,hx('5a3d24'),8)
L_=[]
# ================= SHOTS
def s_hill(c,t,p,A):cityhill(c,t,'day',0,1.25-.2*ease(p),960,700,1);c.identity_matrix();op.tag(c,'ROME, TODAY','A HILL IN THE TESTACCIO DISTRICT',110,180,t,.6)
def s_size(c,t,p,A):
    cityhill(c,t,'day',0,1.0+.04*p,960,700,1);c.identity_matrix();k=seg(t,.4,1.4);x0,yb,yt=1560,880,450
    c.move_to(x0,yb);c.line_to(x0,yb-(yb-yt)*k);c.set_source_rgb(*RED);c.set_line_width(8);c.stroke()
    if k>0:c.move_to(x0-30,yb);c.line_to(x0+30,yb);c.move_to(x0-30,yb-(yb-yt)*k);c.line_to(x0+30,yb-(yb-yt)*k);c.stroke()
    box(c,'35 METRES',x0+40,(yb+yt)/2,60,RED,seg(t,1.3,1.7));g=seg(t,A('size')+2.6,A('size')+4.3)
    if g>0:c.save();c.translate(960,900);c.scale(1,.22);c.new_path();c.arc(0,0,640,math.pi*.5,math.pi*.5+g*6.283);c.restore();c.set_source_rgb(*AMB);c.set_line_width(9);c.set_dash([20,14]);c.stroke();c.set_dash([])
    box(c,'NEARLY 1 KM AROUND',700,1010,54,hx('8a5a20'),seg(t,A('size')+4,A('size')+4.4));stamp(c,'MONTE TESTACCIO',700,200,80,CREAM,cl((t-A('size')-.6)/.16),-.04,NA)
def s_dig(c,t,p,A):
    k=seg(t,.5,2.6);cityhill(c,t,'day',k*.75,1.0+.15*ease(p),960,760);c.identity_matrix()
    for i in range(6):
        u=(t*1.2+i*.37)%1;x=700+i*90;y=560-260*u+300*u*u;shard(c,x+40*u*(i-3),y,.7,t*3+i)
    stamp(c,'ALL POTTERY',1440,300,96,CREAM,cl((t-A('shards')-.4)/.16),-.05,NA)
def s_jars(c,t,p,A):
    zoom(c,1.1-.08*p);blit(c,SHT);c.set_source_rgba(0,0,0,.35);c.paint();k=seg(t,.6,2.2);o=A('oil')
    for i,(x,y) in enumerate(((560,560),(960,520),(1360,560))):
        kk=seg(t,.4+i*.3,1.6+i*.3);c.save();c.translate(x,y);sc=.6+.4*kk;c.scale(sc,sc);c.translate(-x,-y);amphora(c,x,y+20*(1-kk),1.1,.1*(i-1)*(1-kk),fill=seg(t,o+.2+.3*i,o+2.2+.3*i),t=t);c.restore()
    if t>o:op.tag(c,'OLIVE OIL','SHIPPED TO ROME FROM ACROSS THE SEA',110,960,t,o+.5)
def s_onething(c,t,p,A):
    c.set_source_rgb(*hx('1f2a2e'));c.paint();zoom(c,1+.05*p);items=[('bread',380),('grain',760),('wine',1160),('oil',1540)]
    for i,(n,x) in enumerate(items):
        a=1 if n=='oil' else 1-.75*seg(t,1.6,2.2);kk=pop(t,.2+i*.2)
        if kk<=0:continue
        c.save();c.translate(x,520);c.scale(kk,kk);c.push_group()
        if n=='bread':loaf(c,0,0,1.8)
        elif n=='grain':sack(c,0,10,1.2)
        elif n=='wine':amphora(c,0,0,.62,0,0,hx('8a4a5a'))
        else:amphora(c,0,0,.62,0,.8,t=t)
        c.pop_group_to_source();c.paint_with_alpha(a);c.restore();text(c,n.upper(),x,760,54,CREAM,a=a,al='c',sp=6)
    c.identity_matrix();k=seg(t,2.2,2.6)
    if k>0:c.new_path();rrect(c,1380,300,320,520,20);c.set_source_rgba(*AMB,k);c.set_line_width(10);c.stroke();box(c,'THE HILL',1420,900,60,NA,k)
def s_million(c,t,p,A):
    zoom(c,1.08-.06*p);crowdR(c,t,4,420);c.identity_matrix();c.rectangle(0,0,W,260);c.set_source_rgba(.03,.05,.08,.75);c.fill();v=1e6*ease(cl(t/2.6));counter(c,v,W/2,190,150,CREAM);text(c,'MAYBE',W/2,70,44,AMB,al='c',sp=8)
def s_notruck(c,t,p,A):
    c.set_source_rgb(*hx('2a2320'));c.paint();zoom(c,1+.05*p)
    for i,(f,x) in enumerate(((icon_truck,420),(icon_train,960),(icon_fridge,1500))):
        k=pop(t,.15+i*.9)
        if k>0:c.save();c.translate(x,520);c.scale(k,k);c.translate(-x,-520);f(c,x,540,1.4);c.restore();xmark(c,x,500,170,seg(t,.6+i*.9,1.0+i*.9))
def s_promise(c,t,p,A):
    s_=A('secret')
    if t<s_:
        c.set_source_rgb(*INK);c.paint();tt=t
        for i in range(4):
            k=ease(cl((tt-.6*i)/.4));w=W/4;c.save();c.translate(0,(1-k)*H*(1 if i%2 else -1));c.rectangle(i*w,0,w,H);c.clip();c.translate(i*w+w/2,0)
            rad(c,0,500,900,hx(('7a5a2a','2f5a6b','6b2d3c','3a4a3a')[i]),INK);c.paint()
            if i==0:loaf(c,0,520,2.2,t*.3)
            elif i==1:romship(c,0,700+10*math.sin(t*2),.55,t)
            elif i==2:roman(c,'claudius',0,560,1.0,brow=5,mouth=-1);[loaf(c,-160+((t*2+j*.3)%1)*320*(1 if j%2 else -1)+80,300+j*90,.5,t*5+j) for j in range(4)]
            else:sack(c,0,560,1.5,'GRAIN')
            c.restore();c.rectangle((i+1)*w-5,0,10,H*k);c.set_source_rgb(*INK);c.fill()
    else:
        u=t-s_;c.set_source_rgb(*hx('120f0d'));c.paint();glow(c,960,560,800,(1,.75,.4),.25*seg(u,0,.6));zoom(c,1+.06*u/4,960,560);sack(c,960,600,2.2*seg(u,0,.5)+.01,'GRAIN');c.identity_matrix()
        text(c,'WHOEVER CONTROLLED THE FOOD',W/2,200,78,CREAM,'Special Elite',a=seg(u,.8,1.2),al='c');text(c,'CONTROLLED ROME',W/2,960,110,RED,'Special Elite',a=seg(u,2.8,3.2),al='c')
def s_big(c,t,p,A):zoom(c,1.15-.12*ease(p),960,600);blit(c,OLDR);clouds(c,160,t,(1,1,.97),.8,5,1,4);c.identity_matrix();op.tag(c,'ROME, AROUND AD 100','PROBABLY THE BIGGEST CITY ON EARTH',110,200,t,.3)
def s_guess(c,t,p,A):
    c.set_source_rgb(*hx('2a2b2e'));c.paint();zoom(c,1+.04*p);d=A('debate');w=.18*math.sin((t-d)*1.6) if t>d+.5 else 0;scalebal(c,960,300,w,'500,000','1,000,000');c.identity_matrix()
    stamp(c,'NOBODY COUNTED',960,960,80,CREAM,cl((t-.5)/.16)*(1-seg(t,d,d+.3)),-.04,NA);text(c,'HISTORIANS DISAGREE',W/2,980,64,AMB,'Special Elite',a=seg(t,d+.3,d+.7),al='c')
def s_grain(c,t,p,A):
    c.set_source_rgb(*hx('3b2818'));c.paint();glow(c,960,500,900,(1,.8,.5),.3);zoom(c,1+.05*p);r=random.Random(3)
    for i in range(160):u=(t*.9+r.random())%1;x=960+r.gauss(0,40);c.arc(x+u*r.gauss(0,80),80+u*620,6,0,7);c.set_source_rgb(*hx('e0c060'));c.fill()
    c.move_to(560,900);c.curve_to(760,900-420*seg(t,0,3),1160,900-420*seg(t,0,3),1360,900);c.close_path();shape(c,hx('d9b24a'),8);b=A('bread')
    for i,x in enumerate((420,960,1500)):
        k=pop(t,b+i*.6)
        if k>0:c.save();c.translate(x,420);c.scale(k,k);(loaf(c,0,0,2) if i!=1 else (c.save(),c.scale(1,.5),c.arc(0,60,130,0,math.pi),c.restore(),shape(c,hx('a97a4a'),8),c.save(),c.scale(1,.3),c.arc(0,40,130,0,7),c.restore(),shape(c,hx('efe0b0'),6)));c.restore()
    c.identity_matrix()
def s_tonnes(c,t,p,A):
    c.set_source_rgb(*hx('2a2320'));c.paint();zoom(c,1.05-.05*p);n=int(70*seg(t,.2,4.5))
    for i in range(n):row,col=divmod(i,14);sack(c,200+col*116+(row%2)*58,930-row*92,.62,'',.05*math.sin(i))
    c.identity_matrix();c.rectangle(0,0,W,250);c.set_source_rgba(.03,.05,.08,.75);c.fill();text(c,'150,000 - 270,000',W/2,140,120,CREAM,'Special Elite',a=seg(t,.5,1),al='c');text(c,'TONNES OF GRAIN A YEAR (ESTIMATES)',W/2,215,44,AMB,a=seg(t,1,1.4),al='c',sp=6)
def s_fields(c,t,p,A):
    grad(c,0,H,'8fc3dd','f3e2b8');c.paint();zoom(c,1.1-.08*p,960,700);c.move_to(-50,H);[c.line_to(x,560-30*math.sin(x/260)) for x in range(-50,W+100,40)];c.line_to(W+50,H);c.close_path();c.set_source_rgb(*hx('9bb08a'));c.fill()
    for i in range(7):
        y0=600+i*70;h=70
        for j in range(-1,9):x0=j*260+(i%2)*130;sk=(i+1)*.18;poly(c,[(960+(x0-960)*(1+sk*.2),y0),(960+(x0+250-960)*(1+sk*.2),y0),(960+(x0+250-960)*(1+sk*.27),y0+h),(960+(x0-960)*(1+sk*.27),y0+h)]);shape(c,hx(('d9b24a','b8a048','a9b86a','c9b05a')[(i+j)%4]),4)
    for k,(x,w,h) in enumerate(((820,70,60),(900,50,90),(960,90,50),(1060,60,70))):building(c,x,560,w,h,hx('d8c39c'),0)
    c.identity_matrix();stamp(c,'NOT ENOUGH',960,220,110,CREAM,cl((t-1.2)/.16),-.05,NA)
def s_italy(c,t,p,A):
    grad(c,0,H,'8fc3dd','f3e2b8');c.paint();c.rectangle(0,700,W,380);c.set_source_rgb(*hx('b6a07a'));c.fill();c.rectangle(0,760,W,80);c.set_source_rgb(*hx('d9cdb0'));c.fill()
    x=300+40*t;c.save();c.translate(x,740)
    for d in(0,1):c.save();c.translate(-160-d*20,0);c.save();c.scale(1.4,1);c.arc(0,-40,60,0,7);c.restore();shape(c,hx('8a6a4a'),6);c.arc(70,-60,30,0,7);shape(c,hx('8a6a4a'),6);[(c.rectangle(q,-10,14,50),shape(c,hx('6a4a34'),4)) for q in(-50,-10,30,60)];c.restore()
    c.rectangle(0,-120,300,90);shape(c,hx('8a5a34'),7);sack(c,80,-160,.5);sack(c,200,-160,.5);[(c.arc(q,0,48,0,7),shape(c,hx('5a3d24'),7),c.move_to(q,0),c.line_to(q+44*math.cos(t*.9),44*math.sin(t*.9)),c.set_source_rgb(*INK),c.stroke()) for q in(60,240)];c.restore()
    op.clock(c,1560,300,150,t*8,(0,0));text(c,'SLOW',1560,520,64,RED,'Special Elite',al='c',a=seg(t,.8,1.2))
    for i in range(int(seg(t,A('italy')+2,A('italy')+4)*6)):coin(c,1400+i*34,980-(i%2)*8,1.3)
    text(c,'EXPENSIVE',1500,1060,50,RED,'Special Elite',al='c',a=seg(t,A('italy')+2.5,A('italy')+3))
def s_sea(c,t,p,A):seaship(c,t,p,'day',.75);c.identity_matrix();stamp(c,'BY SEA',400,200,100,CREAM,cl((t-.9)/.16),-.05,NA)
def s_why(c,t,p,A):zoom(c,1+.1*p);rclose(c,'senator',t,('4a3a4a','16121a'),960,560,1.75,.2,look=.3,brow=4,mouth=-.3);c.identity_matrix();k=pop(t,A('care')+.3);text(c,'?',1480,520,320*max(.01,k),AMB,'Special Elite',al='c')
def s_gracchus(c,t,p,A):zoom(c,1+.05*p);rclose(c,'gracchus',t,('5a4a3a','1a1512'),1240,560,1.7,.25,look=-.3,brow=1,mouth=.5);c.identity_matrix();op.tag(c,'GAIUS GRACCHUS','123 BC: CHEAP GRAIN FOR CITIZENS',110,880,t,.4)
def s_cheap(c,t,p,A):
    desk(c);zoom(c,1+.05*p);sack(c,700,560,2.0,'GRAIN');c.save();c.translate(1300,500);c.rotate(-.06);rrect(c,-220,-150,440,300,16);shape(c,hx('efe3c6'),7);text(c,'PRICE',0,-70,50,hx('6a5d48'),al='c',sp=6);text(c,'MARKET',0,20,80,INK,'Special Elite',al='c');k=seg(t,1.2,1.6)
    if k>0:c.move_to(-160,0);c.line_to(-160+320*k,0);c.set_source_rgb(*RED);c.set_line_width(12);c.stroke()
    text(c,'LESS',0,120,90,GRN,'Special Elite',a=seg(t,1.8,2.2),al='c');c.restore();c.identity_matrix()
def s_clodius(c,t,p,A):
    f=A('free');zoom(c,1+.05*p);rclose(c,'clodius',t,('4a3a2a','161210'),1240,560,1.7,.25,look=-.2,brow=2,mouth=.9 if t>f else .3);c.identity_matrix();op.tag(c,'CLODIUS','58 BC',110,880,t,.4,f-.2);stamp(c,'FREE',560,420,200,CREAM,cl((t-f-.2)/.16),-.07,GRN)
def s_queue(c,t,p,A):
    grad(c,0,H,'8fb8cc','eadbb6');c.paint();c.rectangle(0,760,W,320);c.set_source_rgb(*hx('b9a886'));c.fill();building(c,1500,760,420,460,hx('d9cdb0'),1)
    for i in range(16):x=1480-i*110+((t*70)%110);roman(c,('citizen','citizen2','sailor','citizen')[i%4],x,690+4*math.sin(t*3+i),.28,look=.8,blink=1 if (t+i*.3)%2.4<.1 else 0)
    c.rectangle(0,0,W,230);c.set_source_rgba(.03,.05,.08,.75);c.fill();counter(c,320000*ease(cl(t/2.5)),W/2,150,120);text(c,'MEN SIGNED UP',W/2,210,40,AMB,al='c',sp=6)
def s_ration(c,t,p,A):
    two=A('two');desk(c);zoom(c,1+.05*p)
    if t<two:sack(c,960,560,2.4,'33 KG');text(c,'A MONTH',960,900,70,CREAM,'Special Elite',al='c',a=seg(t,.6,1))
    else:
        u=t-two;loaf(c,960,300,1.4)
        for i,(k,x) in enumerate((('citizen',560),('woman',860),('citizen2',1160),('woman',1400))):
            a=pop(u,.2+i*.3);fed=i<2
            if a>0:roman(c,k,x,620,.5*a,look=0,mouth=.6 if fed else -.8,brow=0 if fed else 4);(tick_(c,x,900,40,seg(u,1.2,1.6)) if fed else xmark(c,x,900,34,seg(u,1.8,2.2)))
    c.identity_matrix()
def s_caesar(c,t,p,A):
    au=A('augustus');kd='caesar' if t<au else 'augustus';zoom(c,1+.04*p);rclose(c,kd,t,('5a3a3a','1a1010'),1300,560,1.65,.25,look=-.3,brow=2 if kd=='caesar' else 0,mouth=-.2 if kd=='caesar' else .5)
    c.identity_matrix();v=320000-170000*seg(t,1,2.5) if t<au else 150000+50000*seg(t,au+.5,au+2);counter(c,v,520,560,150,CREAM);text(c,'ON THE LIST',520,650,48,AMB,al='c',sp=6);op.tag(c,'JULIUS CAESAR' if kd=='caesar' else 'AUGUSTUS','',110,900,t,.3 if kd=='caesar' else au+.2)
def s_lesson(c,t,p,A):
    ri=A('riots');c.rectangle(0,0,W/2,H);grad(c,0,H,'2f6b4a','12261c');c.fill();c.save();c.rectangle(0,0,W/2,H);c.clip();c.translate(-480,0);crowdR(c,t,2,520,cheer=1);c.restore()
    c.save();c.rectangle(W/2,0,W/2,H);c.clip();grad(c,0,H,'7a2f2a','2a100e');c.paint();c.translate(480,0);crowdR(c,t,2,520,kinds=('citizen','sailor'),look=0)
    for j in range(5):u=(t*1.3+j*.2)%1;loaf(c,1100+j*140-480,220+300*u,.45,t*6+j)
    c.restore();c.rectangle(W/2-6,0,12,H);c.set_source_rgb(*INK);c.fill()
    box(c,'FREE GRAIN = FRIENDS',120,180,64,GRN,seg(t,A('votes'),A('votes')+.4));box(c,'EMPTY SHOPS = RIOTS',W/2+110,180,64,RED,seg(t,ri,ri+.4))
    if t<ri-.1:c.rectangle(W/2+6,0,W/2,H);c.set_source_rgba(0,0,0,.6);c.fill()
def s_juvenal(c,t,p,A):
    pn=A('panem')
    if t<pn:zoom(c,1+.05*p);rclose(c,'juvenal',t,('4a4a3a','161612'),1240,560,1.7,.2,look=-.3,brow=-2,mouth=-.4);c.identity_matrix();op.tag(c,'JUVENAL','POET, AROUND AD 100',110,880,t,.4);scroll(c,480,520,300,380,-.1,6,seg(t,.5,3))
    else:
        u=t-pn;c.set_source_rgb(*hx('2a1a14'));c.paint();glow(c,960,500,900,(1,.75,.4),.3);loaf(c,560,480,2.4*max(.01,pop(u,0)),u*.2)
        c.save();c.translate(1360,480);s_=max(.01,pop(u,1.0));c.scale(s_,s_);c.rotate(u*2);c.arc(0,0,150,0,7);shape(c,hx('8a5a34'),10);c.arc(0,0,40,0,7);shape(c,hx('5a3d24'),8);[(c.move_to(40*math.cos(a),40*math.sin(a)),c.line_to(150*math.cos(a),150*math.sin(a))) for a in np.arange(0,6.28,.785)];c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore()
        text(c,'BREAD',560,860,110,CREAM,'Special Elite',a=seg(u,0,.3),al='c');text(c,'AND CIRCUSES',1360,860,100,AMB,'Special Elite',a=seg(u,1,1.3),al='c')
def s_where(c,t,p,A):c.set_source_rgb(*hx('1f1a16'));c.paint();zoom(c,1+.1*p);sack(c,960,600,2.4,'GRAIN');c.identity_matrix();text(c,'?',1400,500,340*max(.01,pop(t,.4)),AMB,'Special Elite',al='c')
CMED=MM.cam(14,37,.62)
def s_map(c,t,p,A):
    cam=MM.cam(14+2*p,37,.62+.02*p);blit(c,medmap(cam));r=P_(cam,*ROMEP);dot(c,r);mlabel(c,'ROME',r,44)
    for n,ll,col in(('sicily',SIC,'b98a2a'),('africa',CARTH,'b98a2a'),('egypt',ALEX,'b98a2a')):
        k=seg(t,A(n),A(n)+.5)
        if k>0:x,y=P_(cam,*ll);glow(c,x,y+(60 if n=='egypt' else 30),260 if n=='egypt' else 180,GOLD,.7*k);route(c,(x,y),r,(0,-80) if n!='egypt' else (-150,-160),seg(t,A(n)+.2,A(n)+1.5),NA,9)
    for n,ll,s in(('sicily',SIC,'SICILY'),('africa',CARTH,'NORTH AFRICA'),('egypt',ALEX,'EGYPT')):mlabel(c,s,P_(cam,*ll),46,0,70 if n!='sicily' else -40,'6a3f18',seg(t,A(n),A(n)+.4))
def s_nile(c,t,p,A):
    j=A('josephus')
    if t<j:nilebank(c,t,seg(t,.3,1.6)*(1-seg(t,2.2,3.6)),seg(t,3.6,6),seg(t,1,3));c.identity_matrix();box(c,'THE NILE FLOOD',110,180,64,hx('2f6f8a'),seg(t,.5,.9))
    else:
        u=t-j;desk(c);zoom(c,1+.04*u/5);MN='JFMAMJJASOND'
        for i in range(12):x=260+(i%6)*240;y=330+(i//6)*300;eg=i in(5,6,7,8);c.rectangle(x-100,y-110,200,220);shape(c,lerp(hx('efe3c6'),hx('e0b04a'),seg(u,.8+i*.08,1.2+i*.08) if eg else 0),6);text(c,MN[i],x,y+30,100,INK,'Special Elite',al='c')
        c.identity_matrix();op.tag(c,'JOSEPHUS','EGYPT FED ROME FOR 4 MONTHS A YEAR',110,960,u,.3);text(c,'(which months is our illustration)',W-80,1050,28,(.8,.8,.75),al='r',a=seg(u,1,1.4))
def s_barges(c,t,p,A):
    grad(c,0,H,'86bcd8','f0dfb8');c.paint();c.rectangle(0,520,W,560);c.set_source_rgb(*hx('d9b27a'));c.fill();sea(c,640,t,('3f7a96','4f8aa6'),6,1,3,440)
    for x in(140,520,1620,1820):palm(c,x,600,.8,t)
    for i in range(3):romship(c,(300+i*520+70*t)%2400-200,760+i*40,.38+.06*i,t+i,0,1,'9a6a3a')
    c.identity_matrix();op.tag(c,'DOWN THE NILE','TO ALEXANDRIA',110,180,t,.4)
def s_fleet(c,t,p,A):
    cam=MM.cam(20,36.5,.66);blit(c,medmap(cam));a=P_(cam,*ALEX);b=P_(cam,*OSTIA);route(c,a,b,(-10,60),seg(t,.3,2.5),NA,10);mini_ships(c,a,b,(-10,60),t,6,.07,.05);dot(c,a);dot(c,b);mlabel(c,'ALEXANDRIA',a,40,0,60);mlabel(c,'ROME',b,40)
    box(c,'EVERY SPRING',110,180,64,NA,seg(t,1.5,1.9))
def s_isis(c,t,p,A):
    l=A('long');seasky(c,t,'day');sea(c,600,t,SEA['day'],8,1,2,200);x=lerp((2300,),(1060,),ease(cl(t/4)))[0];romship(c,x,720,1.2,t);sea(c,800,t,SEA['day'],12,1.2,4)
    c.identity_matrix();op.tag(c,'THE ISIS','A GRAIN SHIP, AROUND AD 150',110,180,t,.5,l-.2);k=seg(t,l+.2,l+1.6)
    if k>0:x0=x-520;c.move_to(x0,950);c.line_to(x0+1040*k,950);c.set_source_rgb(*RED);c.set_line_width(9);c.stroke();box(c,'ABOUT 55 METRES',x-160,1030,56,RED,seg(t,l+1.2,l+1.6))
def s_crowd(c,t,p,A):
    seasky(c,t,'day');sea(c,560,t,SEA['day'],6,1,2,200);romship(c,1250,690,.95,t,0,1);c.rectangle(0,760,W,320);c.set_source_rgb(*hx('9a8a6a'));c.fill()
    for i in range(14):roman(c,('citizen','woman','sailor','citizen2')[i%4],80+i*130+14*math.sin(i*5),860+(i%2)*60,.3,look=1.2,mouth=1,brow=3,blink=1 if (t+i*.4)%2.5<.1 else 0,bob=-6*abs(math.sin(t*2+i)))
def s_army(c,t,p,A):
    seasky(c,t,'day');zoom(c,1.1+.05*p,960,600);c.rectangle(0,700,W,400);c.set_source_rgb(*hx('8a5a34'));c.fill()
    for row in range(3):
        for i in range(10):roman(c,'sailor',120+i*190+(row%2)*90,520+row*110+6*math.sin(t*3+i+row),.26+row*.06,look=.4*math.sin(i),blink=1 if (t+i*.31+row)%2.2<.1 else 0)
    c.identity_matrix();box(c,'LIKE A SMALL ARMY',110,180,64,NA,seg(t,.4,.8))
def s_heron(c,t,p,A):
    zoom(c,1+.06*p);rclose(c,'heron',t,('3f5a6a','12191e'),1240,600,1.55,.25,look=-.4,brow=-1,mouth=.4);c.identity_matrix()
    c.save();c.translate(600,700);c.rotate(-.5+.08*math.sin(t*1.2));c.rectangle(-300,-12,600,24);shape(c,hx('8a6a40'),7);c.restore();op.tag(c,'HERON','THE STEERSMAN',110,180,t,.4)
def s_attica(c,t,p,A):
    c.set_source_rgb(*hx('2a2320'));c.paint();zoom(c,1.05-.05*p);n=int(90*seg(t,0,3))
    for i in range(n):row,col=divmod(i,15);sack(c,160+col*116+(row%2)*58,940-row*80,.55)
    c.identity_matrix();box(c,'FEED ALL OF ATTICA FOR A YEAR',110,180,64,NA,seg(t,.6,1));text(c,'(what the locals said)',130,260,40,AMB,a=seg(t,1.4,1.8))
def s_winter(c,t,p,A):
    st=A('storms');g=A('gap')
    if t<g:
        mood='day' if t<st else 'storm';seaship(c,t,p,mood,.7,900+20*t,14 if mood=='day' else 40)
        if mood=='storm':rain(c,t,160,.35);bolt(c,t,(st+.8,))
        c.identity_matrix();stamp(c,'WINTER',400,200,110,CREAM,cl((t-st-.3)/.16),-.05,hx('33486b'))
    else:
        u=t-g;grad(c,0,H,'5c7384','b8b7a6');c.paint();sea(c,620,t,SEA['dull'],8,1,4)
        for i in range(3):romship(c,420+i*540,640,.42,t+i,0,0)
        c.identity_matrix();MN=['NOV','DEC','JAN','FEB','MAR'];k=int(cl(u/ (A('what')-g+.01))*5)
        for i in range(5):box(c,MN[i],220+i*320,180,70,hx('33486b') if i<=k else hx('555555'),1 if i<=k else .3)
        text(c,'ALMOST NOTHING CAME IN',W/2,1000,70,CREAM,'Special Elite',a=seg(u,.6,1),al='c')
def s_what(c,t,p,A):granary(c,t,0,1-seg(t,.3,3));c.identity_matrix();stamp(c,'BAD HARVEST',960,300,110,CREAM,cl((t-1.6)/.16),-.05,NA)
def s_claud(c,t,p,A):
    h=A('harvest')
    if t<h+.5:zoom(c,1+.05*p);rclose(c,'claudius',t,('5a3a4a','1a1016'),1240,560,1.7,.25,look=-.3,brow=3,mouth=-.3);c.identity_matrix();op.tag(c,'EMPEROR CLAUDIUS','AD 51',110,880,t,.4)
    else:
        u=t-h;grad(c,0,H,'a9b4b0','e3d7b8');c.paint();c.rectangle(0,560,W,520);c.set_source_rgb(*hx('a99060'));c.fill();r=random.Random(3)
        for i in range(150):x=r.uniform(0,W);y=r.uniform(590,1060);hh=120*(1-.7*seg(u,.5,2.5));c.move_to(x,y);c.curve_to(x,y-hh*.6,x+24*seg(u,.5,2.5),y-hh*.9,x+40*seg(u,.5,2.5),y-hh);c.set_source_rgb(*lerp(hx('c9a94a'),hx('7a6a4a'),seg(u,.5,2.5)));c.set_line_width(7);c.stroke()
        c.identity_matrix();box(c,'BAD HARVESTS, YEAR AFTER YEAR',110,180,60,NA,seg(u,.2,.6))
FORUM=None
def forumbg():
    global FORUM
    if FORUM is None:a,s=surf();q=C.Context(s);columns(q,0);FORUM=a
    return FORUM
def s_forum(c,t,p,A):
    pe=A('pelt');bk=A('back');zoom(c,1.06+.05*p,960,600);blit(c,forumbg());run=seg(t,bk,bk+2.5);cx=960+700*run
    roman(c,'claudius',cx,520,.55,look=(1 if run>0 else -.2),brow=5 if t>pe else 1,mouth=-1 if t>pe else 0,bob=-10*abs(math.sin(t*12)) if run>0 else 0)
    for i in range(10):
        a=i*.63;r_=640+30*math.sin(i*3);x=cx*0+960+r_*math.cos(a)*.9;y=760+120*math.sin(a)*.4
        if y<700:continue
        roman(c,('citizen','sailor','citizen2','woman')[i%4],x,y,.42,look=-math.copysign(1,x-960),brow=-3,mouth=.9*abs(math.sin(t*7+i)),bob=-8*abs(math.sin(t*5+i)))
    if t>pe:
        for j in range(12):u=((t-pe)*1.4+j*.13)%1;sx=200+j*140;loaf(c,sx+(cx-sx)*u,900-(900-380)*u-220*math.sin(math.pi*u),.35,t*8+j)
    c.identity_matrix();op.tag(c,'THE FORUM','AD 51',110,180,t,.3,pe)
    if run>0:box(c,'OUT THROUGH A BACK DOOR',110,180,60,NA,seg(t,bk+.3,bk+.7))
def s_fifteen(c,t,p,A):
    desk(c);zoom(c,1+.04*p);k=int(seg(t,2.2,6.5)*15)
    for i in range(15):x=300+(i%5)*330;y=260+(i//5)*240;loaf(c,x,y,1.2,.2*i,1 if i<15-k else .12)
    c.identity_matrix();stamp(c,'15 DAYS',960,960,110,CREAM,cl((t-.9)/.16),-.05,NA)
def s_tac(c,t,p,A):
    b=A('boats');ch=A('chance')
    if t<b:zoom(c,1+.05*p);rclose(c,'tacitus',t,('4a4a3a','161612'),1240,560,1.7,.2,look=-.3,mouth=-.2);c.identity_matrix();op.tag(c,'TACITUS','HISTORIAN',110,880,t,.3);scroll(c,480,520,320,400,-.08,6,seg(t,.3,2))
    elif t<ch:seaship(c,t,p,'dull',.55,960,22);c.identity_matrix();text(c,'CARGO BOATS...',W/2,200,96,CREAM,'Special Elite',al='c',a=seg(t,b,b+.3))
    else:
        u=t-ch;c.set_source_rgb(*hx('1f3a2e'));c.paint();glow(c,960,540,800,(1,.9,.6),.25)
        for i,x in enumerate((760,1160)):
            c.save();c.translate(x+120*(1-seg(u,0,1.2))*(1 if i else -1),560);c.rotate((1-seg(u,0,1.2))*8*(1 if i else -1));rrect(c,-110,-110,220,220,30);shape(c,hx('efe3c6'),8);f=(3,5)[i]
            for (dx,dy) in {3:((-50,-50),(0,0),(50,50)),5:((-50,-50),(50,-50),(0,0),(-50,50),(50,50))}[f]:c.arc(dx,dy,18,0,7);c.set_source_rgb(*INK);c.fill()
            c.restore()
        text(c,'...AND CHANCE',W/2,880,96,AMB,'Special Elite',al='c',a=seg(u,.2,.5))
def s_fix(c,t,p,A):
    ins=A('insure')
    if t<ins:zoom(c,1+.05*p);rclose(c,'claudius',t,('5a3a4a','1a1016'),1240,560,1.7,.25,look=-.2,brow=-1,mouth=.4);c.identity_matrix();scroll(c,480,520,320,400,-.08,5,seg(t,.2,1.5))
    else:
        u=t-ins;seasky(c,t,'storm');sea(c,600,t,SEA['storm'],26,2,3,300);romship(c,960,720+160*seg(u,1,4),.6,t,.3*seg(u,.8,4),0);sea(c,780,t,SEA['storm'],40,2,4);rain(c,t,150,.3)
        c.identity_matrix();stamp(c,'CLAUDIUS PAYS',1380,240,90,CREAM,cl((u-3)/.16),-.05,GRN)
        for i in range(int(seg(u,3.3,5)*10)):coin(c,1240+i*28,400+(i%2)*10,1.4)
def s_builders(c,t,p,A):
    grad(c,0,H,'8fc3dd','f3e2b8');c.paint();c.rectangle(0,760,W,320);c.set_source_rgb(*hx('b6a07a'));c.fill();romship(c,960,760,.8,t,0,0,'b0803a')
    for i,x in enumerate((520,1400)):roman(c,'citizen',x,640,.42,look=(1,-1)[i]);a=-.8+.9*abs(math.sin(t*4+i));c.save();c.translate(x+(1,-1)[i]*80,700);c.rotate(a*(1,-1)[i]);c.rectangle(-6,-90,12,90);shape(c,hx('6a4a2a'),4);c.rectangle(-26,-110,52,28);shape(c,hx('8d969a'),4);c.restore()
    c.identity_matrix();box(c,'REWARDS FOR SHIPBUILDERS',110,180,60,NA,seg(t,.3,.7))
CIT=MM.cam(12.9,41.3,2.6)
def s_harbour(c,t,p,A):
    n=A('naples');cam=MM.cam(*lerp((12.5,41.75),(13.2,41.3),seg(t,n-.3,n+.8)),lerp((4.2,),(2.6,),seg(t,n-.3,n+.8))[0]);blit(c,medmap(cam));r=P_(cam,*ROMEP);o=P_(cam,*OSTIA);dot(c,r);mlabel(c,'ROME',r,44)
    x,y=o;k=seg(t,.6,1.6);glow(c,x,y,160,GOLD,.7*k);box(c,'NEW HARBOUR',x-380,y+10,52,NA,seg(t,1.2,1.6))
    if t>n:
        pu=P_(cam,*PUT);dot(c,pu);mlabel(c,'NEAR NAPLES',pu,40,0,60);route(c,pu,r,(-80,-20),seg(t,n+1,n+3.2),hx('6a4a2a'),8,(3,16));text(c,'THE LONG WAY ROUND',W/2,1000,60,INK,'Special Elite',al='c',a=seg(t,n+2,n+2.4))
def s_obelisk(c,t,p,A):
    seasky(c,t,'day');sea(c,600,t,SEA['day'],8,1,2,200);k=seg(t,2,6.5);y=700+330*k
    c.save();c.rectangle(0,0,W,760+30*math.sin(t));c.clip();romship(c,960,y,1.0,t,.05*k,0,'6a4a2a');c.save();c.translate(960,y-130);c.rotate(-.02);poly(c,[(-560,0),(560,-30),(580,10),(-560,40)]);shape(c,hx('c9b994'),7);c.restore();c.restore()
    sea(c,780,t,SEA['day'],12,1.2,4);glow(c,960,760,300,(1,1,1),.3*seg(t,5,6)*(1-seg(t,7,8)))
    c.identity_matrix();op.tag(c,'THE OBELISK SHIP','SUNK TO FORM PART OF THE HARBOUR',110,180,t,.6)
def s_twist(c,t,p,A):
    w=A('weapon');c.set_source_rgb(*hx('140f0d'));c.paint();glow(c,960,560,800,(1,.6,.3),.2+.2*seg(t,w,w+.5));zoom(c,1+.05*p,960,560)
    if t<w+.3:sack(c,960,600,2.2,'GRAIN')
    else:
        c.save();c.translate(960,560);c.rotate(-.6);s_=pop(t,w+.3);c.scale(s_,s_);poly(c,[(-26,-300),(0,-360),(26,-300),(26,160),(-26,160)]);shape(c,hx('c9ced2'),8);c.rectangle(-110,160,220,34);shape(c,GOLD,7);c.rectangle(-20,194,40,130);shape(c,hx('5a3d24'),6);c.restore()
    c.identity_matrix();stamp(c,'A WEAPON',W/2,960,110,CREAM,cl((t-w-.6)/.16),-.05,NA)
def s_aug2(c,t,p,A):
    e=A('eg2')
    if t<e+.2:zoom(c,1+.05*p);rclose(c,'augustus',t,('5a3a3a','1a1010'),1240,560,1.7,.25,look=-.3,brow=2,mouth=-.1);c.identity_matrix();op.tag(c,'AUGUSTUS','FIRST EMPEROR',110,880,t,.3)
    else:
        u=t-e;cam=MM.cam(24,35,.9+.3*ease(u/5));blit(c,medmap(cam));a=P_(cam,*ALEX);glow(c,a[0],a[1]+60,260,GOLD,.8);mlabel(c,'EGYPT',a,60,0,120,'6a3f18');box(c,"THE EMPEROR'S OWN",a[0]-200,a[1]-120,56,PUR,seg(u,.6,1))
def s_ban(c,t,p,A):
    y2=A('why2')
    if t<y2:
        pyramids(c,t);x=lerp((-100,),(700,),seg(t,.2,3))[0];roman(c,'senator',x,560,.5,look=1,bob=-8*abs(math.sin(t*6)) if t<3 else 0,brow=4 if t>3 else 0)
        for i in range(3):c.rectangle(860,440+i*90,60,70);shape(c,hx('a8322a'),6)
        c.rectangle(850,430,20,420);shape(c,hx('6a4a2a'),6);stamp(c,'NO ENTRY WITHOUT PERMISSION',1300,300,60,CREAM,cl((t-1.6)/.16),-.04,NA)
    else:
        u=t-y2;cam=MM.cam(18,37.5,.68);blit(c,medmap(cam,.15*seg(u,2,3)));a,b=P_(cam,*ALEX),P_(cam,*ROMEP);arrow(c,curve(a,b,((a[0]+b[0])/2-100,(a[1]+b[1])/2+120),1),NA,12,[26,16],1-seg(u,2,2.4));xmark(c,(a[0]+b[0])/2-40,(a[1]+b[1])/2+60,60,seg(u,2,2.6));dot(c,a);dot(c,b);mlabel(c,'ITALY STARVES',b,50,0,-40,'9d2a22',seg(u,2.6,3))
def s_germ(c,t,p,A):zoom(c,1+.05*p);rclose(c,'germanicus',t,('4a3a2a','161210'),1240,560,1.7,.3,look=-.3,mouth=.8);c.identity_matrix();op.tag(c,'GERMANICUS','AD 19. ADOPTED SON OF THE EMPEROR',110,880,t,.5)
def s_tour(c,t,p,A):
    g=A('granary')
    if t<g:pyramids(c,t);zoom(c,1+.05*p);roman(c,'germanicus',700+40*t,600,.6,look=.6,mouth=.8,bob=-6*abs(math.sin(t*5)));c.identity_matrix();box(c,'SIGHTSEEING IN EGYPT',110,180,60,NA,seg(t,.3,.7))
    else:
        u=t-g;granary(c,t,seg(u,.3,1.5),1);r=random.Random(2)
        for i in range(80):v=(u*.8+r.random())%1;c.arc(960+r.gauss(0,120)*v*3,700+v*200,8,0,7);c.set_source_rgb(*hx('e0c060'));c.fill()
        c.identity_matrix();c.save();c.translate(1600,300);poly(c,[(0,0),(0,300*seg(u,1,3))],False);c.set_source_rgb(*GRN);c.set_line_width(20);c.stroke();c.restore();box(c,'PRICES DOWN',1400,180,60,GRN,seg(u,1.5,1.9))
def s_tib(c,t,p,A):
    pe=A('perm');po=A('popular')
    if t<pe:zoom(c,1+.06*p);rclose(c,'tiberius',t,('5a3030','180c0c'),960,560,1.75,.2,look=0,brow=6,mouth=-1);c.identity_matrix();op.tag(c,'TIBERIUS','EMPEROR',110,880,t,.3)
    elif t<po:desk(c);zoom(c,1+.04*(t-pe));c.save();paper(c,960,540,1000,700,-.02);text(c,'ALEXANDRIA',0,-150,90,INK,'Special Elite',al='c');c.restore();c.identity_matrix();stamp(c,'WITHOUT PERMISSION',960,640,100,CREAM,cl((t-pe-.4)/.16),-.05,NA)
    else:u=t-po;split2(c,t,('germanicus','4a3a2a',dict(look=.6,mouth=.8)),('tiberius','5a3030',dict(look=-.6,brow=6,mouth=-.8)));c.identity_matrix();sack(c,480,900,.8*max(.01,pop(u,.6)),'GRAIN')
def s_sixnine(c,t,p,A):
    c.set_source_rgb(*INK);c.paint()
    for i,k in enumerate(('senator','citizen2','tacitus','vesp')):
        a=ease(cl((t-.4-i*.55)/.35));w=W/4
        if a<=0:continue
        c.save();c.rectangle(i*w,0,w,H);c.clip();c.translate(i*w+w/2,H*(1-a));rad(c,0,480,700,hx(('5a3a3a','3a4a5a','4a4a3a','6a3a2a')[i]),INK);c.paint();roman(c,k,0,520,.95,look=.2*math.sin(i),brow=2);c.restore()
    stamp(c,'AD 69: FOUR EMPERORS',W/2,980,80,CREAM,cl((t-2.4)/.16),-.03,NA)
def s_vesp(c,t,p,A):
    e=A('egypt3');h=A('hold');w=A('won')
    if t<e:zoom(c,1+.05*p);rclose(c,'vesp',t,('6a3a2a','1c100c'),1240,560,1.7,.25,look=-.4,brow=2,mouth=-.2);c.identity_matrix();op.tag(c,'VESPASIAN','GENERAL',110,880,t,.3)
    elif t<w:
        cam=MM.cam(22,35,.72);blit(c,medmap(cam));a=P_(cam,*ALEX);b=P_(cam,*ROMEP);glow(c,a[0],a[1]+50,240,GOLD,.7);dot(c,a);dot(c,b);mlabel(c,'EGYPT',a,54,0,110,'6a3f18');mlabel(c,'ROME',b,44)
        if t>h:arrow(c,curve(a,b,((a[0]+b[0])/2-100,(a[1]+b[1])/2+120),1),NA,12,[26,16],1-seg(t,h+.3,h+.8));xmark(c,(a[0]+b[0])/2-40,(a[1]+b[1])/2+60,60,seg(t,h+.5,h+1.1))
    else:
        u=t-w;zoom(c,1+.08*u/3);rclose(c,'vesp',t,('6a3a2a','1c100c'),960,560,1.75,.3,look=0,mouth=.8)
        c.identity_matrix();[ (c.save(),c.translate(960,560-300*(1-seg(u,0,1))),c.restore()) ];stamp(c,'EMPEROR',W/2,960,120,CREAM,cl((u-1)/.16),-.04,PUR)
def s_dole(c,t,p,A):
    ln=A('line')
    if t<ln:columns(c,t);zoom(c,1+.04*p);crowdR(c,t,2,640,look=0);c.identity_matrix();box(c,'NOT CHARITY',110,180,64,NA,seg(t,.4,.8));box(c,'CONTROL',110,300,64,PUR,seg(t,A('kept'),A('kept')+.4))
    else:
        u=t-ln;cam=MM.cam(18,37,.62);blit(c,medmap(cam));r=P_(cam,*ROMEP)
        for ll,bd in((ALEX,(-100,120)),(CARTH,(0,-40)),(SIC,(0,-40))):a=P_(cam,*ll);arrow(c,curve(a,r,((a[0]+r[0])/2+bd[0],(a[1]+r[1])/2+bd[1]),1),NA,10,[26,16],.6+.4*math.sin(u*4))
        dot(c,r);mlabel(c,'ROME',r,44);text(c,'THE SEA ROAD',W/2,1000,70,INK,'Special Elite',al='c',a=seg(u,.3,.7))
def s_notall(c,t,p,A):
    o=A('oilx');grad(c,0,H,'a8c8a0','efe3c6');c.paint();zoom(c,1+.05*p)
    if t<o:
        for i,x in enumerate((360,960,1560)):
            tree(c,x,900,2.2,t+i,'6f8a4a','round');r=random.Random(i)
            for j in range(14):c.new_path();c.arc(x+r.uniform(-90,90),900-330+r.uniform(-80,80),12,0,7);shape(c,hx('3a4a2a'),3)
        box(c,'OLIVE OIL',110,180,64,hx('5a6a2a'),seg(t,.3,.7))
    else:
        u=t-o;icons=[('COOKING',0),('LAMPS',1),('WASHING',2)]
        for i,(n,k) in enumerate(icons):
            a=pop(u,.2+i*.9);x=420+i*540
            if a<=0:continue
            c.save();c.translate(x,520);c.scale(a,a)
            if k==0:c.arc(0,0,130,0,math.pi);shape(c,hx('5a5a5a'),8);c.rectangle(120,-20,200,24);shape(c,hx('4a3a2a'),6)
            elif k==1:c.save();c.scale(1.6,.8);c.arc(0,0,80,0,7);c.restore();shape(c,TC,8);c.move_to(120,-10);c.curve_to(150,-110+10*math.sin(u*9),190,-60,150,-20);c.close_path();shape(c,AMB,5)
            else:amphora(c,0,0,.5,0,.6,t=u)
            c.restore();text(c,n,x,800,64,INK,'Special Elite',al='c',a=a)
    c.identity_matrix()
def s_spain(c,t,p,A):
    cam=MM.cam(3,39.5,.95);blit(c,medmap(cam));a=P_(cam,*BAET);b=P_(cam,*OSTIA);glow(c,a[0],a[1],200,GOLD,.7);route(c,a,b,(0,120),seg(t,.5,2.6),NA,10);mini_ships(c,a,b,(0,120),t,5,.08,.06);dot(c,a);dot(c,b);mlabel(c,'SOUTHERN SPAIN',a,44,0,70);mlabel(c,'ROME',b,44)
    if t>A('spain')+3:c.save();amphora(c,1600,760,.7,0,.7,t=t);c.restore()
def s_label(c,t,p,A):
    ch=A('cheat');c.set_source_rgb(*hx('2a2320'));c.paint();glow(c,760,520,800,(1,.8,.5),.3);zoom(c,1.3-.15*ease(p),760,500);amphora(c,760,560,2.1,0,0,t=t);c.identity_matrix()
    rows=[('EMPTY JAR','82 ROMAN POUNDS'),('OIL','216 ROMAN POUNDS'),('SHIPPED BY','...'),('CHECKED BY','...')]
    for i,(a,b) in enumerate(rows):
        k=seg(t,A('weights')+i*1.2,A('weights')+i*1.2+.4)
        if k>0:box(c,a,1240,240+i*130,48,NA,k);text(c,b,1250,300+i*130,40,CREAM,'Special Elite',n=int((t-A('weights')-i*1.2)*20))
    if t>ch:tick_(c,1660,880,90,seg(t,ch+.6,ch+1.4));text(c,'WEIGH IT AGAIN',1420,1020,54,GRN,'Special Elite',al='c',a=seg(t,ch+.3,ch+.7))
    text(c,'example label',60,1050,30,(.8,.8,.75),a=.8)
def s_empty(c,t,p,A):
    re_=A('reuse');us=A('useless');c.set_source_rgb(*hx('2a2320'));c.paint();zoom(c,1+.04*p)
    if t<re_:amphora(c,960,540,1.8,0,1-seg(t,.2,2),t=t)
    elif t<us:
        u=t-re_;k=seg(u,.2,.6)
        for i in range(6):a=i*1.05;shard(c,960+k*260*math.cos(a),560+k*200*math.sin(a),2.2,a+.5)
        glow(c,960,560,300,(.9,.7,.2),.25*k);text(c,'THICK, CURVED, OILY',W/2,980,70,CREAM,'Special Elite',al='c',a=seg(u,.8,1.2))
    else:
        u=t-us
        for row in range(5):
            for j in range(8):c.rectangle(360+j*150+(row%2)*75,840-row*80,146,76);shape(c,hx('b9a886'),5)
        shard(c,960,300+200*seg(u,.2,.8),2,.3);xmark(c,960,560,200,seg(u,1,1.6))
    c.identity_matrix()
def s_smash(c,t,p,A):
    li=A('lime');grad(c,0,H,'8fc3dd','f3e2b8');c.paint();zoom(c,1.15-.1*ease(p),960,700);hill(c,960,980,1300,300+120*seg(t,0,6),t,0,0)
    if t<li:
        for i in range(4):
            u=(t*.7+i*.25)%1;x=400+i*360;y=200+600*u*u
            if u<.8:amphora(c,x,y,.35,u*3)
            else:[shard(c,x+(u-.8)*600*math.cos(j),y+(u-.8)*300*math.sin(j)-100*(u-.8),.6,j) for j in range(6)]
    else:
        u=t-li;r=random.Random(3)
        for i in range(260):v=(u*.6+r.random())%1;c.arc(r.uniform(300,1620),100+v*700,4,0,7);c.set_source_rgba(1,1,1,.8*(1-v));c.fill()
        for j in range(3):x=700+j*260;k=1-seg(u,.5,2.5);c.move_to(x,560);c.curve_to(x+30,500,x-30,460,x,400);c.set_source_rgba(.5,.6,.3,.7*k);c.set_line_width(8);c.stroke()
    c.identity_matrix();box(c,'SMASHED AND STACKED',110,180,60,NA,seg(t,.8,1.2)*(1-seg(t,li-.2,li)));box(c,'LIME, FOR THE SMELL',110,180,60,hx('6a6a6a'),seg(t,li,li+.4))
def s_peak(c,t,p,A):
    grad(c,0,H,'8fc3dd','f3e2b8');c.paint();zoom(c,1.1-.08*p,960,700);hill(c,960,980,1400,420+120*seg(t,0,5),t,.9,0)
    for i in range(10):u=(t*1.1+i*.1)%1;amphora(c,260+i*150,80+700*u*u,.22,u*4)
    c.identity_matrix();c.rectangle(0,0,W,230);c.set_source_rgba(.03,.05,.08,.75);c.fill();counter(c,130000*ease(cl(t/3)),W/2,150,120,suf='');text(c,'JARS A YEAR, AT THE PEAK',W/2,210,40,AMB,al='c',sp=6)
def s_count(c,t,p,A):
    d=A('disputed');e=A('either')
    if t<e:c.set_source_rgb(*hx('2a2b2e'));c.paint();zoom(c,1+.04*p);w=-.2*seg(t,d,d+1)+.2*seg(t,.2,1);scalebal(c,960,300,-w,'25M','53M');c.identity_matrix();box(c,'ONE ESTIMATE: 53 MILLION',110,180,56,NA,seg(t,.2,.6));box(c,'THE DIG DIRECTOR: ABOUT 25 MILLION',110,290,56,hx('33486b'),seg(t,d,d+.4))
    else:cityhill(c,t,'day',0,1.0+.1*seg(t,e,e+3),960,700);c.identity_matrix();stamp(c,'A HILL',400,220,110,CREAM,cl((t-e-.5)/.16),-.05,NA)
def s_aurel(c,t,p,A):
    ov=A('ovens');pk=A('pork');p2=A('peak2')
    if t<ov:zoom(c,1+.05*p);rclose(c,'aurelian',t,('5a3a4a','1a1016'),1240,560,1.7,.25,look=-.3,mouth=.3);c.identity_matrix();op.tag(c,'AURELIAN','EMPEROR, AD 270-275',110,880,t,.3)
    elif t<pk:
        u=t-ov;c.set_source_rgb(*hx('2a1a14'));c.paint();c.arc(960,700,420,math.pi,0);c.close_path();shape(c,hx('8a6a4a'),10);c.arc(960,700,220,math.pi,0);c.close_path();c.set_source_rgb(*hx('1a0f0a'));c.fill();glow(c,960,640,260,(1,.5,.2),.7+.1*math.sin(u*9))
        for i in range(5):k=pop(u,.5+i*.5);loaf(c,560+i*200,900,.9*max(.01,k))
    elif t<p2:
        u=t-pk;c.set_source_rgb(*hx('2a2320'));c.paint();glow(c,960,520,800,(1,.8,.5),.3);pig(c,460,560,1.3*max(.01,pop(u,.1)),u);amphora(c,1060,540,.6*max(.01,pop(u,.7)),0,.7,t=u);sack(c,1520,600,1.1*max(.01,pop(u,1.3)),'SALT')
    else:zoom(c,1.2-.15*seg(t,p2,p2+3));blit(c,OLDR);clouds(c,160,t,(1,1,.97),.8,5,1,4);c.identity_matrix();stamp(c,'AT ITS PEAK',W/2,200,100,CREAM,cl((t-p2-.5)/.16),-.04,GRN)
def s_end(c,t,p,A):granary(c,t,0,1-seg(t,.2,2.2));c.identity_matrix();text(c,'?',1500,460,320*max(.01,pop(t,1.2)),AMB,'Special Elite',al='c')
def s_const(c,t,p,A):
    d=A('divert');cam=MM.cam(20,37,.62);blit(c,medmap(cam));r=P_(cam,*ROMEP);a=P_(cam,*ALEX);k=P_(cam,*CONST);dot(c,r);mlabel(c,'ROME',r,44);dot(c,a);mlabel(c,'ALEXANDRIA',a,40,0,60)
    if t>.5:dot(c,k,PUR,18*max(.01,pop(t,.5)));mlabel(c,'CONSTANTINOPLE',k,44,0,-36,'6b2d5c',seg(t,.7,1.1))
    if t<d:arrow(c,curve(a,r,((a[0]+r[0])/2-100,(a[1]+r[1])/2+120),1),NA,10,[26,16])
    else:u=t-d;arrow(c,curve(a,r,((a[0]+r[0])/2-100,(a[1]+r[1])/2+120),1),NA,10,[26,16],1-seg(u,0,.6));route(c,a,k,(120,20),seg(u,.3,1.8),PUR,12)
    op.tag(c,'AD 330','A NEW CAPITAL IN THE EAST',110,980,t,.3)
def s_afr2(c,t,p,A):
    v=A('vandal');l=A('lost');cam=MM.cam(12,39,1.1);blit(c,medmap(cam,.2*seg(t,l,l+1)));r=P_(cam,*ROMEP);a=P_(cam,*CARTH);dot(c,r);mlabel(c,'ROME',r,44);dot(c,a);mlabel(c,'CARTHAGE',a,44,0,64)
    if t<l:arrow(c,curve(a,r,((a[0]+r[0])/2,(a[1]+r[1])/2-60),1),NA,12,[26,16])
    else:xmark(c,(a[0]+r[0])/2,(a[1]+r[1])/2-30,70,seg(t,l,l+.6))
    if t>v:
        for i in range(5):u=seg(t,v+.2*i,v+2+.2*i);x=a[0]-420+380*u+i*30;y=a[1]+160-130*u+(i%2)*50;romship(c,x,y,.12,t+i,0,1,'3a3a2a')
        box(c,'AD 439: THE VANDALS',110,180,60,hx('3a3a2a'),seg(t,v,v+.4))
def s_shrink(c,t,p,A):
    g=A('guess2');le=A('less');zoom(c,1+.04*p);crowdR(c,t,4,420);c.identity_matrix();k=seg(t,g+1,g+5);c.set_source_rgba(.08,.06,.05,.75*k);c.paint();c.rectangle(0,0,W,250);c.set_source_rgba(.03,.05,.08,.8);c.fill()
    v=1e6-9e5*k;counter(c,v,W/2,160,130);text(c,'BY AD 500: ONE ESTIMATE' if t>g+1 else 'PEOPLE IN ROME',W/2,225,40,AMB,al='c',sp=6)
    if t>le:text(c,'OTHERS SAY FAR FEWER',W/2,980,70,CREAM,'Special Elite',a=seg(t,le,le+.4),al='c')
def s_still(c,t,p,A):
    rm=A('remains');g=A('grass2');cityhill(c,t,'dusk',.55*seg(t,g+1.5,g+3.5)*(1-seg(t,rm+1,rm+2.5)),1.05+.1*ease(p),960,720,1);c.identity_matrix()
    if t>rm+2.5:text(c,'YOU BACK THEN',W/2,220,80,CREAM,'Special Elite',a=seg(t,rm+2.5,rm+3),al='c',sp=10)
TREX=None
def s_next(c,t,p,A):
    grad(c,0,H,'2a3a2a','0f140f');c.paint();glow(c,1200,560,700,(1,.7,.3),.2);c.save();c.translate(1320+20*math.sin(t*1.5),640);c.scale(1.3,1.3);c.rotate(.03*math.sin(t*1.2))
    for k,dx in((.55,-60),(1,0)):
        c.save();c.translate(dx,0);poly(c,[(-10,60),(-60,60),(-40,170),(0,280),(70,290),(80,272),(30,260),(20,170),(40,60)]);c.set_source_rgb(*lerp(hx('0a0d0a'),hx('1a231a'),1-k));c.fill();c.restore()
    poly(c,[(-560,-40),(-300,-110),(-120,-140),(100,-150),(200,-175),(250,-235),(330,-245),(430,-215),(445,-185),(330,-170),(440,-160),(430,-140),(300,-120),(240,-90),(190,-40),(120,20),(40,70),(-80,60),(-200,-10),(-380,-30)]);c.set_source_rgb(*hx('0a0d0a'));c.fill()
    c.move_to(185,-50);c.line_to(235,-15);c.line_to(250,-30);c.set_source_rgb(*hx('0a0d0a'));c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.arc(300,-215,8,0,7);c.set_source_rgb(*AMB);c.fill();c.restore()
    text(c,'NEXT SUNDAY',380,440,90,CREAM,'Special Elite',a=seg(t,.3,.7),al='c');text(c,'T. REX',380,600,150,AMB,'Special Elite',a=seg(t,.9,1.3),al='c')
SHOTS=[('hill',s_hill),('size',s_size),('dig',s_dig),('jars',s_jars),('onething',s_onething),('million',s_million),('notruck',s_notruck),('promise',s_promise),
('big',s_big),('guess',s_guess),('grain',s_grain),('tonnes',s_tonnes),('fields',s_fields),('italy',s_italy),('sea',s_sea),('why',s_why),
('gracchus',s_gracchus),('cheap',s_cheap),('clodius',s_clodius),('queue',s_queue),('ration',s_ration),('caesar',s_caesar),('lesson',s_lesson),('juvenal',s_juvenal),('where',s_where),
('map',s_map),('nile',s_nile),('barges',s_barges),('fleet',s_fleet),('isis',s_isis),('crowd',s_crowd),('army',s_army),('heron',s_heron),('attica',s_attica),('winter',s_winter),('what',s_what),
('claud',s_claud),('forum',s_forum),('fifteen',s_fifteen),('tac',s_tac),('fix',s_fix),('builders',s_builders),('harbour',s_harbour),('obelisk',s_obelisk),
('twist',s_twist),('aug2',s_aug2),('ban',s_ban),('germ',s_germ),('tour',s_tour),('tib',s_tib),('sixnine',s_sixnine),('vesp',s_vesp),('dole',s_dole),
('notall',s_notall),('spain',s_spain),('label',s_label),('empty',s_empty),('smash',s_smash),('peak',s_peak),('count',s_count),('aurel',s_aurel),
('end',s_end),('const',s_const),('afr2',s_afr2),('shrink',s_shrink),('still',s_still),('next',s_next)]
ST=[max(0,m[n][0]-.22) for n,_ in SHOTS];ST[0]=0
SECS=[v for k,v in CH.items() if k!='open']
def frame(t):
    i=max(j for j,a in enumerate(ST) if t>=a);t0=ST[i];t1=ST[i+1] if i+1<len(ST) else T;n,f=SHOTS[i]
    a,s=surf();c=C.Context(s);f(c,t-t0,cl((t-t0)/(t1-t0)),lambda q:(m[q][0]-t0) if q in m else 0);s.flush()
    im=cv2.multiply(a[:,:,:3].copy(),VIG,scale=1/255);im=cv2.add(im,GR[int(t*12)%5]);k=1
    for z in SECS:
        z=z-.3
        if z-.45<t<z+.4:k=min(k,(t-z)/.4 if t>=z else (z-t)/.45)
    k=min(k,cl((T-t)/1.2),cl(t/.25+.5))
    return im if k>=1 else cv2.convertScaleAbs(im,alpha=max(0,k))
if __name__=='__main__':
    if sys.argv[1]=='s':
        N=[]
        for x in sys.argv[3:]:
            if '+' in x:n_,d_=x.split('+');N.append(ST[[q[0] for q in SHOTS].index(n_)]+float(d_))
            else:N.append(float(x))
        ims=[cv2.resize(frame(x),(640,360),interpolation=cv2.INTER_AREA) for x in N]
        while len(ims)%3:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[1];pp=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-maxrate','9M','-bufsize','18M','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','tmp_'+os.path.basename(o)],stdin=subprocess.PIPE,cwd=os.path.dirname(os.path.abspath(o)))
        for i in range(a,b):pp.stdin.write(frame(i/30).tobytes())
        pp.stdin.close();assert pp.wait()==0;os.rename(os.path.join(os.path.dirname(os.path.abspath(o)),'tmp_'+os.path.basename(o)),o)
