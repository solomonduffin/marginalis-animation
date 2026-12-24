"""Props and riders, joined on after the bodies are cut: the grey hare's spear, the red hare's horn, the knight on the blue snail."""
from lib import *
import w102,shutil
J=lambda n:json.load(open(CAST+n+'/rig.json')); 
def wr(n,j): json.dump(j,open(CAST+n+'/rig.json','w'),indent=1)
def spear():
    c,a=w102.load('elephant'); m=polym(a.shape,[(716,440),(772,440),(806,1376),(762,1376)]); ys=(440,1376); sh=c.copy(); H=1330; W=170; im=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32); src=np.float32([(724,440),(764,440),(762+4,1376)]); 
    A=cv2.getAffineTransform(np.float32([(722,440),(768,440),(760,1376)]),np.float32([(62,300),(108,300),(62,1300)])); k=cv2.warpAffine(c,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); s=polym((H,W),[(66,250),(104,250),(105,1296),(66,1296)]); k[:310]=k[310:620][::-1]; im=k; al=s
    c2,a2=w102.load('centaur'); hp=polym(a2.shape,[(792,176),(850,150),(945,138),(962,150),(885,214),(806,240)])*a2; q=1.45; th=math.radians(-70); cx,cy=796,210; R_=np.float32([[q*math.cos(th),-q*math.sin(th),85-(q*math.cos(th)*cx-q*math.sin(th)*cy)],[q*math.sin(th),q*math.cos(th),270-(q*math.sin(th)*cx+q*math.cos(th)*cy)]]); hc=cv2.warpAffine(c2,R_,(W,H),flags=cv2.INTER_CUBIC); ha=cv2.warpAffine(hp,R_,(W,H)); im=im*(1-ha[...,None])+hc*ha[...,None]; al=np.maximum(al,ha)
    rg,ia=vector(W,H,lambda c_:[stroke(c_,[(58,276),(85,282),(112,276)],13,w102.INK,250,.8),stroke(c_,[(60,296),(85,302),(110,296)],9,w102.INK,250,.8)]); im=over(im,rg,ia); al=np.maximum(al,ia); al=(al>.5).astype(np.float32); al=cv2.GaussianBlur(al,(0,0),.8); M=dil(al,8); im=im*al[...,None]+w102.PC*(1-al[...,None]); return np.clip(np.dstack([im,M*255]),0,255).astype(np.uint8)
sp=Image.fromarray(spear()); n='rabbit_spear'; j=J(n); sp.save(CAST+n+'/spear.png'); p=j['parts']; pv=p['armR']['pivot']; p['spear']=dict(img='spear.png',pivot=[85,700],parent='armR',at=[pv[0]+(532-362),pv[1]+(268-392)],scale=.92,z=4.9,rest=8); wr(n,j)
n='rabbit_horn'; j=J(n); b=J('bull'); shutil.copy(CAST+'bull/horn.png',CAST+n+'/horn.png'); h=Image.open(CAST+n+'/horn.png'); Image.new('RGBA',h.size,(0,0,0,0)).save(CAST+n+'/horn_none.png'); p=j['parts']; e=p['eye']['at']; p['horn']=dict(img='horn.png',pivot=b['parts']['horn']['pivot'],parent='head',at=[e[0]+(446-345),e[1]+(184-158)],scale=.62,z=6.6,rest=6,faces={'calm':'horn.png',**{k:'horn_none.png' for k in w102.FR}}); wr(n,j)
# the piping pig: the dog's body and bagpipe, the boar's own head and curly tail
import colorsys
if os.path.isdir(CAST+'pigparts'):
    shutil.rmtree(CAST+'pig',ignore_errors=True); shutil.copytree(CAST+'dog',CAST+'pig'); j=J('pig'); p=j['parts']; b=J('pigparts')['parts']
    for f in os.listdir(CAST+'pig'):
        if f.startswith(('eye','head')): os.remove(CAST+'pig/'+f)
        elif f.endswith('.png') and not f.startswith('armR'):
            a=np.asarray(Image.open(CAST+'pig/'+f)).astype(np.float32); l=a[...,:3].mean(-1,keepdims=True); a[...,:3]=np.clip(l+(a[...,:3]-l)*.92+np.array([12,3,-2])*(l/255),0,255); Image.fromarray(a.astype(np.uint8)).save(CAST+'pig/'+f)
    for f in os.listdir(CAST+'pigparts'):
        if f.startswith(('eye','head','tail')): shutil.copy(CAST+'pigparts/'+f,CAST+'pig/'+f)
    hd,ey,tl=p['head'],p['eye'],p['tail']; p['head']=dict(b['head'],at=hd['at'],scale=.98,rest=-14,z=6); p['eye']=dict(b['eye'],z=6.2); p['tail']=dict(b['tail'],at=[tl['at'][0]-8,tl['at'][1]-10],scale=.9,rest=-14,z=.5); wr('pig',j); shutil.rmtree(CAST+'pigparts')
# the rider
n='snail_knight'; j=J(n); k=J('knight'); p=j['parts']; q=.84; SC=J('snail'); sh=p['shell']['pivot']
for kn,nn in dict(body='rider',lance='lance',shield='shield',head='riderhead',legL='riderlegL',legR='riderlegR',eye='ridereye').items():
    d=dict(k['parts'][kn]); f0=d['img']; d['img']=nn+'.png'; shutil.copy(CAST+'knight/'+f0,CAST+n+'/'+nn+'.png')
    if 'faces' in d:
        g={}
        for a_,f in d['faces'].items(): f2='rider_'+f; shutil.copy(CAST+'knight/'+f,CAST+n+'/'+f2); g[a_]=f2
        d['faces']=g
    d['z']=7+d['z']*.1; d['parent']='shell' if kn=='body' else dict(eye='riderhead').get(kn,'rider')
    if kn=='body': d['scale']=q; ft=k['foot']; pv=d['pivot']; d['at']=[sh[0]+(1160-1090)-(1108-1108)*q,sh[1]+(112-712)]; d['pivot']=[ft[0]+28,ft[1]]
    p[nn]=d
j['height']=(820-58)+540; wr(n,j); 
# finishing: these cuts carry their own paper rim, so the kit's rim light is off (it drew pale arcs across every joint); the snails' mouths sit a little further in
for n in 'snail snail_knight rabbit rabbit_horn rabbit_spear hellmouth dog pig cat bull wolf elephant cock sheep centaur boar neck hood snailman knight'.split():
    j=J(n)
    for k_,d in j['parts'].items():
        d['fx']={**d.get('fx',{}),'rim':0}
        if k_=='mouth' and not j.get('mouth_in'): d['at'][0]+=24 if n=='snail' else 12; j['mouth_in']=1
    wr(n,j)
print('extras ok')
