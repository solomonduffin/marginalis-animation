"""surfaces cut from the museum photographs -> out/check/solid/tex/"""
import os,numpy as np; from PIL import Image; from scipy import ndimage as nd
R='research/raw/solid3/'; O='out/check/solid/tex/'; os.makedirs(O,exist_ok=True)
def flat(im,s): a=np.asarray(im).astype(np.float32); b=np.stack([nd.gaussian_filter(a[...,c],s,mode='mirror') for c in range(3)],-1); return a/np.maximum(b,4)*a.reshape(-1,3).mean(0)
def save(a,n): Image.fromarray(a.clip(0,255).astype(np.uint8)).save(O+n,quality=95); print(n,a.shape,a.reshape(-1,3).mean(0).round())
def cut(f,box): return Image.open(R+f+'.jpg').convert('RGB').crop(box)
save(flat(cut('panel_back',(500,330,2300,1230)).rotate(90,expand=True),260),'wood.jpg')            # grain runs up
save(flat(cut('lawrence2_back',(1060,1050,1500,2900)),160),'trough.jpg')
save(flat(cut('jesse_back',(1100,900,2700,1380)).rotate(90,expand=True),200),'lime.jpg')
save(flat(cut('gold_a',(140,150,820,860)),300),'goldleaf.jpg')
save(flat(cut('gold_c',(700,330,1100,640)),200),'goldworn.jpg')
a=Image.open(O+'lime.jpg'); a.crop((0,480,480,1600)).save(O+'lime.jpg',quality=95)
b=np.asarray(Image.open(O+'lime.jpg')).astype(np.float32); save(b*np.array([150,108,68.])/b.reshape(-1,3).mean(0)*1.0,'lime.jpg')
