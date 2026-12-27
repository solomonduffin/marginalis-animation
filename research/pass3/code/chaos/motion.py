import subprocess,numpy as np
def rd(f,fps=8,w=192,h=108):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'fps={fps},scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(int)
for s in 's02 s09 s10 s25 s11 s12 s13 s16 s17'.split():
    a=rd(f'out/scenes/{s}.mp4'); d=np.abs(np.diff(a,axis=0)); m=(d>10).mean((1,2)); D=d.mean((1,2))
    n=len(m)//8; sec=[m[i*8:i*8+8].mean()*100 for i in range(n)]
    still=(m<.03).mean()*100
    print(s,'dur',len(a)/8,'mean%% px changed per pose %.1f'%(m.mean()*100),'median %.1f'%(np.median(m)*100),'share poses under 3%% changed: %.0f%%'%still,'cuts/shocks>60%%: %d'%((m>.6).sum()))
    print('  per s:',' '.join('%d'%x for x in sec))
