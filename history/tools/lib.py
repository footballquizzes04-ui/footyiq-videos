from op import *
import op
tmj=json.load(open(os.environ.get('TIMING','job/t.json'))) if os.path.exists(os.environ.get('TIMING','job/t.json')) else dict(M={},ch={},T=0);M=tmj['M'];CH=tmj['ch'];TT=tmj['T']
HA='Homemade Apple'
GER=hx('6f7a6c');NAV=hx('26364f')
def rad(c,x,y,r,a,b,al=1):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*a,al);g.add_color_stop_rgba(1,*b,al);c.set_source(g)
def grad(c,y0,y1,*cs):
    g=C.LinearGradient(0,y0,0,y1);[g.add_color_stop_rgb(i/(len(cs)-1),*hx(k)) for i,k in enumerate(cs)];c.set_source(g)
def zoom(c,k,x=W/2,y=H/2): c.translate(x,y);c.scale(k,k);c.translate(-x,-y)
def char(c,kind,x,y,s,**kw):
    SK=dict(stagg=SK1,ike=SK2);sk={'maureen':hx('f7cdb0'),'operator':hx('efbf9c')}.get(kind,SK1)
    cap=None;c.save();c.translate(x,y+kw.get('bob',0));c.scale(s,s)
    if kind in('maureen','operator'):
        h=hx('7a3b22') if kind=='maureen' else hx('5b4226');c.move_to(-98,-60);c.curve_to(-130,-190,130,-190,98,-60);c.curve_to(128,10,120,70,96,92);c.curve_to(50,70,-50,70,-96,92);c.curve_to(-120,70,-128,10,-98,-60);c.close_path();shape(c,tuple(v*.85 for v in h))
    c.restore()
    col={'stagg':RAF,'ike':OLV,'maureen':hx('3f7a63'),'operator':hx('33486b'),'ger':GER,'rommel':hx('7b8069'),'navy':NAV,'met':hx('6b5a48'),'us':hx('7a6c48'),'soldier':hx('7a7048')}[kind]
    hair={'maureen':hx('7a3b22'),'operator':hx('5b4226'),'met':hx('8b8378'),'ike':hx('a08c70'),'ger':hx('b09866')}.get(kind,hx('3b2a20'))
    st={'stagg':'stagg','ike':'ike','maureen':'woman','operator':'woman'}.get(kind,'plain')
    person(c,x,y,s,sk if kind!='ike' else SK2,hair,col,st,**kw)
    c.save();c.translate(x,y+kw.get('bob',0));c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if kind in('ger','rommel','navy','us'):
        cc=tuple(v*.92 for v in col) if kind!='navy' else hx('e9e6da')
        c.move_to(-96,-112);c.curve_to(-150,-190,-60,-226,0,-222);c.curve_to(60,-226,150,-190,96,-112);c.close_path();shape(c,cc)
        c.move_to(-95,-118);c.curve_to(-40,-138,40,-138,95,-118);c.line_to(93,-88);c.curve_to(40,-108,-40,-108,-93,-88);c.close_path();shape(c,hx('2a3330') if kind!='us' else hx('4d4228'),6)
        c.move_to(-82,-92);c.curve_to(-40,-112,40,-112,82,-92);c.curve_to(50,-66,-50,-66,-82,-92);c.close_path();shape(c,hx('171b1f'),6)
        c.arc(0,-165,11,0,7);shape(c,hx('d8b25a'),5)
        if kind=='rommel':
            for d in(-1,1):c.save();c.translate(d*38,-146);c.scale(30,19);c.arc(0,0,1,0,7);c.restore();shape(c,hx('a9c0c4'),7)
    if kind=='soldier':
        c.move_to(-112,-84);c.curve_to(-118,-210,118,-210,112,-84);c.curve_to(60,-104,-60,-104,-112,-84);c.close_path();shape(c,hx('5e6240'));c.move_to(-84,-70);c.curve_to(-80,20,-40,66,0,70);c.curve_to(40,66,80,20,84,-70);c.set_source_rgb(*hx('3c3522'));c.set_line_width(7);c.stroke()
    if kind=='met':
        for d in(-1,1):c.arc(d*34+kw.get('look',0)*9,-42,25,0,7);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
        c.move_to(-9,-44);c.line_to(9,-44);c.stroke()
    if kind=='operator':
        c.arc(0,-60,104,math.pi*1.05,math.pi*1.95);c.set_source_rgb(*hx('20242c'));c.set_line_width(13);c.stroke()
        rrect(c,78,-78,38,66,14);shape(c,hx('2f3540'));rrect(c,-116,-78,38,66,14);shape(c,hx('2f3540'));c.move_to(96,-12);c.curve_to(90,40,60,46,36,42);c.set_source_rgb(*hx('20242c'));c.set_line_width(8);c.stroke();c.arc(32,41,9,0,7);c.fill()
    c.restore()
