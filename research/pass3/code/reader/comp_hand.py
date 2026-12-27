"""The learned hand and the Fool. HAND_SEQ=folder (24 a second) or HAND_PNG + HAND_T"""
import sys,os; sys.path[:0]=['scenes/s02','scenes/s14']
from kit import *; import valley,him,numpy as np
DUR=5.9; W='out/check/reader/w/'; SEQ=os.environ.get('HAND_SEQ',''); PNG=os.environ.get('HAND_PNG','')
BL='castle,patmos,july,clump_b,clump_far,cliff,clump_a'.split(',')
def setup(S): S.V=valley.load(S); S.V.update({n:S.tex(W+f'h_{n}.png') for n in BL}); S.pp={}; him.load(S)
VEL=(.845,.785,.66)
def draw(S,t):
    if PNG: t=float(os.environ['HAND_T'])
    p=step(t); S.camera(x=1760,y=-40,zoom=1.0); hz=dict(flat=.82,flatcol=VEL,sat=.5); f={n:dict(flat=.12,flatcol=VEL) for n in BL}; f.update({n:hz for n in('meadow','bank','bank2','hedge','field','bush_a','bush_b','near_grass','near_grass2','verge')}); f['water']=dict(flat=.10,flatcol=VEL,sat=.9); f['far']=dict(flat=.25,flatcol=(.75,.80,.85))
    valley.draw_valley(S,0.,S.V,acts={},skip=('near_branch','near_tree','flowers','reeds','near_grass','near_grass2'),fx=f); S.camera(x=0)
    fr=int(round(t*24)); png=PNG or f'{SEQ}/{fr:05d}.png'; S.sprite(png,0,70,w=1920,shadow=.42,shadow_off=(-14,46),shadow_blur=26)
    B=him.acts([dict(t=0),dict(t=.4,torso=-5,head=-6,rot=-1.5,mv=3),dict(t=2.2,torso=-4,head=2,rot=-1,mv=3),dict(t=4.1,torso=2,head=6,rot=1.5,mv=4)]); i=max(k for k,b in enumerate(B) if p>=b['t']); b=B[i]; a0=B[max(0,i-1)]; k=round((p-b['t'])*8)+1; u=1. if i==0 or k>=b.get('mv',3) else k/b.get('mv',3); u=u*u*(3-2*u); q={n:(a0[n]*(1-u)+b[n]*u if isinstance(b[n],(int,float)) and n in a0 else b[n]) for n in b}
    face,sw=('worry',{'eyes':'left','brows':'up','mouth':'flat'}) if p<.4 else ('shock',{'eyes':'left'}) if p<2.2 else ('worry',{'eyes':'left','brows':'up','mouth':'o'}) if p<4.1 else ('sad',{'eyes':'left','brows':'up','mouth':'flat'})
    him.draw(S,-672,860,1500.,q,face,sw,p); S.post.update(paper=.42,vig=.34,sat=1.,contrast=1.04,gain=(1.02,1.,.96),bloom=.22)
