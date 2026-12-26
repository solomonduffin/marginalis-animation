"""python scenes/s21/look.py out.png x0,y0,x1,y1 cols t,t,t...   crops of CPU frames side by side"""
import sys; a=sys.argv[1:]; sys.path.insert(0,'scenes/s21'); sys.argv=['x']
import numpy as np, cpu
from PIL import Image
b=[int(v) for v in a[1].split(',')]; n=int(a[2]); S=cpu.CPU(1.); cpu.scene.setup(S); R=[S.frame(float(t))[b[1]:b[3],b[0]:b[2]] for t in a[3].split(',')]
while len(R)%n: R.append(np.zeros_like(R[0]))
Image.fromarray(np.concatenate([np.concatenate(R[i:i+n],1) for i in range(0,len(R),n)],0)).save('assets/cut/_inputs/s21/'+a[0])