def handset(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrect(c,-20,-95,40,190,18);shape(c,hx('24272e'));rrect(c,-34,-122,62,52,20);shape(c,hx('2f333c'));rrect(c,-34,70,62,52,20);shape(c,hx('2f333c'));c.restore()
def sea(c,y,t,cols,amp=14,sp=1,n=6,h=None):
    h=h or H+60-y
    for i in range(n):
        k=i/n;yy=y+h*k**1.25;a=amp*(.35+1.3*k);c.move_to(-80,H+80);x=-80
        while x<=W+80:
            u=x/ (170+190*k);c.line_to(x,yy+a*(math.sin(u+t*sp*(1+.2*i)+i*1.9)+.5*math.sin(2.3*u-t*sp*.8+i)+.25*abs(math.sin(u*1.1+t*sp+i))));x+=22
        c.line_to(W+80,H+80);c.close_path();col=lerp(hx(cols[0]),hx(cols[1]),k);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgba(.85,.94,1,.13+.1*k);c.set_line_width(3+3*k);c.stroke()
def clouds(c,y,t,col,a=1,seed=1,sc=1,n=9):
    r=random.Random(seed)
    for i in range(n):
        x=(r.uniform(-200,W+200)+t*r.uniform(10,26))%(W+700)-350;yy=y+r.uniform(-90,90);s=r.uniform(.8,1.7)*sc
        c.new_path()
        for dx,dy,rr in((-120,10,62),(-50,-28,86),(44,-18,78),(118,14,56),(0,22,80)):c.new_sub_path();c.arc(x+dx*s,yy+dy*s,rr*s,0,7)
        k=r.uniform(.85,1.1);c.set_source_rgba(*(min(1,v*k) for v in col),a);c.fill()
def rain(c,t,n=150,a=.35,sl=-.32):
    r=random.Random(8);c.set_source_rgba(.8,.9,1,a);c.set_line_width(3)
    for i in range(n):
        x=r.uniform(0,W+500);v=r.uniform(1700,2500);y=(r.uniform(0,H)+t*v)%(H+200)-150;x=x+sl*y;l=r.uniform(38,80);c.move_to(x,y);c.line_to(x+sl*l,y+l)
    c.stroke()
def bolt(c,t,ts):
    for q in ts:
        k=1-(t-q)/.35
        if 0<k<=1:c.set_source_rgba(.85,.92,1,.5*k*(1 if int((t-q)*30)%3 else .35));c.paint()
def warship(c,x,y,s,tilt=0,col='33414d',flip=1):
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s*flip,s)
    c.rectangle(-60,-92,96,40);shape(c,hx('52636f'),6);c.rectangle(-30,-140,50,50);shape(c,hx('5d707d'),6);c.rectangle(-18,-124,26,12);c.set_source_rgb(*hx('ffd98a'));c.fill()
    for q in(-92,62):c.rectangle(q-18,-104 if q<0 else -96,32,50);shape(c,hx('46555f'),6)
    c.move_to(-4,-140);c.line_to(-4,-212);c.move_to(-26,-188);c.line_to(18,-188);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    for q,d in((118,1),(-140,-1)):rrect(c,q-24,-76,48,24,8);shape(c,hx('52636f'),6);c.move_to(q+d*22,-66);c.line_to(q+d*66,-78);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    c.move_to(-210,-54);c.line_to(232,-58);c.curve_to(214,-20,196,14,186,40);c.line_to(-186,40);c.curve_to(-204,10,-210,-20,-210,-54);c.close_path();shape(c,hx(col),8)
    c.move_to(-200,8);c.line_to(198,8);c.set_source_rgba(0,0,0,.25);c.set_line_width(7);c.stroke();c.restore()
