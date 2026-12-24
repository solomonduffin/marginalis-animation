"""python scenes/s19/join.py     the cut from scene 18 to scene 19 in the finished videos: mean difference (of 255) between the last frame of 18 and the first of 19, all, and without the light and what moves at the foot of the page; for comparison the difference between two neighbouring poses inside scene 18. Writes out/handover/s19_first.png and s19_last.png"""
import subprocess as sp,numpy as np,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
from PIL import Image
def n(v): return int(sp.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip().strip(','))
def fr(v,i): r=sp.run(['ffmpeg','-loglevel','error','-ss',f'{max(0,i/24-.001):.4f}','-i',v,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(1080,1920,3)
A,B='out/scenes/s18.mp4','out/scenes/s19.mp4'; a,b=n(A),n(B); x,y,w,z=fr(A,a-1),fr(B,0),fr(A,a-4),fr(B,b-1); d=np.abs(x.astype(int)-y); e=np.abs(x.astype(int)-w)
print('s18',a,'frames, s19',b,'frames; last of 18 against first of 19: mean',round(d.mean(),2),'| above the foot of the page (y<760)',round(d[:760].mean(),2),'| foot',round(d[760:].mean(),2),'| one pose earlier inside s18',round(e.mean(),2),'| last frame of 19: brightest',z.max())
Image.fromarray(y).save('out/handover/s19_first.png'); Image.fromarray(z).save('out/handover/s19_last.png'); Image.fromarray(np.vstack([x,y])[:,::2][::2]).save('out/frames/s19_join.png')
