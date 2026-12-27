"""stills of the proofs: t 0.5 reader, 1.5 hand, 2.5 loom, 3.5 mirror, 4.5 reader in the tear"""
import sys,os; sys.path[:0]=['scenes/s02','scenes/s14']
from kit import *; import valley,him,numpy as np,skia,random
DUR=20.; W='out/check/alien/w/'; K='assets/cut/s02/'; P2='assets/plates/s02/'
VEL=(.86,.78,.62)
def setup(S):
    S.V=valley.load(S); S.fool=Puppet(S,'assets/cut/fool/motley'); S.pp={}; him.load(S)
def grain(S,k=1.): S.post.update(paper=.42*k,vig=.34,sat=1.0,contrast=1.04,gain=(1.02,1.0,.96),bloom=.25)
def lines(ys,x0,x1,a=1.):
    def f(c):
        p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.6,Color4f=skia.Color4f(.97,.80,.38,.85*a))
        for y,(q0,q1) in zip(ys,zip(x0,x1)): c.drawLine(q0,y,q1,y,p)
    return f
def frame(x,y,w,h):
    def f(c):
        for sw,col in((11,(.28,.15,.06,1)),(8,(.80,.58,.22,1)),(2,(.98,.86,.5,1))): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=sw,Color4f=skia.Color4f(*col)))
    return f
def draw(S,t):
    k=int(t)
    if k==0:
        S.camera(x=430); blank=dict(flat=.80,flatcol=VEL,sat=.4)
        fx={n:blank for n in('castle','clump_a','clump_b','bush_a','bush_b','cliff','patmos','hedge')}
        valley.draw_valley(S,0.,S.V,acts={},skip=('near_branch','near_tree','flowers','reeds'),fx=fx); S.camera(x=0)
        S.sprite(W+'body.png',-150,-10,w=1920,shadow=0)
        X0,X1=36,930; ys=[-388,-272,-156,-40]; ind=[352,352,352,36]
        S.draw2d(lines(ys,[X0+i for i in(340,340,340,0)],[X1,X1,X1,640]),key='ln')
        S.sprite(P2+'castle.png',X0-6,ys[2]+4,h=372,anchor=(0,1),shadow=.35); S.draw2d(frame(X0-14,ys[2]-372,336,384),key='fr')
        rows=[[('tree_round',66),('tree_flora3',84),('tree_patmos',92),('tree_bap_l',96),('tree_flora3',104),('tree_round',98)],
              [('lamb1',44),('sheep2',54),('sheep1',56),('pig',58),('dog',56),('whitehorse',92)],
              [('shepherd',84),('painter_full',90),('ploughman',84),('sower',86),('poet_f',92),('builder_blue',84),('builder_red',86)],
              [('house',92),('barn_may',74),('moathouse',94),('wheel',62),('plough_v',50)]]
        for y,x0,r in zip(ys,[X0+352]*3+[X0+6],rows):
            im=[S.tex(K+n+'.png') for n,_ in r]; ws=[h*i['w']/i['h'] if isinstance(i,dict) else h*i.width/i.height for (n,h),i in zip(r,im)]; x1=X1-8 if y!=ys[3] else 610; gap=(x1-x0-sum(ws))/max(1,len(r)-1); x=x0
            for (n,h),w in zip(r,ws): S.sprite(K+n+'.png',x+w/2,y+2,h=h,anchor=(.5,1),shadow=.30,shadow_off=(3,4),shadow_blur=5,edge=.85); x+=w+gap
        # the next sign on its way up
        S.sprite(K+'tree_round.png',760,92,h=96,rot=-14,anchor=(.5,1),shadow=.25,edge=.85); S.sprite(K+'sheep2.png',905,190,h=58,rot=12,anchor=(.5,1),shadow=.25,edge=.85)
        S.fool.draw(-600,480,250,t=0,pose=dict(head=-16,torso=-3,armL=-10,armR=-14),face='wonder',show=('compass','crown'),flip=True,shadow=.4); grain(S)
    if k==1:
        S.camera(x=2150,zoom=1.0); f={n:dict(flat=.74,flatcol=(.70,.66,.58),sat=.35,contrast=.8) for n in valley.PLANES if n!='sky'}; f['sky']=dict(flat=.35,flatcol=(.20,.26,.42),sat=.7)
        valley.draw_valley(S,0.,S.V,acts={},skip=('near_branch','near_tree','flowers','reeds'),fx=f); S.camera(x=0)
        S.sprite(W+'hand.png',470,140,w=1580,shadow=.35,shadow_off=(-8,16),shadow_blur=16)
        him.draw(S,-690,820,1500.,{**him.P0},'curious',{'eyes':'left','brows':'up'},0.); grain(S)
    if k in(2,3):
        S.camera(x=0); S.sprite(W+('loom' if k==2 else 'mirror')+'.png',0,0,w=1920); grain(S)
    if k==4:
        from kit.tear import tear
        S.camera(x=0); S.sprite('assets/plates/s15/sky_strokes.jpg',0,0,h=1500,tint=(.20,.30,.62)); T=tear(S,0,0,470,0.,between=lambda:S.sprite(W+'body.png',-60,60,w=1920,flip=True)); grain(S)