def lcraft(c,x,y,s,tilt=0,men=True,sick=False):
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s,s)
    if men:
        for i in range(6):
            X=-105+i*40;c.arc(X,-60+(i%2)*6,17,0,7);shape(c,hx('a9c184') if sick else SK1,5);c.move_to(X-22,-62+(i%2)*6);c.curve_to(X-22,-96,X+22,-96,X+22,-62+(i%2)*6);c.close_path();shape(c,hx('5e6240'),5)
    c.rectangle(-178,-84,46,54);shape(c,hx('55636a'),6)
    c.move_to(-188,-44);c.line_to(132,-44);c.line_to(176,-76);c.line_to(160,38);c.line_to(-160,38);c.close_path();shape(c,hx('6b7a80'),7);c.move_to(132,-44);c.line_to(126,38);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();c.restore()
def biplane(c,x,y,s,t):
    c.save();c.translate(x,y);c.rotate(-.05+.03*math.sin(t*2));c.scale(s,s)
    c.move_to(130,0);c.curve_to(120,34,20,40,-160,-6);c.line_to(-160,-26);c.curve_to(0,-30,110,-34,130,0);c.close_path();shape(c,hx('7f8f96'),7)
    poly(c,[(-160,-20),(-196,-78),(-150,-72),(-124,-22)]);shape(c,hx('6b7b82'),6)
    for xx in(-34,52):c.move_to(xx,-92);c.line_to(xx,18);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    rrect(c,-66,-106,156,18,8);shape(c,hx('93a3a8'),6);rrect(c,-60,10,146,16,8);shape(c,hx('93a3a8'),6)
    rrect(c,-30,-72,72,34,14);shape(c,hx('4a565c'),6);c.save();c.translate(-38,-55);c.scale(6,44*abs(math.sin(t*40))+6);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.8,.9,.95,.6);c.fill();c.restore()
def hedgehog(c,x,y,s,a=1):
    c.save();c.translate(x,y);c.scale(s,s);c.push_group()
    for p in(((-52,0),(46,-92)),((52,0),(-46,-92)),((4,8),(-2,-104))):
        c.move_to(*p[0]);c.line_to(*p[1]);c.set_source_rgb(*INK);c.set_line_width(24);c.stroke();c.move_to(*p[0]);c.line_to(*p[1]);c.set_source_rgb(*hx('5d5148'));c.set_line_width(12);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
OB=[(250,640,.5),(560,628,.46),(900,645,.52),(1260,630,.47),(1620,642,.5),(400,715,.72),(780,735,.78),(1150,718,.72),(1500,740,.8),(1790,725,.74),(180,815,1),(640,838,1.08),(1080,825,1.02),(1400,842,1.1)]
def beach(c,t,tide=0,mood='fair',marks=0,amp=7,cl_=None,sun=True):
    C_={'fair':('8fc3dd','f6dfae'),'dawn':('4c6f97','f5b877'),'grey':('5f7280','a3adb0'),'storm':('333f4b','6d7a82')}[mood]
    grad(c,0,540,*C_);c.paint()
    if sun:glow(c,1420,400,420,(1,.9,.6),.8 if mood!='grey' else .25);c.arc(1420,400,64,0,7);c.set_source_rgb(1,.93,.7);(c.fill() if mood in('fair','dawn') else c.new_path())
    clouds(c,170,t,(1,1,.97) if mood=='fair' else hx({'dawn':'d89a80','grey':'808d94','storm':'4a5661'}[mood]),.8 if mood=='fair' else .95,4,1 if mood=='fair' else 1.5,5 if mood=='fair' else 11)
    sc={'fair':('3f87a6','5fa9bb'),'dawn':('3b6885','5d93a4'),'grey':('4a6572','6b8690'),'storm':('2d424f','4b6570')}[mood]
    grad(c,540,H,'e3cd98','c9aa70') if mood in('fair','dawn') else grad(c,540,H,'b7a888','94845f');c.rectangle(0,540,W,H);c.fill()
    r=random.Random(2);c.set_source_rgba(.4,.3,.15,.22)
    for i in range(90):c.rectangle(r.uniform(0,W),r.uniform(620,H),r.uniform(6,26),3)
    c.fill()
    wy=590+tide*320
    for x,y,s in OB:hedgehog(c,x,y,s)
    c.save();c.move_to(-50,538);c.line_to(W+50,538);x=W+50
    while x>=-50:c.line_to(x,wy+amp*(math.sin(x/130+t*1.5)+.6*math.sin(x/57-t)));x-=20
    c.close_path();g=C.LinearGradient(0,540,0,wy);g.add_color_stop_rgba(0,*hx(sc[0]),1);g.add_color_stop_rgba(1,*hx(sc[1]),.96 if tide<.1 else .93);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,1,1,.75);c.set_line_width(9);c.stroke()
    for i in range(7):
        yy=560+i*(wy-560)/7.5;c.move_to(-20,yy)
        for x in range(-20,W+40,40):c.line_to(x,yy+amp*.7*math.sin(x/90+t*1.2+i*2))
        c.set_source_rgba(1,1,1,.16);c.set_line_width(4);c.stroke()
    c.restore()
    if marks:
        for x,y,s in OB:
            if y<wy:c.save();c.translate(x,y);c.scale(s,s);c.set_dash([14,12]);poly(c,[(-58,8),(58,8),(52,-110),(-52,-110)]);c.set_source_rgba(*RED,marks);c.set_line_width(7);c.stroke();c.restore()
