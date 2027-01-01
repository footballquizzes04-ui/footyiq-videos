import numpy as np, math, cv2, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont
from valuespec import GAMES, S
W,H,FPS=1080,1920,30
FA=lambda n: ImageFont.truetype('anton.woff',n)
FD=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
CX0,CX1,CY0,CY1=150,980,620,1250
# timeline: each chart DUR seconds, gap TG
starts=[0.0,8.6,17.2]; DUR=[8.3,8.3,9.6]; END=27.0; TOTAL=29.2; TEASE=0.0
def seg_times(vals,dur,hold=0.9):
    w=[0.10+abs(vals[i+1]-vals[i])/max(vals)*3.0 for i in range(len(vals)-1)]
    s=sum(w); tt=[0.0]
    for x in w: tt.append(tt[-1]+x/s*(dur-hold))
    return tt
for g,s0,d in zip(GAMES,starts,DUR):
    g['vals']=[v for _,v in g['data']]; g['months']=[m for m,_ in g['data']]
    g['t']=[s0+x for x in seg_times(g['vals'],d)]; g['s0']=s0; g['dur']=d
    g['max']=max(g['vals'])
json.dump([dict(name=g['name'],t=g['t'],vals=g['vals'],max=g['max'],s0=g['s0'],dur=g['dur'],notes=[(g['months'].index(m),txt) for m,txt in g['notes'].items()]) for g in GAMES],open('timeline.json','w'))
def nice_max(m):
    e=10**math.floor(math.log10(m)); 
    for k in [1,1.2,1.6,2,2.4,3.2,4,6,8,10]:
        if k*e>=m*1.05: return k*e
def fmt(v,dp=0):
    return f"{v:,.{dp}f}"
def short(v):
    if v==0: return "0"
    return f"{v:g}"
def state(t):
    if t<TEASE: return 2,GAMES[2]
    for gi,g in enumerate(GAMES):
        if g['s0']-0.6<=t<g['s0']+g['dur']+ (0.6 if gi<2 else 99): return gi,g
    return 0,GAMES[0]
