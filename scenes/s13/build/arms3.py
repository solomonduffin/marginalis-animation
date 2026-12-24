"""24 Dec 04:45: his arms in this scene become the shared drawing (docs/cast/FOOL.md, REAL FOREARMS): the fitted sleeves with the gold cuff are cut out of foreL_open / foreR_open of the shared Fool, the fists are the shared ones.
Only the open hand in profile stays the old one of this scene (cloisters_king_nooses): it is much better drawn than the shared open palm, and it is the hand of the key gesture. Joints as before (elbow, wrist), so the hand can turn on the wrist."""
import json,os,numpy as np,cv2
from PIL import Image
A='assets/cut/s13/fool13/'; O='assets/cut/s13/fool13v3/'; B='assets/cut/fool/motley/'; UP='../../fool/motley/'
os.makedirs(O,exist_ok=True); PAD=14; PIV=dict(L=(200.,70.+PAD),R=(220.,70.+PAD)); X=dict(L=(153,250),R=(170,267)); WR=dict(L=(201.,384.+PAD),R=(218.5,384.+PAD))
for s in 'LR':
    q=np.asarray(Image.open(B+f'fore{s}_open.png').convert('RGBA')).astype(np.float32)[:394]; q=np.concatenate([np.repeat(q[:1],PAD,0),q],0); h,w=q.shape[:2]; xx,yy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); al=q[...,3]/255
    px,py=PIV[s]; r=np.hypot(xx-px,yy-py); row=al[int(py)]>.5; e=np.flatnonzero(row); R_=(e[-1]-e[0])/2+.5; cx=(e[-1]+e[0])/2; r=np.hypot(xx-cx,yy-py); al=np.where(yy<py,np.clip(R_-r+.5,0,1),al) # a whole round elbow
    ring=(yy<30)&(r>R_-7); q[ring,:3]=q[int(py),e[0]+2,:3]
    a,b=X[s]; low=yy>PAD+372; al=al*np.where(low,np.clip(xx-a+.5,0,1)*np.clip(b-xx+.5,0,1),1.)*np.clip(PAD+392.5-yy,0,1) # no piece of the old wrist beside the cuff
    q[...,3]=al*255; Image.fromarray(np.clip(q,0,255).astype(np.uint8),'RGBA').save(O+f'fore{s}.png')
J=json.load(open(A+'rig.json')); P=J['parts']
for k,v in P.items():
    if not v['img'].startswith('../'): v['img']='../fool13/'+v['img']
P['armR']['img']=UP+'armR_v3.png'
for s in 'LR': P['fore'+s].update(img=f'fore{s}.png',pivot=list(PIV[s]))
P['handL'].update(at=list(WR['L'])); P['handR'].update(img=UP+'handR_v3.png',pivot=[8.,106.],at=[WR['R'][0],WR['R'][1]+7])
P['tasA'].update(at=[PIV['L'][0]-26,PIV['L'][1]+40],scale=.62,z=8.0); P['tasB'].update(at=[PIV['R'][0]-9,PIV['R'][1]+56],scale=.62,z=5.9)
J['aim']['foreL']=[WR['L'][0]-PIV['L'][0],WR['L'][1]-PIV['L'][1]]; J['aim']['foreR']=[WR['R'][0]-PIV['R'][0],WR['R'][1]-PIV['R'][1]]
json.dump(J,open(O+'rig.json','w'),indent=0); print({k:P[k] for k in('foreL','foreR','handL','handR','tasA','tasB')}); print(J['aim'])
