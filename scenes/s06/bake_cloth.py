"""The painted cloth that is lifted away at the start: scene 5's real last picture without the Fool and the Marotte (s05_empty.py), as assets/plates/s06/cloth.png.
This scene prints its own light over everything, so the cloth is corrected until its printed picture equals scene 5's.
  render.py s05 --scene scenes/s06/s05_empty.py --at 15.958 --tag empty        (again whenever scene 5's end changes)
  python scenes/s06/bake_cloth.py start ; then two or three times:  render.py s06 --scene scenes/s06/cloth_only.py --at 0 --tag cloth ; python scenes/s06/bake_cloth.py"""
import sys,numpy as np; from PIL import Image
O='assets/plates/s06/cloth.png'; T=np.asarray(Image.open('assets/cut/_inputs/s06/s05_empty_15.96.png').convert('RGB')).astype(np.float32)
if 'start' in sys.argv: c=T
else:
    import os; assert os.path.getmtime('out/frames/s06_cloth_0.00.png')>os.path.getmtime(O),'this still is older than the cloth: render it again first'
    M=np.asarray(Image.open('out/frames/s06_cloth_0.00.png').convert('RGB')).astype(np.float32); D=T-M; c=np.asarray(Image.open(O).convert('RGB')).astype(np.float32)+D*.85; print('mean difference before this pass',np.abs(D).mean((0,1)).round(2),'worst 1%',np.percentile(np.abs(D),99).round(1))
Image.fromarray(np.dstack([c.clip(0,255),np.full(c.shape[:2],255.)]).round().astype(np.uint8)).save(O)
# after the last pass the cap of the kneeling man, which hides the tips of the Fool's shoes, is cut out of the same cloth; its outline comes from bake_flat.py (flat_front.png)
import cv2; c=np.asarray(Image.open(O)).copy(); a=np.asarray(Image.open("assets/plates/s06/flat_front.png").convert("RGBA"))[...,3].astype(np.float32); m=np.zeros_like(a); m[700:790,880:1070]=1; c[...,3]=(a*cv2.GaussianBlur(m,(0,0),2)*(np.arange(1080)[:,None]>703)).clip(0,255).astype(np.uint8); Image.fromarray(c).save("assets/plates/s06/cloth_cap.png")
