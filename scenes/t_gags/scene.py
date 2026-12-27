"""Test of kit/gags.py. Pages of 10 s, eight states each: large and, beside it, at its real small size.  python render.py t_gags --at 5,15,25,...   Sheet: scenes/t_gags/sheet.py. The moving test is reel.py"""
import skia,math,os
from kit import *
from kit import gags as G
PAGE=10.; f=lambda n,*a,**k:(n,a,k)
# function, state, big height, small height, options (dy: ground of the cell moves up)
P1=[('knitter','knit',250,60,dict(rows=9,dy=-90)),('knitter','fly',250,130,dict(rows=12,dy=-250,wind=(1.,.1))),('knitter','slide',240,90,dict(rows=14,dy=-120,rot=-24,ln=1)),('knitter','hold',250,120,dict(rows=12,dy=-90)),('knitter','pull',250,100,dict(rows=9,dy=-90,cuff=1)),
    ('knitter','empty',250,100,dict(rows=0,dy=-90)),('knitter','lap',250,60,dict(dy=-90)),('longneck','shiver',330,200,{}),('longneck','warm',330,80,dict(scarf=1.)),('official','count',340,70,{})]
P2=[('official','stop',340,70,{}),('official','let',340,70,{}),('official','point',340,50,{}),('official','walk',340,50,{}),('official','look',340,50,{}),
    ('official','shoes',330,80,{}),('official','roll',340,50,{}),('goose','graze',240,60,{}),('goose','hiss',300,60,{}),('goose','stand',290,60,{})]
P3=[('goose','walk',290,60,{}),('goose','run',290,130,dict(flip=True)),('goose','swim',250,60,dict(dy=-60)),('goose','family',110,50,dict(dy=-40,dx=50)),('gosling','walk',200,40,{}),
    ('umbrella','stand',340,70,{}),('umbrella','hop',330,120,{}),('umbrella','drop',340,150,{}),('umbrella','feel',340,190,dict(dx=-50)),('umbrella','under',220,70,{})]
P4=[('umbrella','open',360,150,{}),('umbrella','turn',400,150,{}),('umbrella','hold',400,70,{}),('umbrella','dry',340,150,dict(dx=-50)),('umbrella','fly',340,150,dict(dy=-20)),
    ('door','lift',290,110,dict(dx=-70)),('door','try',290,110,dict(dx=-70)),('door','carry',290,110,dict(dx=40)),('door','run',290,120,dict(dx=40)),('door','hold',290,110,dict(dx=-90))]
P5=[('door','hang',290,120,dict(dx=-70)),('door','down',290,100,dict(dx=-70)),('doorpiece','eye',340,100,dict(eye=1.)),('doorpiece','lean',330,100,dict(rot=-9)),('house','no door',300,110,{}),
    ('nest','sit',230,25,{}),('nest','look',230,25,{}),('nest','eggs',250,45,{}),('nest','ark',400,70,{}),('nest','crack',220,70,dict(u=.8))]
P6=[('nest','chick',200,40,{}),('nest','house',300,130,dict(dy=-330)),('cloth','walk',340,160,{}),('cloth','stand',340,50,{}),('cloth','lift',340,60,dict(u=1.)),
    ('cloth','sink',340,90,dict(u=.55)),('cloth','flat',340,90,{}),('cloth','line',330,110,dict(dy=-330)),('child','stand',320,110,{}),('child','turned',320,130,{})]
P7=[('child','near',320,110,{}),('child','reach',320,110,{}),('child','red',320,110,dict(state='stand',red=True)),('washerman','hang',330,70,{}),('washerman','feel',330,70,{}),
    ('washerman','take',330,70,{}),('washerman','carry',300,70,{}),('washing','items',120,40,dict(line=1)),('sun','up',210,90,dict(dy=-170)),('sun','hide',190,90,dict(dy=-170,u=.75))]
P8=[('sun','patch',260,90,dict(dy=-170)),('sun','crooked',210,70,dict(dy=-170)),('fish','walk',330,80,{}),('fish','file',105,38,{}),('fish','toe',330,60,{}),
    ('fish','pour',290,60,{}),('fish','sit',260,60,dict(dy=-70)),('fish','bucket',200,40,{}),('broom','sweep',330,90,dict(heap='gold',dx=-60)),('broom','wait',330,90,{})]
