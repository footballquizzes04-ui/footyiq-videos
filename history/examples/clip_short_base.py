import long_video as V, json, sys, subprocess, os, textwrap
from lib import *
d=json.load(open('job/t.json'));m=d['M'];T=d['T'];S0=lambda n:m[n][0]
PW,PH,K=1080,1404,1.3;PY=350
D=lambda **k:(lambda q:k.get(q,0))
def red(c,t,p,A):
    cam=DM.cam(-1.35,50.35,1.0+.03*t);blit(c,cv2.convertScaleAbs(DM.view(cam),alpha=.65));ships(c,DM,cam,.2,20,RED,0);stamp(c,'POSTPONED',960,470,118,CREAM,cl((t-.9)/.16),-.05,hx('b5312a'));box(c,'24 HOURS',800,650,80,RED,seg(t,1.4,1.7))
def bc(c,t,p,A): op.BC(c,7.9+min(t*.75,2.9))
def sh(c,t,p,A): op.BC(c,13.0+t)
def man(c,t,p,A): op.D(c,15.3+t*1.05)
def conv(c,t,p,A): V.convoy(c,t,p,D(convoy=0))
def hook(c,t,p,A): zoom(c,1.12+.06*p,960,470);close(c,'stagg',t+1,('23323d','0c1318'),960,560,1.85,.12,look=0,brow=3,mouth=-.6);c.identity_matrix();rain(c,t,80,.16);bolt(c,t,(-.02,))
def end(c,t,p,A):
    chart(c,t,PM.cam(2.5,57.5,.64),[(*lerp((-3,60.3),(6,56.2),seg(t,.4,2.6)),52,330,250)],1,.8);cam=PM.cam(2.5,57.5,.64);a,b,q=pt(cam,-3,60.3),pt(cam,6,56.2),pt(cam,3.5,59.6);arrow(c,[lerp(a,pt(cam,5,62.6),i/30) for i in range(31)],hx('1f3a52'),13,[2,27]);arrow(c,curve(a,b,q,seg(t,.4,2.6)),RED,18);box(c,'THE FORECAST',860,150,50,hx('1f3a52'),1);box(c,'WHAT HAPPENED',b[0]-440,b[1]-40,60,RED,seg(t,2.3,2.7))
SHOTS=[('hook',hook,960),('date',bc,(1010,960)),('ships',sh,(930,1000)),('man',man,(560,960)),('coming',V.coming,(800,960)),('calm',V.calm,960),('chair',V.chair,960),('perfect',V.perfect,960),('stops',red,960),('convoy',conv,(1060,1135)),('race',V.race,(560,1250)),('night',V.night,960),('right',V.right,960),('end',end,960)]
ST=[max(0,S0(n)-.15) for n,_,_ in SHOTS];ST[0]=0
y_,x_=np.mgrid[0:PH,0:PW].astype('f4');q_=((x_-PW/2)/(PW*.72))**2+((y_-PH/2)/(PH*.66))**2;VG=np.repeat((255*np.clip(1.05-.5*q_,.3,1)).astype('u1')[:,:,None],3,2)
# captions in short groups
CAP=[]
for sec,pc in d['caps']:
    for n,tx in pc:
        w=tx.split();G=[];cur=[]
        for z in w:
            cur.append(z)
            if len(' '.join(cur))>=15 or z[-1] in '.,?':G.append(' '.join(cur));cur=[]
        if cur:G.append(' '.join(cur))
        L=[len(g)+4*(g[-1] in '.,')for g in G];a,b=m[n];t=a
        for g,l in zip(G,L):e=t+(b-a)*l/sum(L);CAP.append((t,e,g));t=e
CAP[0]=(0,)+CAP[0][1:]
CAP=[(a,(CAP[i+1][0] if i+1<len(CAP) and CAP[i+1][0]-b<.7 else b+.3),g) for i,(a,b,g) in enumerate(CAP)]
def out(c,s,x,y,size,col,lw):
    c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(size);w=c.text_extents(s)[4];c.new_path();c.move_to(x-w/2,y);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke_preserve();c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(size*.02);c.stroke()
def frame(t,yt=True):
    i=max(j for j,a in enumerate(ST) if t>=a);t0=ST[i];t1=ST[i+1] if i+1<len(ST) else T;n,f,fo=SHOTS[i];p=cl((t-t0)/(t1-t0));x=fo if not isinstance(fo,tuple) else lerp((fo[0],),(fo[1],),ease(p))[0]
    a=np.zeros((PH,PW,4),np.uint8);s=C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_ARGB32,PW,PH);s.set_device_scale(K,K);s.set_device_offset(PW/2-x*K,0);c=C.Context(s);A=lambda q:(m[q][0]-t0) if q in m else 0
    f(c,t-t0,p,A);s.flush();im=cv2.multiply(a[:,:,:3].copy(),VG,scale=1/255)
    F=np.zeros((1920,1080,4),np.uint8);F[:,:,:3]=(30,22,15);F[PY:PY+PH,:,:3]=im;F[:,:,3]=255;F[PY-6:PY,:,:3]=(60,70,220);F[PY+PH:PY+PH+6,:,:3]=(60,70,220)
    s=C.ImageSurface.create_for_data(memoryview(F).cast('B'),C.FORMAT_ARGB32,1080,1920);c=C.Context(s)
    out(c,'ONE WEATHERMAN',540,185,132,CREAM,18);out(c,'STOPPED D-DAY',540,315,132,(1,.78,.2),18)
    for a0,b0,g in CAP:
        if a0<=t<b0:
            k=1+.12*(1-cl((t-a0)/.1));g=g.rstrip(',.');L=textwrap.wrap(g,20);c.save();c.translate(540,1440);c.scale(k,k);[out(c,l.upper(),0,(j-(len(L)-1)/2)*118,108,(1,1,1),22) for j,l in enumerate(L)];c.restore();break
    if t>=S0('cta')-.1:
        y=1690+10*math.sin(t*7);c.new_path();poly(c,[(490,y-40),(590,y-40),(540,y+25)]);c.set_source_rgb(1,.78,.2);c.fill()
    s.flush();return F[:,:,:3]
if __name__=='__main__':
    if sys.argv[1]=='s':cv2.imwrite('job/sheet.jpg',np.hstack([cv2.resize(frame(float(z)),(324,576),interpolation=cv2.INTER_AREA) for z in sys.argv[2:]]) if len(sys.argv)<9 else np.vstack([np.hstack([cv2.resize(frame(float(z)),(324,576),interpolation=cv2.INTER_AREA) for z in sys.argv[2+r*6:8+r*6]]) for r in range((len(sys.argv)-2)//6)]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();assert p.wait()==0
