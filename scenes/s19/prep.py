"""Pages with creatures in every margin, for the leaves that turn. python scenes/s19/prep.py"""
import cv2,numpy as np,json
D='research/raw/drolleries/'; K='research/raw/book/'; O='assets/plates/s19/'
L=dict(ape_rabbit=(D+'d5_f5v_ape_rabbit_duel',330,0,3402,2160),axe=(D+'d5_f26v_ape_axe',790,0,3840,2144),hare=(D+'d5_f82r_knight_drops_sword_for_hare',300,724,3975,3308),horse=(D+'d5_f98v_ape_on_horse_target',600,0,3397,1966),nun=(D+'d5_f2v_beaked_nun_dragon_ape',300,0,3529,2270),school=(D+'d5_f146r_ape_school_crowd',640,0,3271,1850),bishop=(D+'d5_f22r_bishop_dragon_ape',842,0,4000,2220),psalter=(K+'throng_ormesby_147v',572,2149,3062,3899),wrestlers=(K+'throng_ormesby_109r',25,1996,2708,3882),green=(K+'throng_noble_80r',110,3799,3710,6330))
for n,(p,x0,y0,x1,y1) in L.items():
    a=cv2.imread(p+'.jpg').astype(np.float32)/255; a=a[y0:y1,x0:x1]; a=cv2.resize(a,(2400,1687),interpolation=cv2.INTER_AREA); l=a.mean(-1); m=l>np.percentile(l,60); med=np.median(a[m],0); a=np.clip(a/med*np.array([.72,.84,.90])[None,None],0,1); a=a**1.12
    yy,xx=np.mgrid[0:1687,0:2400]; e=np.minimum(np.minimum(yy,1686-yy),2399-xx).astype(np.float32); t=np.exp(-e/38)[...,None]*.42; a=a*(1-t*np.array([.75,.5,.32])); cv2.imwrite(O+n+'.jpg',(np.clip(a,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94]); print(n,x1-x0,y1-y0,round((x1-x0)/(y1-y0),2))
P='assets/plates/s19/'
json.dump([['vel_d.jpg','vel_a.jpg'],['vel_b.jpg','vel_c.jpg'],['vel_a.jpg',P+'ape_rabbit.jpg'],[None,P+'psalter.jpg'],[P+'green.jpg',P+'axe.jpg'],[P+'hare.jpg',P+'horse.jpg'],[P+'wrestlers.jpg',P+'nun.jpg']],open('scenes/s19/leaves.json','w'))

# the scans carry writing; the film has none
import runpy; runpy.run_path('scenes/s19/wordless.py')