P9=[('broom','look',330,80,{}),('broom','left',330,60,{}),('broom','under',330,60,dict(dx=-80,u=.55)),('painter','fire',330,160,dict(state='paint',canvas='fire',dx=-80)),('painter','chin',200,100,dict(canvas='sitter',sitter=1.02,dx=-90)),
    ('painter','healed',330,120,dict(state='look',canvas='healed',dx=-80)),('sow','run',200,100,{}),('sow','two riders',200,100,dict(state='run',riders=2)),('sow','turn',220,100,{}),('rider','vine',260,70,dict(dy=-20))]
P10=[('rabbits','play',400,60,{}),('rabbits','look',400,60,{}),('rabbits','curtain',400,60,{}),('card','',200,25,dict(dy=-180)),('queue','stand',100,30,dict(q=1)),('queue','turn',100,30,dict(q=1)),('queue','walk',100,30,dict(q=1)),('queue','shoes',100,30,dict(q=1,state='stand',shoes=2)),('scarf','',36,12,dict(sc=1)),('wound','',60,20,dict(wn=1))]
ALL=P1+P2+P3+P4+P5+P6+P7+P8+P9+P10; PAGES=[ALL[i:i+8] for i in range(0,len(ALL),8)]; DUR=PAGE*len(PAGES)
def setup(S): G.setup(S); S.bg=S.tex('assets/plates/s18/vellum_healed.png')
NOFLIP=('scarf','wound','washing','queue','sun','card')
def one(S,n,st,x,y,h,t,o):
    o=dict(o); [o.pop(k,None) for k in('dy','dx')]; s=o.pop('state',st); fn=getattr(G,n)
    if os.environ.get('GAGS_TEST'): fn0=fn; ex=dict(flat=.45,flatcol=(.35,.42,.55),opacity=.9,**({} if n in NOFLIP else dict(flip=True))); fn=lambda *a,**k:fn0(*a,**{**ex,**k})          # test: mirrored and in haze
    if n=='child' and st=='red': return fn(S,x,y,h,t,'stand',red=True)
    if n=='doorpiece': return fn(S,x,y,h,t,**o)
    if n=='house': return fn(S,x,y,h,t)
    if n=='gosling': return fn(S,x,y,h,t,s)
    if o.pop('ln',0): o['line']=[(x-h*.2,y-h*.5),(x-h*.9,y-h*.75),(x-h*1.3,y-h*1.2)]
    if o.pop('cuff',0): o['to']=(x+h*.75,y-h*.6)
    if o.pop('line',0) == 1: return fn(S,(x-h*1.4,y-h*1.6),(x+h*1.4,y-h*1.7),h,t,'shirt cap sheet imp cloth' if h>60 else 'shirt sheet imp cloth')
    if n=='card': return fn(S,x,y,h,1.25)
    if o.pop('q',0): L=[(x-h*1.5,y-h*.1),(x+h*.4,y-h*.25),(x+h*1.6,y-h*.9)]; return fn(S,L,h,t,s,**o)
    if o.pop('sc',0): return fn(S,[(x-h*4,y-h*9),(x,y-h*7),(x-h*2,y-h*4),(x+h*3,y-h*1.5)],h,t,wave=h*.15)
    if o.pop('wn',0): S.sprite(G.A+'post.png',x,y,h=h*5.4,sx=1.6,anchor=(.5,1)); return fn(S,[(x,y-h*.4),(x,y-h*4.6)],h*.32,h*.42,7,k=(step(t)%4)/3,tail=h)
    return fn(S,x,y,h,t,s,**o)
def text(S,s,x,y): S.draw2d(lambda c:c.drawTextBlob(skia.TextBlob(s,skia.Font(skia.Typeface('Georgia'),24)),-len(s)*5.6,6,skia.Paint(AntiAlias=True,Color=0xFF3A2414)),key='tx'+s,x=x,y=y,w=400,h=50,res=1)
def draw(S,t):
    i=min(len(PAGES)-1,int(t/PAGE)); S.camera(0,0,0,1); S.sprite(S.bg,0,0,w=1980,tint=(1.,.95,.84),bright=.86); S.post.update(bloom=.2,vig=.1)
    for k,(n,st,h,hs,o) in enumerate(PAGES[i]):
        x=(k%4)*480-720; y=-60 if k<4 else 480; t=t%PAGE; one(S,n,st,x-80+o.get('dx',0),y+o.get('dy',0),h,t,o); q=o.get('dy',0)*hs/h; one(S,n,st,x+168+o.get('dx',0)*hs/h,y-4+q,hs,t,o); text(S,(n+'  '+st).strip(),x-70,y+36)
