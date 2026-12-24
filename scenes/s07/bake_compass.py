"""my copy of the Compass without the splinters beside its hinge (the shared one is read only)"""
import cv2,os,shutil,numpy as np; cv2.setNumThreads(4); A='assets/cut/fool/compass/'; B='assets/cut/s07/compass/'; os.makedirs(B,exist_ok=True); shutil.copy(A+'rig.json',B)
for n in('legA','legB','joint'):
    im=cv2.imread(A+n+'.png',-1); k,l,st,_=cv2.connectedComponentsWithStats((im[...,3]>40).astype(np.uint8),connectivity=8); big=[i for i in range(1,k) if st[i,4]>.02*st[1:,4].max()]; keep=cv2.dilate(np.isin(l,big).astype(np.uint8),np.ones((5,5))); im[...,3]*=keep
    if n=='legA': a=im[:520,:1100,3]; im[:520,:1100,3]=np.minimum(a,cv2.dilate(cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27))),np.ones((3,3))))
    cv2.imwrite(B+n+'.png',im,[cv2.IMWRITE_PNG_COMPRESSION,3])
