from lib import *
import os as _os
tmj=json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'dday_timing.json')));M=tmj['M'];CH=tmj['ch'];TT=tmj['T']
a,s=surf();c=C.Context(s);cam=PM.cam(5,57,.95)
chart(c,2,cam,[(-1,58.8,60,360,290)],1,.62,.9)
c.set_source_rgba(.03,.08,.13,.38);c.paint()
g=C.LinearGradient(0,0,1200,0);g.add_color_stop_rgba(0,.02,.05,.09,.75);g.add_color_stop_rgba(1,.02,.05,.09,0);c.set_source(g);c.paint()
glow(c,1430,560,760,(1,.75,.4),.35);char(c,'stagg',1430,610,2.25,look=-.6,brow=6,mouth=-1.1)
c.set_line_join(C.LINE_JOIN_ROUND)
for i,(t_,sz,col) in enumerate((('RIGHT',330,CREAM),('BY LUCK',250,(1,.78,.2)))):
    y=(400,650)[i];c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(sz);c.move_to(80,y);c.text_path(t_);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(7);c.stroke()
c.save();stamp(c,'D-DAY, 1944',500,900,112,CREAM,1,-.045,hx('b5312a'));c.restore()
s.flush();cv2.imwrite('D-Day thumbnail.png',cv2.resize(a[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA))
# captions
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
o=[];n=0
import textwrap
for sec,pc in tmj['caps']:
    for tag,tx in pc:
        a0,b0=M[tag];k=max(1,math.ceil(len(tx)/74));L=textwrap.wrap(tx,math.ceil(len(tx)/k)+8);tot=sum(map(len,L));t=a0
        for l in L:
            e=t+(b0-a0)*len(l)/tot;n+=1;o.append(f'{n}\n{f(t)} --> {f(e)}\n'+'\n'.join(textwrap.wrap(l,42))+'\n');t=e
open('D-Day captions.srt','w').write('\n'.join(o));print(n,o[5])
