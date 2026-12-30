import os
import numpy as np, cairocffi as C, cv2, json, math, random, subprocess, sys, os
from contourpy import contour_generator
W,H,FPS=1920,1080,30
_D=os.path.dirname(os.path.abspath(__file__));tm=json.load(open(os.path.join(_D,'op_timing.json')));S,E,T=tm['S'],tm['E'],tm['T']
INK=(.055,.075,.11);CREAM=(.94,.89,.78);RED=(.86,.22,.18);AMB=(1,.74,.28)
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def cl(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def seg(t,a,b): return ease((t-a)/(b-a))
def pop(t,a,d=.35):
    x=cl((t-a)/d); return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def surf(w=W,h=H):
    a=np.zeros((h,w,4),np.uint8); s=C.ImageSurface.create_for_data(memoryview(a).cast("B"),C.FORMAT_ARGB32,w,h); return a,s
def text(c,s,x,y,size,col,font='Barlow Condensed SemiBold',a=1,sp=0,al='l',n=None):
    c.select_font_face(font);c.set_font_size(size)
    w=sum(c.text_extents(ch)[4]+sp for ch in s)-sp
    if al=='c':x-=w/2
    if al=='r':x-=w
    c.set_source_rgba(*col,a)
    for i,ch in enumerate(s):
        if n is not None and i>=n:break
        c.move_to(x,y);c.show_text(ch);x+=c.text_extents(ch)[4]+sp
    return w
def shape(c,f,lw=7,col=INK):
    c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(lw);c.stroke()
def poly(c,p,close=True):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
    if close:c.close_path()
def rrect(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.35);g.add_color_stop_rgba(1,*col,0)
    c.set_source(g);c.arc(x,y,r,0,7);c.fill()
# ---------- maps
GEO=json.load(open(os.path.join(_D,'c.json')))
def my(lat): return math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2)))
class Map:
    def __init__(s,lo0,lo1,la0,la1,w,style):
        s.k=w/(lo1-lo0);s.lo0=lo0;s.y1=my(la1);s.w=w;s.h=int((my(la1)-my(la0))*s.k)
        a,sf=surf(s.w,s.h);c=C.Context(sf);dark=style=='dark'
        if dark:
            g=C.LinearGradient(0,0,0,s.h);g.add_color_stop_rgb(0,*hx('102a3d'));g.add_color_stop_rgb(1,*hx('0b1d2e'));c.set_source(g)
        else:c.set_source_rgb(*hx('f0e2bd'))
        c.paint()
        c.set_source_rgba(*((.5,.7,.85,.10) if dark else (.2,.3,.4,.16)));c.set_line_width(2)
        st=.5 if dark else 5
        for i in range(-40,60):
            x=s.p(i*st,50)[0];c.move_to(x,0);c.line_to(x,s.h)
        for i in range(60,150):
            la=i*st
            if 30<la<75:y=s.p(0,la)[1];c.move_to(0,y);c.line_to(s.w,y)
        c.stroke()
        def land():
            for f in GEO:
                G=f['g'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
                for po in P:
                    for r in po:
                        q=[s.p(*z) for z in r]
                        if max(z[0] for z in q)<-50 or min(z[0] for z in q)>s.w+50 or max(z[1] for z in q)<-50 or min(z[1] for z in q)>s.h+50:continue
                        poly(c,q)
        c.set_line_join(C.LINE_JOIN_ROUND)
        for lw,al in((110,.05),(74,.07),(40,.09)) if dark else ((36,.06),(20,.08)):
            land();c.set_source_rgba(*((.45,.75,.9,al) if dark else (.2,.35,.45,al)));c.set_line_width(lw);c.stroke()
        land();c.set_source_rgb(*(hx('86a5b5') if dark else hx('35485a')));c.set_line_width(8 if dark else 6);c.stroke()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD);lc=hx('2b4152') if dark else hx('c9b384')
        land();c.set_source_rgb(*lc);c.fill_preserve();c.set_line_width(1.6);c.stroke()
        c.save();land();c.clip();c.set_source_rgba(*((1,1,1,.035) if dark else (.2,.15,.05,.06)));c.set_line_width(3)
        for i in range(-s.h,s.w,18):c.move_to(i,0);c.line_to(i+s.h,s.h)
        c.stroke();c.restore()
        s.img=a[:,:,:].copy()
    def p(s,lo,la): return ((lo-s.lo0)*s.k,(s.y1-my(la))*s.k)
    def cam(s,lo,la,z):
        x,y=s.p(lo,la);return z,W/2-x*z,H/2-y*z
    def view(s,cam):
        z,tx,ty=cam;return cv2.warpAffine(s.img,np.float32([[z,0,tx],[0,z,ty]]),(W,H),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def lerp(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
random.seed(5)
PORT=[(-.98,50.64),(-1.35,50.5),(-2.42,50.5),(-4.05,50.25),(-3.5,50.28),(0.2,50.7)]
BEACH=[(-1.12,49.46),(-.88,49.42),(-.6,49.4),(-.45,49.38),(-.28,49.36)]
SHIPS=[]
for i in range(78):
    a=PORT[random.choices(range(6),[26,18,14,8,8,8])[0]];b=BEACH[i%5];m=(-1.0+random.uniform(-.22,.22),50.28+random.uniform(-.1,.1))
    if a[0]<-2:m=(-1.6+random.uniform(-.2,.2),50.15+random.uniform(-.1,.1))
    j=lambda s:random.uniform(-s,s)
    SHIPS.append((( a[0]+j(.09),a[1]+j(.05)),m,(b[0]+j(.1),b[1]+j(.04)),random.uniform(-.12,.06)))
def sp(s,u):
    a,m,b,_=s;u=cl(u);v=1-u;return tuple(v*v*a[i]+2*u*v*m[i]+u*u*b[i] for i in(0,1))
def ships(c,M,cam,u,size,col,live=1,al=1):
    z,tx,ty=cam
    for s in SHIPS:
        k=cl(u*(1+s[3])+s[3]*.3+.02,0,.985);p=M.p(*sp(s,k));q=M.p(*sp(s,k+.012));x,y=p[0]*z+tx,p[1]*z+ty
        if not(-60<x<W+60 and -60<y<H+60):continue
        an=math.atan2(q[1]-p[1],q[0]-p[0]);c.save();c.translate(x,y);glow(c,0,0,size*2.2,col,.5*al);c.rotate(an);c.scale(size/10,size/10)
        if live:
            g=C.LinearGradient(-8,0,-46,0);g.add_color_stop_rgba(0,.85,.95,1,.5*al);g.add_color_stop_rgba(1,.85,.95,1,0);c.set_source(g);poly(c,[(-6,-2),(-46,-9),(-46,9),(-6,2)]);c.fill()
        c.move_to(13,0);c.curve_to(5,-5,-4,-5,-10,-4);c.line_to(-10,4);c.curve_to(-4,5,5,5,13,0);c.set_source_rgba(*col,al);c.fill()
        c.set_source_rgba(.1,.1,.12,.7*al);c.rectangle(-5,-1.8,7,3.6);c.fill();c.restore()
def label(c,M,cam,s,lo,la,size,a=1,col=CREAM):
    z,tx,ty=cam;x,y=M.p(lo,la);text(c,s,x*z+tx,y*z+ty,size,col,a=a*.85,sp=size*.28,al='c')
def stamp(c,s,x,y,size,col,k,rot=-.05,bg=None):
    if k<=0:return
    sc=1+1.2*(1-min(1,k))**2
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sc,sc);c.push_group()
    c.select_font_face('Special Elite');c.set_font_size(size);w=sum(c.text_extents(h)[4]+size*.06 for h in s)
    c.set_source_rgb(*col);c.set_line_width(size*.075);rrect(c,-w/2-size*.45,-size*.85,w+size*.9,size*1.35,size*.12)
    if bg:c.set_source_rgba(*bg,.92);c.fill_preserve();c.set_source_rgb(*col)
    c.stroke()
    text(c,s,0,size*.17,size,col,'Special Elite',sp=size*.06,al='c');c.pop_group_to_source();c.paint_with_alpha(min(1,k*1.5));c.restore()
def tag(c,a,b,x,y,t,t0,t1=1e9):
    k=seg(t,t0,t0+.4)*(1-seg(t,t1,t1+.3))
    if k<=0:return
    c.save();c.translate(-40*(1-k),0);c.select_font_face('Special Elite');c.set_font_size(74);w1=c.text_extents(a)[4];c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(34);w2=c.text_extents(b)[4]+4*len(b)
    c.new_path();c.rectangle(x,y-72,max(w1,w2)+66,132);c.set_source_rgba(.03,.05,.08,.72*k);c.fill();c.set_source_rgba(*RED,k);c.rectangle(x,y-72,9,132);c.fill()
    text(c,a,x+32,y,74,CREAM,'Special Elite',a=k,n=int((t-t0)*26));text(c,b,x+34,y+46,34,(.72,.8,.85),a=k*seg(t,t0+.4,t0+.8),sp=4);c.restore()
# ---------- people
def person(c,x,y,s,skin,hair,coat,style,look=0,bob=0,brow=0,blink=0,mouth=0,light=1,bare=False):
    c.save();c.translate(x,y+bob);c.scale(s,s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    sh=lambda f,k=1:tuple(v*k for v in f)
    c.move_to(-175,660);c.curve_to(-185,150,-160,95,-58,62);c.line_to(58,62);c.curve_to(160,95,185,150,175,660);c.close_path();shape(c,coat)
    c.move_to(95,82);c.curve_to(160,100,185,160,172,420);c.line_to(110,420);c.curve_to(125,250,120,150,95,82);c.close_path();c.set_source_rgba(0,0,0,.2);c.fill()
    poly(c,[(-42,30),(42,30),(40,85),(0,120),(-40,85)]);shape(c,sh(skin,.86))
    if style=='woman':
        c.move_to(-62,62);c.curve_to(-40,190,40,190,62,62);c.line_to(40,55);c.line_to(0,110);c.line_to(-40,55);c.close_path();shape(c,hx('efe6d2'),6);c.move_to(0,160);c.line_to(0,420);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();[(c.arc(14,yy,7,0,7),shape(c,hx('efe6d2'),4)) for yy in(200,265,330)]
    else:_kit(c,coat,style)
    _rest(c,skin,hair,coat,style,look,brow,blink,mouth)
def _kit(c,coat,style):
    sh=lambda f,k=1:tuple(v*k for v in f)
    poly(c,[(-58,60),(-32,52),(0,118),(-26,150)]);shape(c,hx('d8d6c4') if style!='ike' else hx('b9ab82'),6);poly(c,[(58,60),(32,52),(0,118),(26,150)]);shape(c,hx('d8d6c4') if style!='ike' else hx('b9ab82'),6)
    poly(c,[(-15,112),(15,112),(21,235),(0,262),(-21,235)]);shape(c,hx('20252f') if style!='ike' else hx('4a4228'),6)
    for d in(-1,1):
        poly(c,[(d*60,60),(d*30,150),(d*18,268),(d*70,190),(d*96,140)]);shape(c,sh(coat,1.14),6)
    c.move_to(0,268);c.line_to(0,420);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    for yy in(305,365):c.arc(13,yy,7,0,7);shape(c,hx('d8b25a'),4)
    for d in(-1,1):rrect(c,d*98-36,225,72,66,6);shape(c,sh(coat,.94),5);c.move_to(d*98-36,244);c.line_to(d*98,256);c.line_to(d*98+36,244);c.stroke()
    if style in('woman','plain'):pass
    elif style=='stagg':
        for d in(-1,1):
            c.save();c.translate(d*118,98);c.rotate(d*.42);rrect(c,-40,-11,80,24,5);shape(c,sh(coat,.8),5);c.set_source_rgb(*hx('a9c4d6'));[c.rectangle(d*8+i*9-12,-8,4,18) for i in range(4)];c.fill();c.restore()
    else:
        for d in(-1,1):
            c.save();c.translate(d*116,98);c.rotate(d*.42)
            for i in range(4):
                c.save();c.translate(-27+i*18,0);poly(c,[(7*(1 if j%2==0 else .42)*math.sin(j*math.pi/5),-7*(1 if j%2==0 else .42)*math.cos(j*math.pi/5)) for j in range(10)]);c.set_source_rgb(*hx('e7dfc8'));c.fill();c.restore()
            c.restore()
def _rest(c,skin,hair,coat,style,look,brow,blink,mouth):
    sh=lambda f,k=1:tuple(v*k for v in f)
    for d in(-1,1):c.save();c.translate(d*91,-48);c.scale(17,25);c.arc(0,0,1,0,7);c.restore();shape(c,sh(skin,.92),6)
    c.move_to(-88,-70);c.curve_to(-92,-165,92,-165,88,-70);c.curve_to(92,10,52,62,0,62);c.curve_to(-52,62,-92,10,-88,-70);c.close_path();shape(c,skin)
    c.save();c.move_to(40,-140);c.curve_to(95,-120,92,-60,86,-40);c.curve_to(80,20,45,60,0,62);c.curve_to(50,30,66,-40,40,-140);c.close_path();c.set_source_rgba(.3,.1,.05,.16);c.fill();c.restore()
    if style!='ike':
        c.move_to(-91,-52);c.curve_to(-112,-150,-50,-186,20,-176);c.curve_to(88,-170,108,-110,91,-52);c.curve_to(84,-80,78,-100,58,-112);c.curve_to(10,-104,-40,-112,-58,-122);c.curve_to(-76,-100,-84,-80,-91,-52);c.close_path();shape(c,hair)
        c.move_to(-40,-160);c.curve_to(0,-150,40,-150,62,-135);c.set_source_rgba(1,1,1,.13);c.set_line_width(7);c.stroke()
    else:
        for d in(-1,1):c.move_to(d*90,-40);c.curve_to(d*104,-90,d*90,-118,d*70,-128);c.curve_to(d*76,-95,d*80,-70,d*78,-48);c.close_path();shape(c,hair,6)
    c.set_source_rgb(*INK)
    for d in(-1,1):
        c.save();c.translate(d*34+look*9,-42);c.scale(9,max(1.2,13*(1-blink)));c.arc(0,0,1,0,7);c.restore();c.fill()
        c.move_to(d*34+look*9-17,-74+brow*d*-d*0-brow*(1 if d<0 else 1)+(5*brow if 0 else 0));c.line_to(d*34+look*9+17,-74-brow);c.set_line_width(9);c.stroke()
    c.move_to(look*12,-34);c.curve_to(look*12-14,-4,look*12-10,0,look*12+6,0);c.set_line_width(6);c.stroke()
    c.move_to(-21+look*9,28);c.curve_to(-8+look*9,28+mouth*6,10+look*9,28+mouth*6,21+look*9,28);c.set_line_width(7);c.stroke()
    c.restore()
def back(c,x,y,s,coat,hair,bob=0):
    c.save();c.translate(x,y+bob);c.scale(s,s)
    c.move_to(-210,430);c.curve_to(-215,150,-170,90,-60,60);c.line_to(60,60);c.curve_to(170,90,215,150,210,430);c.close_path();shape(c,coat,8)
    rrect(c,-40,10,80,70,10);shape(c,tuple(v*.55 for v in hx('e0a880')),7)
    c.move_to(-90,-60);c.curve_to(-95,-170,95,-170,90,-60);c.curve_to(90,10,50,44,0,44);c.curve_to(-50,44,-90,10,-90,-60);c.close_path();shape(c,hair,8);c.restore()
SK1,SK2=hx('f0bd95'),hx('ecb48c');RAF=hx('56708a');OLV=hx('6a6a45')
# ---------- weather field
gx,gy=np.meshgrid(np.linspace(-80,W+80,120),np.linspace(-80,H+80,70))
def isobars(c,low,depth,col,a,lw=3,t=0,extra=True):
    x,y=gx,gy;p=1012+(x-900)*.004-(y-600)*-.006
    dx,dy=(x-low[0])/330,(y-low[1])/250;p=p-depth*np.exp(-(dx*dx+dy*dy+.35*dx*dy)**.8)
    p+=9*np.exp(-(((x-380)/520)**2+((y-1050)/380)**2))-9*np.exp(-(((x-120)/260)**2+((y-250)/230)**2))+1.3*np.sin(x/210+t*.35)*np.cos(y/170-t*.2)
    cg=contour_generator(gx[0],gy[:,0],p);c.set_line_join(C.LINE_JOIN_ROUND)
    for i,l in enumerate(np.arange(960,1032,4)):
        for q in cg.lines(float(l)):
            if len(q)>2:poly(c,q.tolist(),False);c.set_source_rgba(*col,a);c.set_line_width(lw*(1.7 if i%4==0 else 1));c.stroke()
# ---------- static art
DM=Map(-6.9,3.1,48.0,52.1,4600,'dark');PM=Map(-32,30,30,71.5,3200,'paper')
def room_bg():
    a,s=surf();c=C.Context(s);c.set_source_rgb(*hx('1b2a30'));c.paint()
    c.set_source_rgb(*hx('16222a'));[c.rectangle(x,0,6,760) for x in range(0,W,120)];c.fill()
    c.set_source_rgb(*hx('2a2119'));c.rectangle(0,620,W,460);c.fill();c.set_source_rgb(*hx('3a2d20'));c.rectangle(0,606,W,18);c.fill()
    # wall chart
    rrect(c,850,90,700,430,4);shape(c,hx('3a2d20'),8);m=PM.view(PM.cam(-3,53,.28))
    o=m[270:810,560:1360].copy();o[:,:,3]=255;ms=C.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(o)).cast("B"),C.FORMAT_ARGB32,800,540)
    c.save();c.translate(872,112);c.scale(656/800,386/540);c.set_source_surface(ms);c.paint();c.set_source_rgba(.05,.1,.15,.45);c.paint();c.restore()
    return a
