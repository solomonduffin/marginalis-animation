"""takes the very last frame of the finished s11, which s12 rolls away like a sheet of paper. Run again whenever out/scenes/s11.mp4 has changed (no GPU), then render s12:
.venv/Scripts/python.exe scenes/s12/last11.py"""
import cv2
v=cv2.VideoCapture('out/scenes/s11.mp4'); n=int(v.get(7)); f=None
for i in range(n,n-12,-1):
    v.set(1,i-1); ok,f=v.read()
    if ok: break
assert f is not None; cv2.imwrite('assets/plates/s12/end11.png',f); print('frame',i,f.shape)
