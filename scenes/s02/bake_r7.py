"""Round 7: s02's own Fool takes over the real forearms of the shared rig (docs/cast/FOOL.md, 01:24). Only rig.json changes; the pictures are read from assets/cut/fool/motley. The rig before is kept as rig_v2.json."""
import json,os,shutil,copy
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
D='assets/cut/fool/motley/'; O='assets/cut/s02/fool2/'; UP='../../fool/motley/'
if not os.path.exists(O+'rig_v2.json'): shutil.copy(O+'rig.json',O+'rig_v2.json')
a=json.load(open(D+'rig.json'))['parts']; r=json.load(open(O+'rig_v2.json')); P=r['parts']
for n in('armR','foreR','handR','foreL','handL','tasA','tasB','foreRo','m_stick','h_compass'):
    q=copy.deepcopy(a[n]); q['img']=UP+q['img']; q.pop('zr',None)
    if q.get('faces'): q['faces']={k:UP+v for k,v in q['faces'].items()}
    P[n]=q
for n in('sleeveR','drapeL','tasAs','foreLs'): P.pop(n,None)        # the hanging sleeve read as a second forearm; the greeting is no longer in the scene
H=r['hides']; H.pop('salute',None); H['openL']=['foreL','tasA','handL']; H['openR']=['foreR','handR','tasB']
json.dump(r,open(O+'rig.json','w'),indent=1); print(sorted(P))
def digger():
    """three looks for the bald digger, painted small like the poet's eyes, not as white ovals: look (up at him, one brow), down (at his shoes, or at the work), scorn (nose up, lids low, away)"""
    import sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H]
    import numpy as np,skia,cv2; from bake_r3 import sk,path,st,fl,lay; from bakelib import src,save
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png').copy(); h,w=a.shape[:2]
    m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(408,420),(92,74),0,0,360,255,-1); base=a.copy(); base[...,:3]=cv2.inpaint(np.clip(a[...,:3],0,255).astype(np.uint8),m,9,cv2.INPAINT_TELEA); n=np.random.RandomState(2).randn(h,w,1).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),1.6)[...,None]; n/=n.std(); k=cv2.GaussianBlur(m,(0,0),9)[...,None]/255.
    base[...,:3]=np.clip(base[...,:3]+n*5*k,0,255); base[...,3]=a[...,3]
    INKC=(52,32,26)
    def eye(c,x,y,ew,eh,px,py,lid,brow):
        q=skia.Path(); q.moveTo(x-ew/2,y+2); q.cubicTo(x-ew*.25,y-eh*.75,x+ew*.25,y-eh*.75,x+ew/2,y+4); q.cubicTo(x+ew*.2,y+eh*.55,x-ew*.25,y+eh*.55,x-ew/2,y+2); q.close()
        c.drawPath(q,fl((226,212,192))); c.save(); c.clipPath(q,True); r=eh*.40; c.drawCircle(x+px,y+py,r,fl((92,62,40))); c.drawCircle(x+px,y+py,r*.58,fl((34,22,20))); c.drawCircle(x+px-r*.35,y+py-r*.35,r*.18,fl((236,226,210))); c.drawRect(skia.Rect.MakeLTRB(x-ew,y-eh,x+ew,y-eh*.5+eh*lid),fl((206,142,118))); c.restore()
        yy=y-eh*.5+eh*lid; e=skia.Path(); e.moveTo(x-ew*.53,y+3); e.quadTo(x-ew*.1,min(yy-2,y-eh*.1)-eh*.10,x+ew*.53,y+3); c.drawPath(e,st(6.5)); e=skia.Path(); e.moveTo(x-ew*.45,y+5); e.cubicTo(x-ew*.2,y+eh*.52,x+ew*.2,y+eh*.52,x+ew*.45,y+6); c.drawPath(e,st(2.6)); e=skia.Path(); e.moveTo(x-ew*.5,y-eh*.45); e.quadTo(x,y-eh*1.05,x+ew*.5,y-eh*.40); c.drawPath(e,st(2.4))
        b=skia.Path(); b.moveTo(x-ew*.62,y-eh*.85+brow[0]); b.quadTo(x-ew*.05,y-eh*1.5+brow[1],x+ew*.60,y-eh*.95+brow[2]); c.drawPath(b,st(9)); 
    P=dict(look=((19,2),.18,(0,-12,2)),down=((13,14),.46,(8,8,12)),scorn=((21,4),.50,(-12,-18,16)))
    r=json.load(open(d+'rig.json'))
    for k_,((px,py),lid,br) in P.items():
        def draw(c): eye(c,404,424,92,60,px,py,lid,br); eye(c,497,424,46,50,px*.5,py,lid,[v*.6 for v in br])
        save(d+f'head7_{k_}.png',lay(base,sk(w,h,draw))); r['parts']['head']['faces'][{'look':'look7'}.get(k_,k_)]=f'head7_{k_}.png'
    json.dump(r,open(d+'rig.json','w'))
if __name__=='__main__': digger()
