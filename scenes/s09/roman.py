"""Roman numerals (letters!) off the pink ring of the calendar wheel; the little moon faces stay. Run once after letters.py. The original is kept in assets/cut/s09/lettered3/"""
import cv2,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import letters as L
O='assets/cut/s09/'; K=O+'lettered3/'; os.makedirs(K,exist_ok=True)
if not os.path.exists(K+'d_band.png'): cv2.imwrite(K+'d_band.png',cv2.imread(O+'d_band.png',-1))
im=cv2.imread(K+'d_band.png',-1); q=1900/1500.; k=im.shape[0]/1900.
B=[(648,270,677,297),(791,272,818,298),(576,288,602,319),(396,396,430,434),(356,454,385,481),(300,582,319,607),(281,636,307,683),(276,720,297,743),(279,780,303,808),(291,850,319,881),(316,906,361,979),(348,984,379,1013),(438,1078,475,1112),(544,1148,588,1189),(688,1195,723,1221),(832,1181,867,1207),(1068,1053,1103,1089),(1148,932,1181,969),(1197,800,1225,829),(1197,732,1225,765),(1201,664,1223,689),(1189,604,1215,633),(1156,534,1187,563),(1084,420,1119,451),(974,330,1021,367)]
L.off(im,[tuple(v*q for v in b) for b in B],k,thr=16,kk=33,rad=5); L.wr('d_band',im)
if len(sys.argv)>1:
    import numpy as np
    f=im.astype(float); a=f[...,3:]/255; cv2.imwrite(sys.argv[1],cv2.resize((f[...,:3]*a+255*(1-a)).astype(np.uint8),(1500,1500),interpolation=cv2.INTER_AREA)[230:1260,230:1270])
