"""s17, the critic's round of 05:18. Two small pieces:
others/dome.png : the round crown of his hood for the turned view (the head picture is cut flat on top; bareheaded his skull looked sawn open). Same pen, same paper. Lies behind the head, over the root of the limp cock's neck.
assets/plates/s17/vellum_gap.png : the skin with the old gold circle worn away beside his hat (it ran exactly into the cock's head like a rod). The last frame of the scene still uses vellum.png, for s18.
python scenes/s17/build_dome.py"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4)
def dome():
    import build_hug as H; from build_turn import paper
    h=np.asarray(Image.open('assets/cut/s17/turn_line/head.png').convert('RGBA')); s=1/3.; W,HT=460,330; ox,oy=20,190          # picture pixel = card pixel; the head's own corner lies at (ox,oy)
    top=[(int(np.argmax(h[:,x,3]>128))*s+oy,x*s+ox) for x in(180,900)]; xl,yl=top[0][1],top[0][0]; xr,yr=top[1][1],top[1][0]
    c=H.spl([(xl-2,yl+42),(xl+4,yl-14),(xl+46,yl-74),(xl+112,yl-102),(xl+182,yl-88),(xr-10,yr-44),(xr+3,yr+6),(xr+2,yr+52)]); d=H.Pen((0,0,W,HT)); d.seed=31; al=np.zeros((HT*4,W*4),np.uint8); cv2.fillPoly(al,[np.round(np.vstack([c,[[xr-20,yr+80],[xl+20,yl+80]]])*4).astype(np.int32)],255,cv2.LINE_AA); al=cv2.resize(al,(W,HT),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    d.line([tuple(p) for p in c[::6]],11,.95,.15,seed=2)
    mx=(xl+xr)/2; d.line([(mx+16,yl-96),(mx+26,yl-50),(mx+24,yl+20)],5.5,.6,.4,seed=3)          # the seam of the hood
    for i in range(7): v=i/6.; x=xr-4-26*(1-v)-6; y=yr-52+60*v; d.line([(x,y),(x-24+5*v,y+9)],4.6,.6,.4,seed=9+i)
    for i in range(4): d.line([(xl+8+9*i,yl+4-24*i),(xl+28+9*i,yl+12-22*i)],4.4,.5,.4,seed=29+i)
    q=np.clip(d.ink*(.45+.55*H.pend(HT,W,33)),0,1); rgb=paper(q,W,HT); Image.fromarray(np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8)).save('assets/cut/s17/others/dome.png'); json.dump(dict(org=[ox,oy]),open('assets/cut/s17/others/dome.json','w')); print('dome',xl,yl,xr,yr)
def gap():
    O='assets/plates/s17/'; a=np.asarray(Image.open(O+'vellum.png')).astype(np.float32); b=np.asarray(Image.open(O+'vellum_plain.png')).astype(np.float32); H,W=a.shape[:2]; K=1.56; Y,X=np.mgrid[0:H,0:W].astype(np.float32); X=X/K-1500; Y=Y/K-760; rad=np.hypot(X,Y); an=np.degrees(np.arctan2(Y,X))%360
    n=cv2.GaussianBlur(np.random.default_rng(5).normal(size=(H,W)).astype(np.float32),(0,0),9); n/=n.std(); k=np.clip((38-np.abs(rad-500))/10,0,1)*np.clip((an-(172+3*n))/9,0,1)*np.clip(((243+4*n)-an)/9,0,1)
    Image.fromarray((a*(1-k[...,None])+b*k[...,None]).clip(0,255).astype(np.uint8)).save(O+'vellum_gap.png',compress_level=2); print('gap')
def front():
    """the turned view gets the jacket of the later front view: its opening and two buttons (the round collar is hidden in scene.py). Writes turn_line/torso_c.png and puts it in the rig"""
    import build_hug as H; d='assets/cut/s17/turn_line/'; a=np.asarray(Image.open(d+'torso.png').convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; p=H.Pen((0,0,w,h)); p.seed=77
    p.line([(128,92),(116,190),(96,300),(84,410),(88,520),(100,618)],9,.92,.2,seed=1)
    for i,y in enumerate((372,436)): x=112-i*4; r=11; p.line([(x+r*np.cos(t),y+r*np.sin(t)) for t in np.linspace(0,6.5,12)],6,.9,.1,seed=3+i); p.line([(x+18,y+2),(x+34,y+3)],5,.7,.4,seed=7+i)
    p.line([(208,560),(170,520),(150,470)],5.5,.6,.5,seed=12); p.line([(232,300),(206,330),(196,372)],5.5,.55,.5,seed=13)
    k=(np.clip(p.ink*(.5+.5*H.pend(h,w,78)),0,1)*(a[...,3]>200))[...,None]; a[...,:3]=a[...,:3]*(1-k)+np.array(H.INK,np.float32)*k; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(d+'torso_c.png'); r=json.load(open(d+'rig.json')); r['parts']['torso']['img']='torso_c.png'; json.dump(r,open(d+'rig.json','w')); print('front')
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or('dome','gap','front'))]
