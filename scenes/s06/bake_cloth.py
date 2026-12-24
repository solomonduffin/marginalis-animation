"""The painted cloth that is lifted away at the start: scene 5's real last picture without the Fool and the Marotte (s05_empty.py), as assets/plates/s06/cloth.png.
This scene prints its own light over everything, so the cloth is corrected until its printed picture equals scene 5's.
  render.py s05 --scene scenes/s06/s05_empty.py --at 15.958 --tag empty        (again whenever scene 5's end changes)
  python scenes/s06/bake_cloth.py start ; then two or three times:  render.py s06 --scene scenes/s06/cloth_only.py --at 0 --tag cloth ; python scenes/s06/bake_cloth.py"""
import sys,numpy as np; from PIL import Image
O='assets/plates/s06/cloth.png'; T=np.asarray(Image.open('out/frames/s05_empty_15.96.png').convert('RGB')).astype(np.float32)
if 'start' in sys.argv: c=T
else:
    M=np.asarray(Image.open('out/frames/s06_cloth_0.00.png').convert('RGB')).astype(np.float32); D=T-M; c=np.asarray(Image.open(O).convert('RGB')).astype(np.float32)+D*.85; print('mean difference before this pass',np.abs(D).mean((0,1)).round(2),'worst 1%',np.percentile(np.abs(D),99).round(1))
Image.fromarray(np.dstack([c.clip(0,255),np.full(c.shape[:2],255.)]).round().astype(np.uint8)).save(O)
