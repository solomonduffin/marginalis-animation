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
