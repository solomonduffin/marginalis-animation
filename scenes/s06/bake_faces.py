"""The same neat smile for the four people of scene 02 (their rigs have no 'order' face): the old mouth is painted out, one smile pasted on. Plus the portrait of the Fool."""
import sys; sys.path[:0]=['scenes/s06','.']
import cv2, numpy as np, skia, math; from PIL import Image, ImageDraw
O='assets/cut/s06/'; K='assets/cut/cast/'
SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/'
#            mouth centre, size of the smile, tilt, patch radii
H=dict(ploughman_rig=(153,134,64,10,(26,13)),builder1_rig=(77,150,54,8,(24,17)),builder2_rig=(145,125,48,6,(17,10)),poet_rig=(148,262,104,17,(36,25)),painter_rig=(436,452,98,-7,(38,34)))
def smile(c,w):
    """drawn round 0,0; w wide"""
    p=skia.Path(); p.moveTo(-w/2,-w*.17); p.cubicTo(-w*.30,w*.24,w*.30,w*.24,w/2,-w*.17); lip=skia.Path(); lip.moveTo(-w*.27,w*.045); lip.cubicTo(-w*.12,w*.02,w*.12,w*.02,w*.27,w*.045); lip.cubicTo(w*.14,w*.27,-w*.14,w*.27,-w*.27,w*.045)
    c.drawPath(lip,skia.Paint(AntiAlias=True,Color=0xFFC8372A)); q=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w*.072,Color=0xFF241712,StrokeCap=skia.Paint.kRound_Cap); c.drawPath(p,q)
    for s in(-1,1): c.drawLine(s*w*.455,-w*.235,s*w*.555,-w*.125,q)
    q.setStyle(skia.Paint.kFill_Style); q.setColor(0x66D8483A)
    for s in(-1,1): c.drawCircle(s*w*.56,-w*.33,w*.125,q)
R=3
for n,(x,y,w,r,(px,py)) in H.items():
    h=np.asarray(Image.open(K+n+'/head.png').convert('RGBA')).copy(); m=np.zeros(h.shape[:2],np.uint8); cv2.ellipse(m,(x,y),(px,py),r,0,360,255,-1); m[h[...,3]<200]=0; q=cv2.inpaint(h[...,:3],m,9,cv2.INPAINT_TELEA); nz=cv2.GaussianBlur(np.random.RandomState(2).normal(0,9,m.shape).astype(np.float32),(0,0),.8)[...,None]; a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2)[...,None]; s=np.dstack([np.clip(q+nz*1.4,0,255),a[...,0]*255*(h[...,3]>150)]).astype(np.uint8)
    big=np.asarray(Image.fromarray(s).resize((h.shape[1]*R,h.shape[0]*R),Image.LANCZOS)).copy(); Image.fromarray(big).save(O+f'mouth0_{n}.png'); sf=skia.Surface(big.shape[1],big.shape[0]); c=sf.getCanvas(); c.clear(0); c.scale(R,R); c.translate(x,y); c.rotate(r); smile(c,w); o=np.asarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)); I=Image.fromarray(big); oo=o.copy(); hh=np.asarray(Image.fromarray(h).resize((big.shape[1],big.shape[0]),Image.LANCZOS))[...,3]; oo[...,3]=np.minimum(oo[...,3],hh); I.alpha_composite(Image.fromarray(oo)); I.save(O+f'smile_{n}.png')
W=Image.new('RGB',(1900,560),(110,130,110)); X=5
for n in H: h=Image.open(K+n+'/head.png').convert('RGBA'); h=h.resize((h.width*R,h.height*R),Image.LANCZOS); h.alpha_composite(Image.open(O+f'smile_{n}.png')); k=min(370/h.width,540/h.height); h=h.resize((int(h.width*k),int(h.height*k)),Image.LANCZOS); W.paste(h,(X,8),h); X+=380
W.save(SP+'smiles.jpg',quality=90)
