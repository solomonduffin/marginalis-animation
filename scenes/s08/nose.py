"""The softer nose of the possessed king, for close shots. One line after the puppet is made (any scene: put scenes/s08 on sys.path, or copy these lines):
    from nose import soft_nose
    soft_nose(S,S.king)                 # soft only with the possessed faces: cruel, mad, power, blank
    soft_nose(S,S.fool,always=True)     # soft with every face, for a shot in which the gold leaves him and the nose must not jump
The patch hangs from the bridge of the nose, so the hand-moved jitter of the parts cannot open the line there. It adds one part, 'nose', between the head (z 14) and mouth, eyes, brows (z 14.1 and up). It is chosen by face= in P.draw; swap=dict(nose='soft') or swap=dict(nose='none') overrules. hide=('nose',) works too."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); POSSESSED=('cruel','mad','power','blank')
def soft_nose(S,P,always=False):
    f={k:os.path.relpath(os.path.join(ROOT,'assets/cut/s08',f'nose_{k}.png'),os.path.join(ROOT,P.dir)).replace(os.sep,'/') for k in('soft','none')}
    P.parts['nose']=dict(img=f['soft' if always else 'none'],pivot=[170.,130.],parent='head',at=[230.,570.],scale=1,z=14.05,fx=dict(shadow=0,rim=0,edge=0.),faces={**f,**{n:f['soft'] for n in POSSESSED}})
    for v in f.values(): S.tex(os.path.join(P.dir,v))
    return P