def calendar(c,t,cross={},circ={},dim={},x=520,y=150,icons={}):
    if x==520:x=414
    cw,chh=176,140
    c.save();c.translate(x-100,y-30);c.set_source_rgba(0,0,0,.35);c.rectangle(22,26,7*cw+60,5*chh+230);c.fill();c.rectangle(0,0,7*cw+60,5*chh+230);shape(c,hx('efe5cb'),8)
    c.rectangle(0,0,7*cw+60,112);shape(c,hx('a8322a'),8);text(c,'JUNE 1944',(7*cw+60)/2,80,74,CREAM,'Special Elite',sp=10,al='c')
    for i,n in enumerate('MTWTFSS'):text(c,n,30+cw*(i+.5),162,42,hx('6a5d48'),al='c')
    for d in range(1,31):
        k=d+2;cx=30+cw*(k%7);cy=190+chh*(k//7);c.rectangle(cx,cy,cw,chh);c.set_source_rgba(*INK,.55);c.set_line_width(3);c.stroke()
        text(c,str(d),cx+cw/2,cy+chh/2+24,64,INK,'Special Elite',a=1-.65*dim.get(d,0),al='c')
        q=cross.get(d,0)
        if q>0:
            c.set_source_rgba(*RED,.9);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);a=min(1,q*2);b=cl(q*2-1);c.move_to(cx+34,cy+24);c.line_to(cx+34+(cw-68)*a,cy+24+(chh-48)*a);c.stroke()
            if b>0:c.move_to(cx+cw-34,cy+24);c.line_to(cx+cw-34-(cw-68)*b,cy+24+(chh-48)*b);c.stroke()
        q=circ.get(d,0)
        if q>0:c.save();c.translate(cx+cw/2,cy+chh/2);c.rotate(-.12);c.scale(cw*.47,chh*.46);c.new_path();c.arc(0,0,1,-1.2,-1.2+q*6.6);c.restore();c.set_source_rgb(*hx('2f7a4f'));c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        if d in icons:icons[d](c,cx+cw/2,cy+chh/2)
    c.restore()
def wall(c,a='1b2a30',b='16222a'):
    c.set_source_rgb(*hx(a));c.paint();c.set_source_rgb(*hx(b));[c.rectangle(x,-50,7,1300) for x in range(-60,W+200,120)];c.fill()
