"""Packs all cut figures of the flight into two picture arrays (assets/plates/s30/cards_*.npy + cards.json), so that hundreds of them cost a handful of draw calls. python scenes/s30/flight/pack.py"""
import json,os,glob,numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; O='assets/plates/s30/'; H='assets/cut/hell3/'; D='assets/cut/demons3/'; A2='assets/cut/s02/'; P2='assets/plates/s02/'
idx={}
for d in(H,D):
    for e in json.load(open(d+'index.json')): idx[e['name']]=e
OUT={'ms_pazuzu_head','ms_lamashtu','lk_mask_bird','lk_mask_cobra','fish_house','book_furnace','jp_grin_mask','skate_letter'}      # masks and goddess heads stay out; writing on them: out
tint={os.path.basename(p)[:-4] for p in glob.glob(H+'tint/*.png')}
big={'trunk0','trunk1','bridge_l','bridge_r','fence','sq_antler_big','in_dog_dragon','red_shaggy','cloth_dragger','lens_us','griet','w_oak','w_ltree','boat','horn_hunter','cn_leaner','white_runner','stove_cap','feather_bird','giant','near_right','mid_rock','house_run','whitehorse','castle','beak_hood','gallows','tower_toes','wing_ship','wood_trunk','w_house','knoll','smoke0'}
L=[]      # name, path
for n,e in idx.items():
    if n in OUT: continue
    if e.get('line_only') and n not in tint: continue      # plain engravings look like stickers beside painted figures
    L.append((n,H+'tint/'+n+'.png' if n in tint else e['file']))
for p in sorted(glob.glob(O+'*.png')):
    b=os.path.basename(p)[:-4]
    if b[0]=='_' or b=='flame_all': continue
    L.append((b[2:] if b[:2]=='c_' else b,p))
for n in('d1','d3','d4','d5','d9','d10'): L.append(('dv_'+n,'assets/cut/s25/'+n+'.png'))
for i in range(5): L.append((f'smoke{i}',f'assets/cut/s10/smoke{i}.png'))
L+=[('lens_us','assets/cut/s10/lens_us.png'),('statue','assets/cut/s08/bk/col_1.png'),('giant','assets/plates/hell3/mid_house.png'),('near_right','assets/plates/hell3/near_right.png'),('mid_rock','assets/plates/hell3/mid_rock.png')]
C='assets/cut/s21/'; L+=[('bridge_l',O+'bridge_l.png'),('trunk0',O+'trunk0.png'),('trunk1',O+'trunk1.png'),('bridge_r',O+'bridge_r.png'),('compass','assets/cut/fool/_compass.png'),('castle_may',C+'castle.png'),('barn',C+'barn.png'),('footman',C+'footman8.png'),('flagA',C+'flagA.png'),('flagB',C+'flagB.png'),('swan',A2+'v2/swan1.png'),('swan2',A2+'v2/swan2.png')]
L+=[('house_run',P2+'house_half4.png'),('house_done',P2+'house_done.png'),('whitehorse',A2+'whitehorse.png'),('castle',P2+'castle.png'),('town0',P2+'town0.png'),('town1',P2+'town1.png'),('knoll',P2+'knoll.png'),('rock',P2+'rock.png'),('wood_trunk',P2+'wood_trunk.png'),('fg_reeds',P2+'fg_reeds.png'),('painter',A2+'painter_full.png'),('easel',A2+'easel_2.png'),('plough',A2+'v2/plough.png'),('sheep1',A2+'v2/sheep1.png'),('sheep2',A2+'v2/sheep2.png'),('lamb1',A2+'v2/lamb1.png'),('pig',A2+'v2/pig.png'),('sheepg',A2+'sheep_group.png'),('goose',A2+'goose.png')]
L+=[('t_bapl',A2+'tree_bap_l.png'),('t_bapr',A2+'tree_bap_r.png'),('t_flora',A2+'tree_flora3.png'),('t_mayr',A2+'tree_may_r.png'),('t_round',A2+'tree_round.png'),('t_clump',P2+'clump.png'),('tuft0',P2+'tuft0.png'),('tuft1',P2+'tuft1.png'),('tuft2',P2+'tuft2.png'),('beam',A2+'beam.png')]
L+=[('woman22','assets/cut/s22/raw/woman.png'),('bundle','assets/cut/s22/raw/bundle.png'),('wred','assets/cut/s24/wred_raw.png'),('wblue','assets/cut/s24/wblue.png'),('twigs','assets/cut/s24/bundle.png'),('tower','assets/cut/s09/tower.png'),('marotte',O+'marotte2.png'),('oar','assets/cut/s21/oar.png'),('sun','assets/cut/s09/d_sun.png'),('tub','assets/cut/cast/tub.png')]
seen=set(); arr=[[],[]]; J={}
for n,p in L:
    if n in seen or not os.path.exists(p): 
        if n not in seen: print('missing',n,p)
        continue
    seen.add(n); im=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); im[...,:3]*=im[...,3:]/255; k=1 if n in big else 0; N=(1024,2048)[k]; h,w=im.shape[:2]; m=6; s=min(1.,(N-2*m)/max(h,w)); 
    if s<1: im=cv2.resize(im,(round(w*s),round(h*s)),interpolation=cv2.INTER_AREA)
    h2,w2=im.shape[:2]; c=np.zeros((N,N,4),np.uint8); x,y=(N-w2)//2,(N-h2)//2; c[y:y+h2,x:x+w2]=np.clip(im,0,255).astype(np.uint8); J[n]=dict(arr=k,layer=len(arr[k]),uv=[x/N,y/N,(x+w2)/N,(y+h2)/N],w=w,h=h,px=h2,face=(idx.get(n,{}).get('facing') or 'front').split()[0],trad=idx.get(n,{}).get('tradition',''),pose=idx.get(n,{}).get('pose','')); arr[k].append(c)
for k in(0,1): np.save(O+f'cards_{k}.npy',np.stack(arr[k])); print(k,len(arr[k]),len(arr[k])*(1024,2048)[k]**2*4/1e6,'MB')
json.dump(J,open(O+'cards.json','w'))
