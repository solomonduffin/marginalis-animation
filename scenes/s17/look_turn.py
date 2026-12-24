"""CPU check of the turn and embrace drawings, no GPU queue. python scenes/s17/look_turn.py out.jpg [col]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import look_fool as LF
from look_fool import *
from poses import *
A='assets/cut/s17/'; ARMS=dict(rest=('aL_rest','aR_rest'),open=('aL_open','aR_open'),hug=('aL_hugU','aL_hug','aR_hug')); ALL=[n for v in ARMS.values() for n in v]
def one(im,view,kind,x,y,k,pose,arms=('rest','rest'),mar=None,c=1.,face='happy',swap={}):
    p=Puppet(D,f'{A}{view}_{kind}'); M=p.solve(x,y,1250*k,pose,jitter=0); use=[n for n in ALL if (n in ARMS[arms[0]] and n[1]=='L') or (n in ARMS[arms[1]] and n[1]=='R')]; its=sorted([(11.9 if n=='crest' else q.get('z',0),n) for n,q in p.parts.items() if n not in ALL or n in use]); done=False
    def marotte():
        r=Puppet(D,A+'marotte'); cx,cy,rot,f=mar; q=p.parts['torso']; o=np.array([833 if view=='emb' else 0,940.]); P=M['torso']@np.array([cx-833,cy-TY,1.]); m=r.solve(P[0],P[1],r.h*k*.31/.36,{},rot=rot+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0])),jitter=0,flip=True)
        for n in sorted(r.parts,key=lambda n:r.parts[n].get('z',0)):
            g=r.parts[n]; F=g.get('faces',{}); comp(im,os.path.join(r.dir,F.get(f,g['img']) if F else g['img']),m[n])
    TY=1600-p.parts['torso']['pivot'][1]
    if mar: its=[i for i in its if not 9.15<=i[0]<=9.7]+[(0,'MAR')]+[i for i in its if 9.15<=i[0]<=9.7]
    for z,n in its:
        if n=='MAR': marotte(); continue
        pass
        if n=='crest': LF.crest(im,f'{A}{view}_{kind}',M[n],c); continue
        q=p.parts[n]; f=q.get('faces',{}); i=f.get(swap.get(n,face),q['img']) if f else q['img']; comp(im,os.path.join(p.dir,i),M[n])
if __name__=='__main__':
    kind=sys.argv[2] if len(sys.argv)>2 else 'line'; k=.60; im=np.tile(np.array((214,188,140),np.float32),(1640,2560,1)); F=lambda **q:{**{a:b for a,b in SIT0.items() if a not in('armL','foreL','armR','foreR','tasA','tasB')},**q}; T=lambda **q:{'neck':(-4,0,6),'torso':-2,'earL':-10,'earR':14,**q}
    one(im,'turn','line',430,790,k,T(),c=1.,swap=dict(eyes='left',brows='up',mouth='flat')); one(im,'emb',kind,1290,790,k,F(torso=-4),swap=dict(eyes='left',brows='up',mouth='o')); one(im,'emb',kind,2130,790,k,F(torso=2,neck=(-2,0,6)),('open','open'),swap=dict(eyes='left',brows='up',mouth='smile'))
    one(im,'emb',kind,430,1600,k,F(torso=7,neck=(-4,0,4)),('hug','open'),(985,1640,-10,'delight'),face='shock'); one(im,'emb',kind,1290,1600,k,F(torso=-4,neck=(-13,-8,14)),('hug','hug'),(970,1650,-14,'happy'),swap=dict(eyes='closed',brows='sad',mouth='wobble')); one(im,'emb','col',2130,1600,k,F(torso=-4,neck=(-13,-8,14)),('hug','hug'),(960,1650,-11,'laugh'),face='laugh')
    Image.fromarray(im.clip(0,255).astype(np.uint8)).save(sys.argv[1],quality=92)