def window(c,t,storm=0,x=560,y=90,w=800,h=800,ts=()):
    c.save();c.rectangle(x,y,w,h);c.clip()
    grad(c,y,y+h,*(('0c1a38','3c5f86') if not storm else ('0b1119','2a3946')));c.paint();r=random.Random(3)
    if not storm:
        for i in range(60):c.set_source_rgba(1,1,.9,.35+.35*math.sin(t*1.7+i));c.arc(r.uniform(x,x+w),r.uniform(y,y+h*.62),r.uniform(1.6,3.8),0,7);c.fill()
    else:clouds(c,y+150,t*4,hx('1c2732'),.95,5,1.3,10)
    sw=(18*math.sin(t*3)+10*math.sin(t*5.3)) if storm else 3*math.sin(t)
    c.move_to(x,y+h);c.line_to(x,y+h*.84);c.curve_to(x+w*.3,y+h*.74,x+w*.6,y+h*.9,x+w,y+h*.78);c.line_to(x+w,y+h);c.close_path();c.set_source_rgb(*hx('0a121b'));c.fill()
    for tx,s in((x+w*.18,1.1),(x+w*.78,1.4),(x+w*.9,1)):
        c.rectangle(tx-9,y+h*.62,18,h*.25);c.fill()
        for j in range(4):c.arc(tx+sw*(1+j*.3)*(1 if storm else .3)+(-1)**j*28*s,y+h*.66-j*34*s,54*s-j*5,0,7);c.fill()
    if storm:
        rain(c,t,170,.42);bolt(c,t,ts)
        for i in range(16):X=x+r.uniform(0,w);c.move_to(X,y+(r.uniform(0,h)+t*90)%h);c.rel_line_to(-4,46);c.set_source_rgba(.8,.9,1,.28);c.set_line_width(5);c.stroke()
    c.restore();c.set_source_rgb(*hx('4a3826'))
    for q in((x-26,y-26,w+52,30),(x-26,y+h-4,w+52,42),(x-26,y-26,30,h+60),(x+w-4,y-26,30,h+60),(x+w/2-11,y,22,h),(x,y+h*.46,w,18)):c.rectangle(*q)
    c.fill()
    for d,X in((1,x-90),(-1,x+w+90)):
        for i in range(5):
            s=(14*math.sin(t*2+i)) if storm else 0;c.move_to(X+d*i*30,y-60);c.curve_to(X+d*(i*30+44)+s,y+250,X+d*(i*30-16)+s,y+560,X+d*(i*32+14)+s,y+h+90);c.line_to(X+d*(i*32-24)+s,y+h+90);c.curve_to(X+d*(i*30-50)+s,y+560,X+d*i*30,y+250,X+d*(i*30-34),y-60);c.close_path();c.set_source_rgb(*hx(('6b2a28','5c2322')[i%2]));c.fill()
def office(c,t,storm=0,ike={},stg={},ts=()):
    blit(c,ROOM);c.rectangle(130,110,330,520);grad(c,110,630,*(('0c1a38','3c5f86') if not storm else ('0b1119','2a3946')));c.fill()
    c.save();c.rectangle(130,110,330,520);c.clip()
    if storm:rain(c,t,220,.5);bolt(c,t,ts)
    else:
        r=random.Random(3);c.set_source_rgba(1,1,.9,.7);[(c.arc(r.uniform(130,460),r.uniform(110,480),2.2,0,7),c.fill()) for _ in range(26)]
    c.restore();c.set_source_rgb(*hx('57422d'))
    for q in((116,96,358,16),(116,96,16,540),(458,96,16,540),(116,624,358,20),(288,110,12,520),(130,360,330,12)):c.rectangle(*q)
    c.fill();char(c,'stagg',660,400,.98,**{'look':.9,'brow':-2,'mouth':-.2,**stg});char(c,'ike',1200,420,.98,**{'look':-1,'brow':2,'mouth':-.4,**ike})
    glow(c,920,560,700,(1,.8,.45),.22);poly(c,[(250,760),(1670,760),(2050,1200),(-130,1200)]);shape(c,hx('51371f'),9);P=[(480,790),(1440,790),(1580,1010),(340,1010)];poly(c,P);shape(c,hx('e0d3b2'),6);c.save();poly(c,P);c.clip();c.set_source_rgba(.2,.3,.4,.5);c.set_line_width(5)
    for i in range(7):c.save();c.translate(1010,900);c.scale(1,.36);c.arc(0,0,60+i*62,0,7);c.restore();c.stroke()
    c.restore();back(c,330,850,1.15,hx('2c3c50'),hx('33241b'));back(c,1590,835,1.2,hx('4d4c33'),hx('6b5138'))
def close(c,kind,t,bg=('16384a','0f2430'),x=960,y=560,s=1.75,lamp=.16,**kw):
    rad(c,x,y,1200,hx(bg[0]),hx(bg[1]));c.paint();glow(c,x,y-60,720,(1,.75,.4),lamp);char(c,kind,x,y,s,blink=1 if (t+.9)%3.4<.12 else 0,**kw)
