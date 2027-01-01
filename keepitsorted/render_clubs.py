import numpy as np, math, cv2, subprocess, json, sys
from PIL import Image, ImageDraw, ImageFont
from clubspec import GAMES, TIERS, S
W,H,FPS=1080,1920,30
FA=lambda n: ImageFont.truetype('anton.woff',n)
FD=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
CX0,CX1,CY0,CY1=150,980,620,1250
# timeline: each chart DUR seconds, gap TG
N=len(GAMES); starts=[0.0,9.4,18.8][:N]; DUR=[9.1]*(N-1)+[9.6]; END=starts[-1]+DUR[-1]; TOTAL=END+2.2; TEASE=0.0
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
    for k in [1,1.5,2,2.5,3,4,5,6,8,10]:
        if k*e>=m*1.05: return k*e
def fmt(v):
    if v>=1000: return f"${v:,.0f}"
    if v>=1: return f"${v:,.2f}"
    if v>=0.01: return f"${v:.3f}"
    return f"${v:.5f}" if v>=0.00001 else f"${v:.8f}"
def short(v):
    if v>=1000: return f"${v/1000:.0f}K"
    if v>=1: return f"${v:.0f}"
    if v==0: return "$0"
    return f"${v:.2f}"
def state(t):
    if t<TEASE: return N-1,GAMES[-1]
    for gi,g in enumerate(GAMES):
        if g['s0']-0.6<=t<g['s0']+g['dur']+ (0.6 if gi<N-1 else 99): return gi,g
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
    ym=g['R']
    X=lambda i: CX0+(CX1-CX0)*i/(len(vals)-1)
    Y=lambda v: CY1-(CY1-CY0)*v/ym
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
    a_in=1.0; a_out=1.0 if gi==len(GAMES)-1 else min(1,max(0,(g['s0']+g['dur']+0.6-t)/0.5))
    A=1.0 if t<TEASE else max(0,min(a_in,a_out))
    # grid
    acc=0
    for ti,(tn,ts) in enumerate(TIERS[:g['ntiers']]):
        ya=int(Y(ym-acc+0.5)); yb=int(Y(ym-acc-ts+0.5)); acc+=ts
        if ti%2==0: cv2.rectangle(img,(CX0,ya),(CX1,yb),(22,24,34),-1)
        cv2.line(img,(CX0,yb),(CX1,yb),(45,48,62),2,cv2.LINE_AA)
    cv2.line(img,(CX0,CY0-20),(CX0,CY1),(70,72,90),3,cv2.LINE_AA)
    # area fill + line
    pts=[(X(i),Y(vals[i])) for i in range(k+1)]+[(hx,hy)]
    if len(pts)>1:
        poly=np.array([(CX0,CY1)]+[(int(x),int(y)) for x,y in pts]+[(int(hx),CY1)],np.int32)
        fill=np.zeros_like(img); cv2.fillPoly(fill,[poly],tuple(c*0.22 for c in col),cv2.LINE_AA); img+=fill
        for i in range(len(pts)-1):
            x0,y0=pts[i]; x1,y1=pts[i+1]; falling=y1>y0+3
            c=(255,80,80) if (falling and (y1-y0)>25) else col
            cv2.line(L,(int(x0),int(y0)),(int(x1),int(y1)),c,7,cv2.LINE_AA)
    cv2.circle(L,(int(hx),int(hy)),15,(255,255,255),-1,cv2.LINE_AA); cv2.circle(L,(int(hx),int(hy)),24,col,4,cv2.LINE_AA)
    # glow
    sm=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); img+=cv2.resize(cv2.GaussianBlur(sm,(0,0),5),(W,H))*1.2
    img=np.where(L.max(axis=2,keepdims=True)>0,np.maximum(img,L),img)
    # flash on all-time peak
    pk=int(np.argmax(vals))
    if t>=TEASE and T[pk]>0.5 and 0<=t-T[pk]<0.35: img+=60*(1-(t-T[pk])/0.35)
    img=bg+(img-bg)*A
    frame=np.clip(img,0,255).astype(np.uint8)
    im=Image.fromarray(frame); d=ImageDraw.Draw(im)
    # header (persistent)
    d.rounded_rectangle([110,95,970,185],radius=22,fill=tuple(S['pill']))
    d.text((W/2,140),f"Club Histories, as sound  |  Pt {S['pt']}",font=FD(42),fill=(15,15,20),anchor='mm')
    d.text((W/2,230),"Wait for the last one...",font=FD(40),fill=(255,190,60),anchor='mm')
    def ca(c): return tuple(int(v*A) for v in c)
    if t<2.6:
        d.text((W/2,330),S['hook1'],font=FA(108),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
        d.text((W/2,450),S['hook2'],font=FA(108),fill=(255,190,60),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    else:
        d.text((W/2,370),g['name'],font=FA(110),fill=ca(col),anchor='mm')
        d.text((W/2,460),g['sub'],font=FD(34),fill=ca((150,155,175)),anchor='mm')
    if t>=2.6: d.text((W/2,515),("FINAL ONE" if gi==N-1 else f"{gi+1} / {N}"),font=FD(30),fill=ca((110,115,135)),anchor='mm')
    acc=0
    for tn,ts in TIERS[:g['ntiers']]:
        yc=Y(ym-acc-ts/2+0.5); acc+=ts
        if g['ntiers']>1: d.text((CX1-10,yc),tn.upper(),font=FD(22),fill=ca((85,90,110)),anchor='rm')
    if g['ntiers']==1:
        for r in [1,5,10,15,20]: d.text((CX0-14,Y(ym+1-r)),f"{r}{'st' if r==1 else 'th'}",font=FD(24),fill=ca((120,124,145)),anchor='rm')
    # year ticks
    yrs={}
    for i,m in enumerate(g['months']):
        y=str(int(m[:4])+1) if len(m)>4 else m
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
        fillc=tuple(int(c*alpha*A) for c in ((255,80,80) if any(w in txt for w in ["elegat","drops","down to"]) else col))
        d.line([(x,y),(bx+tw/2,by+25)],fill=fillc,width=3)
        d.rounded_rectangle([bx,by,bx+tw,by+50],radius=12,fill=tuple(int(v*0.25) for v in fillc),outline=fillc,width=3)
        d.text((bx+tw/2,by+25),txt,font=f,fill=tuple(int(255*alpha*A) for _ in range(3)),anchor='mm')
    if t<TEASE:
        d.rounded_rectangle([60,1330,1020,1640],radius=30,fill=(20,20,26))
        d.text((W/2,1420),"2.4 MILLION PLAYERS...",font=FA(110),fill=(255,215,120),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
        d.text((W/2,1560),"...then THIS",font=FA(110),fill=(255,80,80),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
        if ONLY: im.save(f'f_{t:.1f}.jpg',quality=88); continue
        ff.stdin.write(im.tobytes()); continue
    # counter
    ri=min(int(round(p)),len(vals)-1); hv=vals[ri]
    mon=g['months'][ri]
    def ordn(n): return f"{n}{'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')}"
    d.text((W/2,1410),mon,font=FA(90),fill=ca(col),anchor='mm')
    d.text((W/2,1540),g.get('postxt',{}).get(ri,ordn(g['pos'][ri])),font=FA(140),fill=ca((255,255,255)),anchor='mm')
    d.text((W/2,1645),g['tiern'][ri],font=FD(36),fill=ca((150,155,175)),anchor='mm')
    if t>=END:
        if t-END>0.2:
            d.text((W/2,1720),"Which club should be next?",font=FA(72),fill=(255,190,60),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
            d.text((W/2,1800),"Follow - your club could be next",font=FD(36),fill=(255,255,255),anchor='mm')
    elif gi==N-1 and t>g['s0']+2.0:
        d.text((W/2,1740),S['share'],font=FA(70),fill=GAMES[-1]['col'],anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    d.text((W/2,1860),"Data: final league positions, Wikipedia & FCHD",font=FD(24),fill=(90,95,115),anchor='mm')
    if t==0: FIRST=np.asarray(im).copy()
    if t>TOTAL-0.5:
        w=(t-(TOTAL-0.5))/0.5; im=Image.fromarray((np.asarray(im)*(1-w)+FIRST*w).astype(np.uint8))
    if ONLY: im.save(f'f_{t:.1f}.jpg',quality=88); continue
    ff.stdin.write(im.tobytes())
if ff: ff.stdin.close(); print('rc',ff.wait())