ROOM=room_bg()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.68))**2
VIG=np.repeat((255*np.clip(1.06-.62*d,.2,1)).astype(np.uint8)[:,:,None],3,2)
rg=np.random.default_rng(2);GR=[np.repeat(np.clip(rg.normal(6,2.6,(H//2,W//2)),0,30).astype(np.uint8).repeat(2,0).repeat(2,1)[:,:,None],3,2) for _ in range(5)]
def blit(c,img):
    s=C.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)).cast("B"),C.FORMAT_ARGB32,W,H);c.set_source_surface(s);c.paint()
def clock(c,x,y,r,t,hm=(4,15.2)):
    c.new_path()
    glow(c,x,y,r*2.3,(1,.75,.4),.28);c.arc(x+10,y+18,r*1.12,0,7);c.set_source_rgba(0,0,0,.4);c.fill()
    c.arc(x,y,r*1.12,0,7);shape(c,hx('5a3d24'),9);c.arc(x,y,r,0,7);shape(c,hx('efe3c6'),8)
    for i in range(60):
        an=i*math.pi/30;l=.86 if i%5 else .8;c.move_to(x+math.sin(an)*r*l,y-math.cos(an)*r*l);c.line_to(x+math.sin(an)*r*.93,y-math.cos(an)*r*.93);c.set_source_rgb(*INK);c.set_line_width(4 if i%5 else 11);c.stroke()
    for i in range(1,13):
        an=i*math.pi/6;text(c,str(i),x+math.sin(an)*r*.66,y-math.cos(an)*r*.66+r*.065,r*.19,INK,'Special Elite',al='c')
    def hand(an,l,w,col):
        c.save();c.translate(x,y);c.rotate(an);poly(c,[(-w/2,r*.12),(-w*.32,-r*l),(w*.32,-r*l),(w/2,r*.12)]);c.set_source_rgb(*col);c.fill();c.restore()
    sec=math.floor(t-.2)+pop((t-.2)%1,0,.14)
    hand((hm[0]+hm[1]/60)*math.pi/6,.46,r*.075,INK);hand(hm[1]*math.pi/30,.72,r*.05,INK);hand((sec+2)*math.pi/30,.8,r*.018,RED);c.arc(x,y,r*.045,0,7);c.set_source_rgb(*RED);c.fill()
# ---------- shots
def A(c,t):
    z=1+.07*t/7.4;c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2-18*t/7,-H/2)
    c.set_source_rgb(*hx('1b2a30'));c.paint();c.set_source_rgb(*hx('16222a'));[c.rectangle(x,-50,7,1300) for x in range(-60,W+200,120)];c.fill()
    # window, calm night
    c.rectangle(170,120,560,700);g=C.LinearGradient(0,120,0,820);g.add_color_stop_rgb(0,*hx('0c1a38'));g.add_color_stop_rgb(1,*hx('3c5f86'));c.set_source(g);c.fill()
    r=random.Random(3)
    for i in range(46):
        x,y=r.uniform(180,720),r.uniform(130,560);c.set_source_rgba(1,1,.9,.35+.35*math.sin(t*1.7+i));c.arc(x,y,r.uniform(1.5,3.4),0,7);c.fill()
    c.move_to(170,820);c.curve_to(240,690,330,740,400,715);c.curve_to(500,660,600,730,730,690);c.line_to(730,820);c.close_path();c.set_source_rgb(*hx('0c1520'));c.fill()
    for x,s in((250,1),(590,1.25),(660,.9)):c.arc(x,715,52*s,0,7);c.fill()
    c.set_source_rgb(*hx('4a3826'))
    for q in((150,100,600,26),(150,806,600,34),(150,100,26,730),(724,100,26,730),(440,100,20,730),(150,440,600,16)):c.rectangle(*q)
    c.fill()
    for d,x in((1,120),(-1,780)):
        for i in range(4):
            c.move_to(x+d*i*28,70);c.curve_to(x+d*(i*28+44),300,x+d*(i*28-16),600,x+d*(i*30+14),880);c.line_to(x+d*(i*30-24),880);c.curve_to(x+d*(i*28-50),600,x+d*i*28,300,x+d*(i*28-30),70);c.close_path();c.set_source_rgb(*hx(('6b2a28','5c2322')[i%2]));c.fill()
    clock(c,1270,470,300,t);c.identity_matrix()
    tag(c,'4 JUNE 1944','SOUTHWICK HOUSE, ENGLAND',110,950,t,S[1]+.1)
def route(c,M,cam,k):
    z,tx,ty=cam
    for s0,s1,m in(((-1.25,50.6),(-.75,49.45),(-.85,50.05)),((-2.4,50.45),(-1.1,49.5),(-1.75,50.05)),((-4,50.15),(-1.25,49.6),(-2.4,50.1))):
        pts=[]
        for i in range(int(60*k)+1):
            u=i/60;v=1-u;pts.append(M.p(*(v*v*s0[j]+2*u*v*m[j]+u*u*s1[j] for j in(0,1))))
        pts=[(x*z+tx,y*z+ty) for x,y in pts]
        if len(pts)<2:continue
        poly(c,pts,False);c.set_source_rgba(*RED,.95);c.set_line_width(12);c.set_dash([30,18]);c.stroke();c.set_dash([])
        (x0,y0),(x1,y1)=pts[-2],pts[-1];an=math.atan2(y1-y0,x1-x0);c.save();c.translate(x1,y1);c.rotate(an);poly(c,[(34,0),(-14,-24),(-14,24)]);c.set_source_rgb(*RED);c.fill();c.restore()
def BC(c,t):
    k=seg(t,12.1,14.2);cam=DM.cam(*lerp(lerp((-1.6,50.0),(-1.5,49.98),cl((t-7.4)/5)),(-1.45,50.5),k),.56+.03*(t-7.4)/5+.5*k+.03*max(0,t-14))
    blit(c,DM.view(cam));al=1-k
    label(c,DM,cam,'ENGLAND',-1.6,51.02,66,al);label(c,DM,cam,'FRANCE',.2,48.72,66,al);label(c,DM,cam,'NORMANDY',-.55,49.05,40,al*seg(t,8.6,9.1),AMB)
    if al>0:c.push_group();route(c,DM,cam,seg(t,8.1,10.2));c.pop_group_to_source();c.paint_with_alpha(al)
    stamp(c,'INVASION: 5 JUNE',1390,560,88,CREAM,cl((t-11.05)/.16)*(1-seg(t,12.1,12.4)),-.04,hx('b5312a'))
    a=seg(t,12.4,12.9);ships(c,DM,cam,.04+.055*max(0,t-12.4),15,AMB,1,a)
def D(c,t):
    z=1.02+.10*seg(t,16,20.3);c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2+10,-H/2+10*z);blit(c,ROOM)
    op=seg(t,15.35,15.9)
    c.rectangle(130,110,330,520);c.set_source_rgb(*hx('e9b566') if op>0 else hx('3a2d20'));c.fill()
    if op>0:
        c.rectangle(130,110,330,520);c.set_source_rgba(.1,.08,.06,1-op);c.fill()
        g=C.LinearGradient(300,0,1100,0);g.add_color_stop_rgba(0,1,.78,.42,.34*op);g.add_color_stop_rgba(1,1,.78,.42,0);c.set_source(g);poly(c,[(460,110),(1250,-60),(1250,1100),(460,640)]);c.fill()
    pw=180*(1-op)+26;c.move_to(130,110);c.line_to(130+330*(1-op)+20*op,110-26*op);c.line_to(130+330*(1-op)+20*op,630+40*op);c.line_to(130,630);c.close_path();shape(c,hx('4c3826'),8)
    c.rectangle(118,96,354,14);c.rectangle(118,96,14,536);c.rectangle(460,96,14,536);c.set_source_rgb(*hx('57422d'));c.fill()
    # man walks in
    wk=seg(t,15.75,18.0);walking=.02<wk<.98;x=lerp((240,),(640,),wk)[0]
    if op>.3:
        person(c,x,400,.98,SK1,hx('3b2a20'),RAF,'stagg',look=1*wk,bob=-9*abs(math.sin((t-15.75)*math.pi*2)) if walking else 0,brow=-2,mouth=-.3)
        # rolled chart
        c.save();c.translate(x+110,670);c.rotate(-.5);rrect(c,-120,-26,240,52,20);shape(c,hx('e6dabd'),7);c.arc(118,0,22,0,7);shape(c,hx('cdbd97'),6);c.restore()
    person(c,1200,420,.98,SK2,hx('a08c70'),OLV,'ike',look=-1.1*seg(t,15.9,16.5),brow=5*seg(t,19.2,19.7),blink=1 if 17.9<t<18.02 else 0,mouth=-.5)
    # lamp and table
    glow(c,920,560,700,(1,.8,.45),.22)
    poly(c,[(250,760),(1670,760),(2050,1200),(-130,1200)]);shape(c,hx('51371f'),9)
    poly(c,[(480,790),(1440,790),(1580,1010),(340,1010)]);shape(c,hx('e0d3b2'),6)
    c.save();poly(c,[(480,790),(1440,790),(1580,1010),(340,1010)]);c.clip();c.set_source_rgba(.2,.3,.4,.5);c.set_line_width(5)
    for i in range(7):c.save();c.translate(1010,900);c.scale(1,.36);c.arc(0,0,60+i*62,0,7);c.restore();c.stroke()
    c.restore()
    back(c,330,850,1.15,hx('2c3c50'),hx('33241b'));back(c,1590,835,1.2,hx('4d4c33'),hx('6b5138'))
    c.identity_matrix()