def barometer(c,x,y,r,v,t):
    glow(c,x,y,r*2,(1,.75,.4),.2);c.arc(x+12,y+20,r*1.14,0,7);c.set_source_rgba(0,0,0,.4);c.fill();c.arc(x,y,r*1.14,0,7);shape(c,hx('8a6a35'),9);c.arc(x,y,r,0,7);shape(c,hx('efe3c6'),8)
    A=lambda q:math.radians(-125+250*q)
    for i in range(51):
        an=A(i/50);l=.84 if i%5==0 else .89;c.move_to(x+math.sin(an)*r*l,y-math.cos(an)*r*l);c.line_to(x+math.sin(an)*r*.95,y-math.cos(an)*r*.95);c.set_source_rgb(*INK);c.set_line_width(6 if i%5==0 else 3);c.stroke()
    for q,n in((.06,'STORMY'),(.29,'RAIN'),(.5,'CHANGE'),(.71,'FAIR'),(.94,'VERY DRY')):
        an=A(q);c.save();c.translate(x+math.sin(an)*r*.66,y-math.cos(an)*r*.66);c.rotate(an if abs(an)<1.6 else an*.6);text(c,n,0,r*.04,r*.115,hx('9d2a22') if q<.1 else INK,'Special Elite',al='c');c.restore()
    an=A(v+.004*math.sin(t*9));c.save();c.translate(x,y);c.rotate(an);poly(c,[(-r*.035,r*.2),(0,-r*.8),(r*.035,r*.2)]);c.set_source_rgb(*RED);c.fill();c.restore();c.arc(x,y,r*.07,0,7);shape(c,hx('8a6a35'),6)
def phone(c,x,y,s,ring,t):
    j=math.sin(t*75)*ring;c.save();c.translate(x+j*5,y);c.rotate(j*.016);c.scale(s,s)
    c.move_to(-150,130);c.curve_to(-140,10,-90,-40,-70,-70);c.line_to(70,-70);c.curve_to(90,-40,140,10,150,130);c.close_path();shape(c,hx('22252c'),9)
    c.arc(0,42,62,0,7);shape(c,hx('d9cfb4'),7)
    for i in range(10):a=-2.2+i*.5;c.arc(math.cos(a)*42,42+math.sin(a)*42,10,0,7);shape(c,hx('22252c'),3)
    c.restore();c.save();c.translate(x+j*9,y-95*s-abs(j)*14);c.rotate(math.pi/2+j*.05);handset(c,0,0,s*1.35,0);c.restore()
    if ring:
        for d in(-1,1):
            for i in range(3):c.arc(x,y-90*s,(230+i*60)*s,*((-.45,.2) if d>0 else (math.pi-.2,math.pi+.45)));c.set_source_rgba(*AMB,.85-.25*i);c.set_line_width(11);c.stroke()
def lighthouse(c,t,mode='night',x=1280,win=False):
    grad(c,0,H,*{'night':('0b1730','38587c'),'storm':('10171f','33424e'),'dusk':('2a3f63','d98f6a')}[mode]);c.paint();r=random.Random(5)
    if mode!='storm':
        for i in range(70):c.set_source_rgba(1,1,.9,(.35+.3*math.sin(t*2+i))*(1 if mode=='night' else .4));c.arc(r.uniform(0,W),r.uniform(0,520),r.uniform(1.4,3.4),0,7);c.fill()
    clouds(c,230,t*(3 if mode=='storm' else 1),hx({'night':'20344f','storm':'1d2731','dusk':'8d6272'}[mode]),.9,6,1.4,9 if mode=='storm' else 5)
    a=t*.9;c.save();c.translate(x,352)
    for q in(0,math.pi):
        w=math.cos(a+q);g=C.LinearGradient(0,0,w*1500,0);g.add_color_stop_rgba(0,1,.95,.7,.55);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);poly(c,[(0,-9),(w*1500,-150*abs(w)-20),(w*1500,150*abs(w)+20),(0,9)]);c.fill()
    c.restore();sea(c,690,t,('1c3850','2d5670') if mode!='storm' else ('1b2c38','34505e'),9 if mode!='storm' else 26,1.2 if mode!='storm' else 2.2)
    c.move_to(x-560,H);c.curve_to(x-420,860,x-330,780,x-180,762);c.line_to(x+260,750);c.curve_to(x+420,760,x+560,700,W+200,690);c.line_to(W+200,H+50);c.line_to(x-560,H+50);c.close_path();shape(c,hx('26352f'),8)
    c.rectangle(x-170,640,340,130);shape(c,hx('c9c1ac'),8);poly(c,[(x-190,640),(x+190,640),(x+150,580),(x-150,580)]);shape(c,hx('5d4a40'),8)
    for q in(-118,66):c.rectangle(x+q,676,52,52);shape(c,hx('ffd27a'),6)
    poly(c,[(x-52,600),(x+52,600),(x+40,396),(x-40,396)]);shape(c,hx('e8e2d2'),8);c.rectangle(x-56,380,112,20);shape(c,hx('a8322a'),7);c.rectangle(x-32,324,64,58);shape(c,hx('ffe9a8'),7);c.move_to(x-42,326);c.curve_to(x-30,280,x+30,280,x+42,326);c.close_path();shape(c,hx('a8322a'),7);glow(c,x,352,150,(1,.95,.7),.6)
