"""Run after bake_flat.py: takes out the slow, broad colour difference between this scene's frame 0 and the last frame of scene 5's final (out/scenes/s05.mp4), sheet by sheet. Details are left alone.
python scenes/s06/bake_match.py CPU_STILL.jpg          with the CPU stand-in's still (first pass)
python scenes/s06/bake_match.py first.png gpu          with the first frame of this scene's own final (second pass, finer; once for each final)
A still of scene 5 can stand in for its final: add out/frames/s05_15.95.png"""
import sys,subprocess,importlib.util; sys.path[:0]=['scenes/s06','.']
import numpy as np, cv2; from PIL import Image; from cpu import CPU
cv2.setNumThreads(4); O='assets/plates/s06/'; W,H=1920,1080
REF=next((q for q in sys.argv[2:] if q.endswith('.png')),None)
if REF: T=np.asarray(Image.open(REF).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
else:
    r=subprocess.run(['ffmpeg','-v','error','-sseof','-0.05','-i','out/scenes/s05.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; T=np.frombuffer(r,np.uint8)[:W*H*3].reshape(H,W,3).astype(np.float32)
L={n:np.asarray(Image.open(O+f'flat_{n}.png').convert('RGBA')).astype(np.float32).copy() for n in('back','tub','front')}
GPU='gpu' in sys.argv[2:]
if not GPU: subprocess.run([sys.executable,'scenes/s06/cpu.py','0.0','--s','1'],check=True)
M=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((W,H),Image.LANCZOS) if GPU else Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)[:H,:W]
D=T-M; fa=L['front'][...,3]/255; ta=L['tub'][...,3]/255; yy,xx=np.mgrid[:H,:W]; fool=((abs(xx-960)<250)&(yy>180)&(yy<760)).astype(np.float32)
def slow(m,s): m=m*(np.abs(D).max(-1)<70); k=cv2.GaussianBlur(m,(0,0),s); return cv2.GaussianBlur(D*m[...,None],(0,0),s)/np.maximum(k,1e-4)[...,None]*np.clip(k*30,0,1)[...,None]
print('before',np.abs(cv2.GaussianBlur(D,(0,0),30)).mean((0,1)).round(1))
for n,m in(('back',(1-fa)*(1-ta)*(1-fool)),('front',fa)): L[n][...,:3]+=slow(m.astype(np.float32),42)*.92; Image.fromarray(L[n].clip(0,255).astype(np.uint8)).save(O+f'flat_{n}.png')
if GPU: sys.exit()
subprocess.run([sys.executable,'scenes/s06/cpu.py','0.0','--s','1'],check=True)
M=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)[:H,:W]; print('after',np.abs(cv2.GaussianBlur(T-M,(0,0),30)).mean((0,1)).round(1))