def EE(c,t):
    cam=DM.cam(-1.35,50.35,1.12+.02*(t-20.2));blit(c,cv2.convertScaleAbs(DM.view(cam),alpha=.62));ships(c,DM,cam,.2,17,RED,0,1)
    c.set_source_rgba(1,1,1,.75*(1-cl((t-20.2)/.16)));c.paint()
def F(c,t):
    k=seg(t,23.9,24.5);b=cl((t-23.9)/.12)
    c.set_source_rgb(*lerp(hx('121d24'),hx('16384a'),b));c.paint()
    if t>23.9:isobars(c,(1180,430),52*(.35+.65*k),(.55,.82,.95),.5*k,3,t*3)
    z=1+.035*(t-21.6)+.05*b;c.save();c.translate(1290,470);c.scale(z,z);glow(c,0,60,700,(1,.75,.4),.16)
    person(c,0,130,1.75,SK1,hx('3b2a20'),RAF,'stagg',look=-.25,brow=3*k,blink=1 if 22.6<t<22.72 or 25.2<t<25.3 else 0,mouth=.2);c.restore()
    tag(c,'JAMES STAGG','CHIEF WEATHER FORECASTER FOR THE INVASION',110,860,t,24.05)
def G(c,t):
    k=(t-25.95)/4.1;cam=DM.cam(*lerp((-1.2,50.2),(-.85,49.62),ease(k)),.95+.45*ease(k));blit(c,DM.view(cam))
    z,tx,ty=cam;g=seg(t,28.6,29.4)
    for b in BEACH:x,y=DM.p(*b);glow(c,x*z+tx,(y+14)*z+ty,150,RED,.45*g)
    ships(c,DM,cam,.26+.66*ease(k*.92),17,AMB);label(c,DM,cam,'NORMANDY',-.45,49.13,54,seg(t,27.4,28),CREAM)
    stamp(c,'6 JUNE 1944',420,200,96,CREAM,cl((t-28.85)/.16),-.04,hx('b5312a'))
