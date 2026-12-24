"""The snail's shell alone at twice the size, for the shot where the spiral fills the frame. Same hand, same strokes: takes its code from snail.py."""
import re
src=open('tools/drolleries/snail.py',encoding='utf-8').read()
a=src.index('# ================= shell'); b=src.index('# ================= body'); head=src[:src.index('# ---- low resolution')]
GX,GY=700,15
head=head.replace("K=2; W,H=1960,960","K=4; W,H=860,740").replace("M[1,2]+=1100*.62-220","M[1,2]+=1100*.62-220-GY; M[0,2]-=GX")
code=head+"\nSH=[(x-GX,y-GY) for x,y in SH]\nsl=polym((H,W),smoothpoly(SH)); sh=polym((H*K,W*K),smoothpoly(SH),K)\nks=cv2.inpaint(lo,((cv2.erode(sl,np.ones((9,9)))<.5)&(cv2.dilate(sl,np.ones((45,45)))>.5)).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)\n"+src[src.index("up=lambda i"):a]+src[a:b]
code=code.replace("bd=polym((H*K,W*K),smoothpoly(BODY),K)","bd=0").replace("bl=polym((H,W),smoothpoly(BODY))","bl=0")
code=code.replace("INK=(38,25,18)","INK=(38,25,18); OFF=lambda P:[(x-GX,y-GY) for x,y in P]").replace("cx,cy=1235*K,478*K","cx,cy=(1235-GX)*K,(478-GY)*K").replace("def ink(c):","SPI=OFF(SPI); SUT=OFF(SUT)\ndef ink(c):").replace("c.drawCircle(1236,474,13","c.drawCircle(1236-GX,474-GY,13").replace("stroke(c,p,3.4,(240,222,172),170)","stroke(c,OFF(p),3.4,(240,222,172),170)")
code=code.replace("(12,34),(2,4)","(24,66),(3,7)").replace("(10,26),(2,4)","(20,50),(3,7)").replace("(10,24),(2,3)","(20,46),(3,6)").replace("(0,0),9)*.72","(0,0),18)*.72").replace("(0,0),15)","(0,0),30)")
code+="\npage=PAGE+(g1*3.2+g2*2.6)[...,None]+g3[...,None]*2.5; m=dil(sh,20); k=np.clip(sh,0,1)[...,None]; o=np.dstack([shell*k+page*(1-k),m*255]); ys,xs=np.where(m>.02); x0,y0=xs.min(),ys.min(); Image.fromarray(np.clip(o[y0:ys.max()+1,x0:xs.max()+1],0,255).astype(np.uint8)).save(CAST+'snail_shell.png',compress_level=3); print('shell',xs.max()-x0,ys.max()-y0,'spiral centre at',cx-x0,cy-y0)\n"
exec(compile(code,'shell_big','exec'))
