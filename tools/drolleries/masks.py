"""Step 1: ask the cut server for a clean figure mask for every source figure. Writes assets/cut/_tmp/drol/NAME_a.png (alpha) + NAME_c.png (page crop) on the same crop box."""
import sys,os,json,numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path.insert(0,R+'/tools')
from cut import call
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
T='assets/cut/_tmp/drol/'
D='research/raw/drolleries/'
FIG=dict(
 dog=(D+'w102_f075v_dog_bagpipe.jpg',[3750,5205,4800,6795]),
 rabbit=(D+'w102_f081r_rabbit_belltower.jpg',[2325,5795,2800,6745]),
 cat=(D+'w102_f078v_cat_cymbal.jpg',[3975,5055,4965,6625]),
 wolf=(D+'w102_f078r_wolf_bishop.jpg',[1345,4995,2575,6705]),
 cock=(D+'w102_f077v_cock_censer.jpg',[3940,5290,4970,6275]),
 bull=(D+'w102_f074r_bull_horn.jpg',[1900,5030,3060,6760]),
 elephant=(D+'w102_f073v_elephant_pilgrim.jpg',[3980,5000,4775,6610]),
 centaur=(D+'w102_f082v_centaur_archer.jpg',[3285,5060,4460,6090]),
 horse=(D+'w102_f074v_horse_drum.jpg',[3710,5130,4960,6800]),
 boar=(D+'w102_f080v_boar_digging.jpg',[3900,5520,5450,6230]),
 sheep=(D+'w102_f073r_sheep_bells.jpg',[1760,5040,2620,6520]),
 bear=(D+'w102_f079v_bear_horn.jpg',[4240,5200,4960,6560]),
 ass=(D+'w102_f075r_ass_recorder.jpg',[1850,5060,3000,6820]))
def run(n,src,box,pos=(),neg=(),pad=90):
    im=Image.open(src); W,H=im.size; x0,y0,x1,y1=box; X0,Y0,X1,Y1=max(0,x0-pad),max(0,y0-pad),min(W,x1+pad),min(H,y1+pad); r=call('cut',dict(src=src,box=box,pos=list(pos),neg=list(neg),out=T+n+'_s.png',border=0,holes=.0005,keep=3))
    if 'error' in r: print(n,r); return
    s=np.asarray(Image.open(T+n+'_s.png'))[...,3]; a=np.zeros((H,W),np.uint8); ox,oy=r['origin']; h,w=s.shape; yy0,xx0=max(0,oy),max(0,ox); sub=s[yy0-oy:H-oy,xx0-ox:W-ox]; a[yy0:yy0+sub.shape[0],xx0:xx0+sub.shape[1]]=sub; Image.fromarray(a[Y0:Y1,X0:X1]).save(T+n+'_a.png'); im.convert('RGB').crop((X0,Y0,X1,Y1)).save(T+n+'_c.png',compress_level=1); json.dump(dict(src=src,box=[X0,Y0,X1,Y1]),open(T+n+'.json','w')); print(n,r['score'],(X0,Y0),(X1-X0,Y1-Y0))
if __name__=='__main__':
    for n in (sys.argv[1:] or FIG): run(n,*FIG[n])