rng=np.random.default_rng(3); PLACED={}
bg=np.zeros((H,W,3),np.float32)+np.array(S['bg'],np.float32)
yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(-1,1,W)[None,:]
bg+=(np.exp(-(xx**2*1.2+((yy-0.45)*2.5)**2))*14)[...,None]
ONLY=[float(x) for x in sys.argv[1:]]
ff=None if ONLY else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','v.tmp.mp4'],stdin=subprocess.PIPE)
frames=[i/FPS for i in range(int(TOTAL*FPS))] if not ONLY else ONLY
for t in frames:
    gi,g=state(t); col=g['col']; vals=g['vals']; T=g['t']
    img=bg.copy(); L=np.zeros_like(img)
    ym=nice_max(g['max'])
    YR=g['years']; X=lambda i: CX0+(CX1-CX0)*((YR[int(i)]+(YR[min(int(i)+1,len(YR)-1)]-YR[int(i)])*(i-int(i)))-YR[0])/(YR[-1]-YR[0])
    YMIN=g.get('ymin',0); Y=lambda v: CY1-(CY1-CY0)*(v-YMIN)/(ym-YMIN)
    # progress index
    if t<TEASE: p=(t/0.45) if t<0.45 else 1+(len(vals)-2)*min(1,(t-0.45)/(TEASE-0.45-0.15))
    elif t<=T[0]: p=0.0
    elif t>=T[-1]: p=len(vals)-1.0
    else:
        k=np.searchsorted(T,t)-1; p=k+(t-T[k])/(T[k+1]-T[k])
    k=int(p); fr=p-k
    hv=vals[k] if k>=len(vals)-1 else vals[k]+(vals[k+1]-vals[k])*fr
    hx=X(p); hy=Y(hv)
    # fade in/out per chart
    a_in=1.0; a_out=1.0 if gi==2 else min(1,max(0,(g['s0']+g['dur']+0.6-t)/0.5))
    A=1.0 if t<TEASE else max(0,min(a_in,a_out))
    # grid
    for v in g['grid']:
        y=int(Y(v)); cv2.line(img,(CX0,y),(CX1,y),(38,40,52),2,cv2.LINE_AA)
    cv2.line(img,(CX0,CY0-20),(CX0,CY1),(70,72,90),3,cv2.LINE_AA)
    # area fill + line
    pts=[(X(i),Y(vals[i])) for i in range(k+1)]+[(hx,hy)]
    if len(pts)>1:
        poly=np.array([(CX0,CY1)]+[(int(x),int(y)) for x,y in pts]+[(int(hx),CY1)],np.int32)
        fill=np.zeros_like(img); cv2.fillPoly(fill,[poly],tuple(c*0.22 for c in col),cv2.LINE_AA); img+=fill
        for i in range(len(pts)-1):
            x0,y0=pts[i]; x1,y1=pts[i+1]; falling=y1>y0+3
            c=(190,235,255) if (falling and (y1-y0)>25) else col
            cv2.line(L,(int(x0),int(y0)),(int(x1),int(y1)),c,(7 if len(vals)<100 else 3),cv2.LINE_AA)
    cv2.circle(L,(int(hx),int(hy)),15,(255,255,255),-1,cv2.LINE_AA); cv2.circle(L,(int(hx),int(hy)),24,col,4,cv2.LINE_AA)
    # glow
    sm=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); img+=cv2.resize(cv2.GaussianBlur(sm,(0,0),5),(W,H))*(1.2 if len(vals)<100 else 0.55)
    img=np.where(L.max(axis=2,keepdims=True)>0,np.maximum(img,L),img)
    # flash on all-time peak
    pk={'min':int(np.argmin(vals)),'max':int(np.argmax(vals)),'last':len(vals)-1}[g['flash']]
    if t>=TEASE and 0<=t-T[pk]<0.35: img+=60*(1-(t-T[pk])/0.35)
    img=bg+(img-bg)*A
    frame=np.clip(img,0,255).astype(np.uint8)
    im=Image.fromarray(frame); d=ImageDraw.Draw(im)
    # header (persistent)
    d.rounded_rectangle([110,95,970,185],radius=22,fill=tuple(S['pill']))
    d.text((W/2,140),S['header'],font=FD(42),fill=(15,15,20),anchor='mm')
    d.text((W/2,230),"Wait for the last one...",font=FD(40),fill=(255,190,60),anchor='mm')
    def ca(c): return tuple(int(v*A) for v in c)
    if t<2.6:
        d.text((W/2,330),S['hook1'],font=FA(108),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
        d.text((W/2,450),S['hook2'],font=FA(108),fill=(120,210,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    else:
        d.text((W/2,370),g['name'],font=FA(110),fill=ca(col),anchor='mm')
        d.text((W/2,460),g['sub'],font=FD(34),fill=ca((150,155,175)),anchor='mm')
    if t>=2.6: d.text((W/2,515),("FINAL ONE" if gi==2 else f"{gi+1} / 3"),font=FD(30),fill=ca((110,115,135)),anchor='mm')
    for v in g['grid']:
        d.text((CX0-14,Y(v)),short(v),font=FD(26),fill=ca((120,124,145)),anchor='rm')
    # year ticks
    yrs={}
    for i,m in enumerate(g['months']):
        y=m.split()[-1]
        if y not in yrs: yrs[y]=i
    lastx=-999
    for y,i in yrs.items():
        if X(i)-lastx<120: continue
        lastx=X(i); d.text((X(i),CY1+30),y,font=FD(26),fill=ca((120,124,145)),anchor='lm' if i==0 else 'mm')
    # annotations
    shown=[] if t<TEASE else [(i,txt) for m,txt in g['notes'].items() for i in [g['months'].index(m)] if p>=i-0.01]
    for n,(i,txt) in enumerate(shown):
        x,y=X(i),Y(vals[i]); age=t-T[i]; sc=min(1,age/0.15)
        recent=(n==len(shown)-1)
        f=FD(30); tw=d.textlength(txt,font=f)+30
        key=(gi,i)
        if key not in PLACED:
            bx=min(max(x-tw/2,40),W-40-tw); placed=[r for kk,r in PLACED.items() if kk[0]==gi]
            for dy in [-95,40,-155,100,-215,160,-275,220]:
                by=y+dy
                if by<CY0-70 or by+50>CY1-5: continue
                if all(bx+tw+10<r[0] or bx>r[2]+10 or by+50+8<r[1] or by>r[3]+8 for r in placed): break
            PLACED[key]=(bx,by,bx+tw,by+50)
        bx,by=PLACED[key][0],PLACED[key][1]
        alpha=1.0 if recent else 0.55
        fillc=tuple(int(c*alpha*A) for c in ((190,235,255) if any(w in txt for w in ["COLDEST","coldest","Freeze","snow"]) else col))
        d.line([(x,y),(bx+tw/2,by+25)],fill=fillc,width=3)
        d.rounded_rectangle([bx,by,bx+tw,by+50],radius=12,fill=tuple(int(v*0.25) for v in fillc),outline=fillc,width=3)
        d.text((bx+tw/2,by+25),txt,font=f,fill=tuple(int(255*alpha*A) for _ in range(3)),anchor='mm')
    if t<TEASE:
        d.rounded_rectangle([60,1330,1020,1640],radius=30,fill=(20,20,26))
        d.text((W/2,1420),"2.4 MILLION PLAYERS...",font=FA(110),fill=(255,215,120),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
        d.text((W/2,1560),"...then THIS",font=FA(110),fill=(190,235,255),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
        if ONLY: im.save(f'f_{t:.1f}.jpg',quality=88); continue
        ff.stdin.write(im.tobytes()); continue
    # counter
    ri=min(int(round(p)),len(vals)-1); hv=vals[ri]
    mon=g['months'][ri]
    d.text((W/2,1410),(f"AD {mon}" if int(mon)<1000 else mon),font=FA(90),fill=ca(col),anchor='mm')
    d.text((W/2,1540),fmt(hv,g['decimals'])+(" "+g['unit'] if g['unit'] else ""),font=FA(120),fill=ca((255,255,255)),anchor='mm')
    d.text((W/2,1640),g['under'],font=FD(36),fill=ca((150,155,175)),anchor='mm')
    if t>=END:
        k2=t-END
        if k2>0.2:
            d.text((W/2,1720),S['question'],font=FA(72),fill=(255,190,60),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
            d.text((W/2,1800),"Follow for more football in data",font=FD(36),fill=(255,255,255),anchor='mm')
    elif gi==2 and t>g['s0']+2.0:
        d.text((W/2,1740),S['share'],font=FA(52),fill=(190,235,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    d.text((W/2,1860),"Data: "+S['data_credit'],font=FD(24),fill=(90,95,115),anchor='mm')
    if t==0: FIRST=np.asarray(im).copy()
    if t>TOTAL-0.5:
        w=(t-(TOTAL-0.5))/0.5; im=Image.fromarray((np.asarray(im)*(1-w)+FIRST*w).astype(np.uint8))
    if ONLY: im.save(f'f_{t:.1f}.jpg',quality=88); continue
    ff.stdin.write(im.tobytes())
if ff: ff.stdin.close(); print('rc',ff.wait())