def paper(c,x,y,w,h,rot=0,col='efe5cb'):
    c.translate(x,y);c.rotate(rot);c.rectangle(-w/2+16,-h/2+20,w,h);c.set_source_rgba(0,0,0,.35);c.fill();c.rectangle(-w/2,-h/2,w,h);shape(c,hx(col),6)
def desk(c,t=0):
    c.set_source_rgb(*hx('3b2818'));c.paint();c.set_source_rgba(0,0,0,.16);c.set_line_width(5)
    for i in range(14):
        c.move_to(-20,i*84+20);[c.line_to(x,i*84+20+9*math.sin(x/210+i*2)) for x in range(0,W+80,60)]
    c.stroke();glow(c,960,420,1100,(1,.8,.5),.3)
def chart(c,t,cam,lows,depth=1,base=1,a=.8,high=None,warp=.0):
    z=cam[0];img=PM.view(cam)
    if base<1:img=cv2.addWeighted(img,base,np.full_like(img,(58,48,40,255)),1-base,0)
    blit(c,img);x,y=gx,gy;p=1014+(x-900)*.002+1.3*np.sin(x/210+t*.35)*np.cos(y/170-t*.2)
    for lo,la,dd,rx,ry in lows:
        X,Y=PM.p(lo,la);X=X*z+cam[1];Y=Y*z+cam[2];u,v=(x-X)/(rx*z/.6),(y-Y)/(ry*z/.6);p=p-dd*depth*np.exp(-(u*u+v*v+.3*u*v)**.8)
    if high:
        X,Y=PM.p(high[0],high[1]);X=X*z+cam[1];Y=Y*z+cam[2];p=p+high[2]*np.exp(-(((x-X)/(high[3]))**2+((y-Y)/(high[3]*.8))**2))
    cg=contour_generator(gx[0],gy[:,0],p);c.set_line_join(C.LINE_JOIN_ROUND)
    for i,l in enumerate(np.arange(956,1044,4)):
        for q in cg.lines(float(l)):
            if len(q)>2:poly(c,q.tolist(),False);c.set_source_rgba(*hx('31506b'),a);c.set_line_width(3.2*(1.7 if i%4==0 else 1));c.stroke()
def pt(cam,lo,la,M_=None): X,Y=(M_ or PM).p(lo,la);return X*cam[0]+cam[1],Y*cam[0]+cam[2]
def arrow(c,pts,col,w,dash=None,a=1):
    if len(pts)<3:return
    poly(c,pts,False);c.set_source_rgba(*col,a);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_dash(dash or []);c.stroke();c.set_dash([])
    (p,q),(x,y)=pts[max(0,len(pts)-4)],pts[-1];c.save();c.translate(x,y);c.rotate(math.atan2(y-q,x-p));poly(c,[(w*2.8,0),(-w,-w*2),(-w,w*2)]);c.fill();c.restore()
def curve(a,b,m,k,n=50): return [tuple((1-u)**2*a[i]+2*u*(1-u)*m[i]+u*u*b[i] for i in(0,1)) for u in (j/n for j in range(int(n*k)+1))]
def clab(c,s,x,y,size=36,a=1,col='35485a',sp=8): text(c,s,x,y,size,hx(col),a=a,sp=sp,al='c')
def big(c,s,y,size,a,col=CREAM,font='Special Elite'): text(c,s,W/2,y,size,col,font,a=a,sp=4,al='c')
