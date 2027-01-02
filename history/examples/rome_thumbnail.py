from short import *
a,s=surf();c=C.Context(s)
blit(c,CITY);clouds(c,160,3,(1,1,.97),.75,5,1,4);c.save();c.translate(300,120);c.scale(1.0,1.0);hill(c,960,880,1300,560,3,.62);c.restore()
c.move_to(-50,H+10);c.line_to(-50,1000);c.line_to(W+50,1000);c.line_to(W+50,H+10);c.close_path();c.set_source_rgb(*hx('8a7a5c'));c.fill()
g=C.LinearGradient(0,0,1100,0);g.add_color_stop_rgba(0,.02,.03,.05,.78);g.add_color_stop_rgba(1,.02,.03,.05,0);c.set_source(g);c.paint()
glow(c,1560,640,520,(1,.8,.5),.35);roman(c,'citizen2',1560,700,1.25,look=-1,brow=7,mouth=-1.2)
amphora(c,1180,840,.55,-.3)
for i,(t_,sz,col) in enumerate((('ALL',250,CREAM),('BROKEN',230,(1,.78,.2)),('JARS',250,CREAM))):
    y=(300,540,790)[i];c.select_font_face('Barlow Condensed SemiBold');c.set_font_size(sz);c.move_to(80,y);c.text_path(t_);c.set_source_rgb(*INK);c.set_line_width(30);c.stroke_preserve();c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(6);c.stroke()
stamp(c,'ANCIENT ROME',400,950,80,CREAM,1,-.04,NA)
s.flush();im=cv2.resize(a[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('assets/Rome thumbnail.png',im);cv2.imwrite('job/thumb.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,90])
