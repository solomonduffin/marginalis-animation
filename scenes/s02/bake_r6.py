"""Round 6 drawings: two more looks for the Fool's eyes (up to the side, down to the side), in the same ink as tools/fool/faces.py, and one more face for the digger: he has looked, and does not care.   python bake_r6.py"""
import os,sys,json,inspect; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'../../tools/fool')]
def eyes():
    import faces as f; f.__dict__['np']=f.np; s=inspect.getsource(f.eye).replace("down=(0,.42))","down=(0,.42),upleft=(-.38,-.40),downleft=(-.38,.40))"); assert 'upleft' in s; exec(s,f.__dict__)
    O='assets/cut/s02/fool2/'; r=json.load(open(O+'rig.json')); LE,RE=(1009,789),(1113,791); eb=(960,735,1185,850)
    for i,k in enumerate(('upleft','downleft')): f.part_png(O+f'eyes_{k}.png',eb,lambda c:(f.eye(c,*LE,25,18,k),f.eye(c,*RE,33,20,k)),20+i); r['parts']['eyes']['faces'][k]=f'eyes_{k}.png'
    json.dump(r,open(O+'rig.json','w'))
def digger():
    """the glance: eyes from the astonished face, lids half down, the mouth stays shut"""
    from bake_r3 import sk,path,st,fl,lay; from bakelib import src,save,np; import skia
    d='assets/cut/s02/cast4/builder1/'; a=src(d+'head.png').copy(); b=src(d+'head_see.png'); h,w=a.shape[:2]; k=(np.mgrid[0:h,0:w][0]<520).astype(np.float32)[...,None]; a[...,:3]=a[...,:3]*(1-k)+b[...,:3]*k
    def draw(c):
        for x,y,ew,eh,px,r in((404,430,108,92,30,21),(494,424,44,64,10,11)):
            box=skia.Rect.MakeXYWH(x-ew/2,y-eh/2,ew,eh); c.drawOval(box,fl((238,230,210))); c.save(); c.clipPath(skia.Path().addOval(box),True); c.drawCircle(x+px,y+6,r,fl((44,26,20))); c.drawRect(skia.Rect.MakeLTRB(x-ew,y-eh,x+ew,y-eh*.04),fl((224,158,132))); c.restore(); c.drawOval(box,st(4.2)); c.drawLine(x-ew*.49,y-eh*.04,x+ew*.49,y-eh*.04,st(7))
    save(d+'head_look.png',lay(a,sk(w,h,draw))); r=json.load(open(d+'rig.json')); r['parts']['head']['faces']['look']='head_look.png'; json.dump(r,open(d+'rig.json','w'))
if __name__=='__main__':
    for n in sys.argv[1:] or ['eyes','digger']: globals()[n]()
