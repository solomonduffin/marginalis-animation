from kit import *
from scenes.t_heavenhell.moves import *
DUR=11.
C='assets/cut/cast/'
N='sitter laundry sewer worrier sulker whome stocking giant little helper violet lute trumpeter waver golden'.split()
def setup(S):
    S.P={n:Puppet(S,C+n) for n in N}; S.bg=S.tex('research/raw/book/vellum_ljs225_endleaf.jpg'); S.tub=S.tex(C+'tub.png')
def seat(S,x,y,h,**k): S.sprite(S.tub,x,y+h*.012,w=h*.29,anchor=(.5,1),**k)
def draw(S,t):
    p=step(t); k=dict(shadow=.4,rim=.4); P=S.P; n=int(t); S.sprite(S.bg,0,0,w=2600); d=lambda q,x,y,h,seed=0,**a: P[q].draw(x,y,h,t=p,seed=seed,**{**k,**a})
    if n==0: seat(S,-660,480,900,**k); d('sitter',-660,480,900); d('laundry',-150,480,760,1,show=('basket',)); d('sewer',310,480,820,2); d('worrier',700,480,800,3)
    elif n==1: [d(q,x,480,900,i) for i,(q,x) in enumerate(zip(('sulker','whome','stocking','giant'),(-700,-250,230,690)))]
    elif n==2:
        for i,(f,q) in enumerate([('vain',preen(p)),('waiting',dict(head=-9,armL=14,foreL=-16,armR=-10,foreR=18)),('shock',dict(head=8,armL=45,foreL=35,armR=-40,foreR=-25,shinL=9,shinR=-8)),('insulted',dict(armL=-8,foreR=-50,armR=8,head=-6)),('pleased',preen(p+2))]): x=-770+i*385; seat(S,x,430,700,**k); d('sitter',x,430,700,i,pose=q,face=f)
    elif n==3:
        d('laundry',-760,480,640,0,pose=dict(legL=10,legR=-10,head=-3),face='tired',show=('basket',)); d('sewer',-420,480,760,1,pose=sew(.55),face='concentrate'); d('worrier',-90,480,740,2,face='shock',pose=dict(wingL=14,head=-5)); d('sulker',230,480,820,3,face='peek',pose=dict(head=-6,earL=10,earR=-8)); d('whome',500,480,800,4,face='innocent',pose=dict(head=4,foreL=8)); d('giant',800,480,860,5,face='shy',pose=dict(head=6,foreL=12,crown=-3))
    elif n==4: [d(q,x,490,h,i) for i,(q,x,h) in enumerate((('little',-600,900),('helper',-190,900),('violet',300,900),('lute',740,840)))]
    elif n==5: d('trumpeter',-680,490,860); d('waver',-60,490,800,1); d('golden',560,490,860,2)
    elif n==6:
        d('little',-560,490,900,0,face='smile',pose=offer(1.4)); d('helper',-250,490,860,1,face='smile',pose=add(dict(armR=8,armL=-6),flap(.6))); d('violet',150,490,860,2,face='joy',pose=add(dict(head=-6),flap(.5))); d('lute',480,490,760,3,face='sing',pose=dict(head=-5,hand=6)); d('trumpeter',780,490,700,4,flip=True,pose=dict(head=-2,wingL=9,wingR=-9,armL=12))
    elif n==7:
        S.sprite(S.bg,0,0,w=2600,tint=(.075,.13,.42)); G=dict(gild=1.,glint=.4,rim=.2,shadow=.5)
        for a in((48,900,-3.),(24,500,5.),(12,235,-8.)):
            for q in hold_hands_ring(a[0],a[1],p,turn=a[2]): P['golden'].draw(t=p,**G,**q)
    elif n==8: d('little',330,1560,2300,0,face=pick(t-8,[(0,'smile'),(.6,'calm'),(.7,'blink'),(.8,'wonder')]),pose=offer(1.4))
    elif n==9:
        S.sprite(S.bg,0,0,w=2600,tint=(.075,.13,.42)); P['golden'].draw(-420,500,950,t=p,gild=1.,glint=.4,rim=.2,shadow=.5); P['golden'].draw(480,500,950,t=p,gild=.55,face='smile',pose=flap(.6),shadow=.5)
    if n==10:    # the family sheet
        for q,x,y,h in SHEET:
            if q=='sitter': seat(S,x,y,h,**k)
            d(q,x,y,h,SHEET.index((q,x,y,h)),**(dict(show=('basket',)) if q=='laundry' else {}))
SHEET=[('sitter',-745,-65,390),('laundry',-425,-65,335),('sewer',-215,-65,390),('worrier',15,-65,380),('sulker',275,-65,400),('whome',455,-65,400),('stocking',650,-65,400),('giant',845,-65,410),('little',-770,455,430),('helper',-590,455,410),('violet',-350,455,420),('lute',-150,455,400),('trumpeter',85,455,380),('waver',440,455,400),('golden',720,455,390)]