def box(c,s,x,y,size,col,k):
    if k<=0:return
    c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(size);w=sum(c.text_extents(h)[4]+4 for h in s)
    c.new_path();rrect(c,x-22,y-size*.72,(w+42)*k,size*1.2,6);c.set_source_rgb(*col);c.fill();text(c,s,x,y+size*.14,size,CREAM,a=cl(k*2-1),sp=4)
def HH(c,t):
    r=t>=S[9]-.25;k=(t-30.05)/5;zz=.60+.02*(t-30)/5;cam=PM.cam(-1.0,57.7,zz);img=PM.view(cam)
    mv=seg(t,S[10]+.15,S[10]+2.3);P=lambda lo,la:(PM.p(lo,la)[0]*zz+cam[1],PM.p(lo,la)[1]*zz+cam[2])
    L0,LF,LA=P(-3,60.3),P(7.5,63.4),P(6,56.2);ctl=P(3.5,59.6)
    cur=lambda u:tuple((1-u)**2*L0[i]+2*u*(1-u)*ctl[i]+u*u*LA[i] for i in(0,1));low=cur(mv)
    if t>S[10]:img=cv2.addWeighted(img,1-.28*mv,np.full_like(img,(60,50,40,255)),.28*mv,0)
    blit(c,img);isobars(c,low,50*seg(t,30.0,31.2)+2,hx('31506b'),.8,3.2,t)
    text(c,'L',low[0]-75*mv,low[1]+34+45*mv,104,RED,al='c');label(c,PM,cam,'NORWAY',9.5,60.6,40,1,hx('35485a'));label(c,PM,cam,'ENGLAND',-1.3,52.3,34,1,hx('35485a'));label(c,PM,cam,'NORTH SEA',3.3,57.6,30,.8*(1-mv),hx('35485a'))
    x,y=P(-.7,49.4);c.new_path();c.arc(x,y,13,0,7);shape(c,RED,5);text(c,'LANDINGS',x+30,y+12,34,hx('9d2a22'),sp=4)
    def arrow(pts,col,w,dash=None):
        poly(c,pts,False);c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_dash(dash or []);c.stroke();c.set_dash([])
        (a,b),(x,y)=pts[-4] if len(pts)>3 else pts[0],pts[-1];c.save();c.translate(x,y);c.rotate(math.atan2(y-b,x-a));poly(c,[(w*2.8,0),(-w,-w*2),(-w,w*2)]);c.fill();c.restore()
    off=lambda q,d:(q[0]+d[0],q[1]+d[1])
    ka=seg(t,31.0,32.6)
    if ka>0:
        n=max(2,int(40*ka));q=[lerp(L0,LF,.16+.84*i/40) for i in range(n+1)];arrow(q,hx('1f3a52'),13,[2,27]);box(c,'THE FORECAST',LF[0]+60,LF[1]-30,48,hx('1f3a52'),seg(t,32.3,32.7))
    if mv>0:
        n=max(3,int(50*mv));arrow([cur(i/50) for i in range(n+1)],RED,17)
        box(c,'WHAT HAPPENED',LA[0]+90,LA[1]+10,66,RED,seg(t,S[10]+1.5,S[10]+1.9))
    fall=max(0,t-S[9]-.1);
    c.save();c.translate(0,900*fall*fall);stamp(c,'SPOT ON',420,820,120,hx('2f7a4f'),cl((t-33.55)/.15),-.07-.9*fall);c.restore()
    if t>41.6:c.set_source_rgba(0,0,0,seg(t,42.3,43.5));c.paint()
SH=[(0,A),(7.45,BC),(15.2,D),(20.2,EE),(21.6,F),(25.95,G),(30.05,HH)]
def frame(t):
    f=[g for a,g in SH if t>=a-1e-6][-1];a,s=surf();c=C.Context(s);f(c,t);s.flush();im=a[:,:,:3]
    im=cv2.multiply(im.copy(),VIG,scale=1/255);im=cv2.add(im,GR[int(t*15)%5])
    if t<.25:im=cv2.convertScaleAbs(im,alpha=.5+2*t)
    return im
if __name__=='__main__':
    if sys.argv[1]=='s':
        ims=[cv2.resize(frame(float(x)),(960,540),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-pix_fmt','yuv420p','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename('tmp_'+o,o)
