"""s15: small sheets for Blender. Walk cycles (8 poses, painted on the CPU from the shared villager rigs) and the pop-up pieces.
   python scenes/s15/sprites.py -> assets/cut/s15/w_NAME_K.png , p_NAME.png"""
import sys,os,types,math,json; import numpy as np,cv2; from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); pk=types.ModuleType('kit'); pk.__path__=[R+'/kit']; sys.modules['kit']=pk; sys.path.insert(0,R+'/scenes/t_villagers')
from kit.puppet import Puppet; from kit.motion import walk,dangle,add
from moves import VWALK
class D: tex=staticmethod(lambda *a:None)
OUT='assets/cut/s15/'; os.makedirs(OUT,exist_ok=True)
def paint(p,M,W,H,face=None,show=(),mface=None):
    S=np.zeros((H,W,4),'f4'); hid=set()
    for g in show: hid|=set(p.rig.get('hides',{}).get(g,()))
    for n in sorted(p.parts,key=lambda n:p.parts[n].get('z',0)):
        q=p.parts[n]
        if n in hid or (q.get('grp') and q['grp'] not in show): continue
        f=q.get('faces',{}); im=f.get(face,q['img']) if f else q['img']; a=np.asarray(Image.open(os.path.join(p.dir,im)).convert('RGBA')).astype('f4')/255; a[...,:3]*=a[...,3:]; m=M[n]; sc=math.sqrt(abs(np.linalg.det(m[:2,:2])))
        if sc<.7: k=max(.05,sc*1.3); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([1/k,1/k,1])
        b=cv2.warpAffine(a,m[:2],(W,H),flags=cv2.INTER_LINEAR); al=b[...,3:]; sh=np.clip(cv2.GaussianBlur(np.roll(al[...,0],(4,3),(0,1)),(0,0),4)[...,None]*.35,0,1)*S[...,3:]; S[...,:3]*=1-sh; S=S*(1-al)+b
    return S
def save(S,f,rim=3):
    """unpremultiply, and grow a thin warm paper edge"""
    a=S[...,3]; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rim+1,)*2); g=cv2.GaussianBlur(cv2.dilate((a>.5).astype('f4'),k),(0,0),1.); rgb=S[...,:3]+np.array([.80,.72,.57],'f4')*(1-a[...,None]); rgb=np.where(g[...,None]>.02,rgb,np.array([.80,.72,.57],'f4')); Image.fromarray((np.clip(np.dstack([rgb,g]),0,1)*255).astype('u1')).save(f)
if __name__=='__main__':
    H=460; W=430; names=sys.argv[1:] or ['vil_yellow','vil_green','vil_redhood','vil_orange','vil_pilgrim','vil_redlady','vil_pointer','wrk_hod','ploughman_rig','poet_rig','vil_pinkrobe','vil_astronomer']; sheet=[]
    for n in names:
        try: p=Puppet(D,'assets/cut/cast/'+n)
        except Exception as e: print('no',n,e); continue
        row=[]
        for k in range(8):
            P=VWALK(p,k/8.,H*.86,rate=1.); S=paint(p,p.solve(W/2,H-14,H*.86,P,jitter=.6,seed=5,t=k/8.),W,H); save(S,f'{OUT}w_{n}_{k}.png'); row.append(S[...,:3]+(1-S[...,3:])*np.array([.5,.55,.6]))
        sheet.append(np.concatenate(row[::2],1))
    try:
        p=Puppet(D,'assets/cut/fool/marotte')
        for k in range(8):
            u=k/8.; hop=abs(math.sin(math.pi*u*2)); S=paint(p,p.solve(W/2,H-14-hop*60,H*.62,add({'root':8*math.sin(2*math.pi*u)},{'head':6*math.sin(4*math.pi*u)}),flip=True,jitter=.6,t=u),W,H,face='worry'); save(S,f'{OUT}w_marotte_{k}.png')
            if k==0: sheet.append(np.concatenate([S[...,:3]]*4,1))
    except Exception as e: print('marotte',e)
    a=np.concatenate(sheet)[::1]; Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((a.shape[1]//2,a.shape[0]//2)).save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s15/walkers.jpg')
    # pop-up pieces: trimmed, with the same edge
    def piece(src,dst,box=None,H=900,rim=3,poly=None):
        im=Image.open(src).convert('RGBA'); im=im.crop(box) if box else im
        if poly: 
            from PIL import ImageDraw; m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); a=np.asarray(im).copy(); a[...,3]=np.minimum(a[...,3],np.asarray(m)); im=Image.fromarray(a)
        im=im.crop(im.getbbox()); k=min(1.5,H/im.size[1]); im=im.resize((int(im.size[0]*k),int(im.size[1]*k)),Image.LANCZOS); a=np.asarray(im).astype('f4')/255; a=np.pad(a,((8,0),(8,8),(0,0))); a[...,:3]*=a[...,3:]; save(a,OUT+dst,rim)
    C='assets/cut/s02/'
    for f in('tree_round','tree_flora','moathouse','barn_may','sheep1','sheep2','cow1'): piece(C+f+'.png','p_'+f+'.png')
    Image.open('assets/plates/s02/castle.png').convert('RGBA').save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s15/castle.png')
    piece('assets/plates/s02/castle.png','p_castle.png',box=(95,130,948,785),H=1300,poly=[(0,655),(0,470),(8,320),(100,320),(112,510),(180,495),(170,230),(205,125),(310,140),(335,258),(372,258),(368,110),(425,5),(505,130),(512,355),(675,415),(700,290),(775,225),(853,300),(853,655)])
