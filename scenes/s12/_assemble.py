import json
g=json.load(open('scenes/s12/_gen.json',encoding='utf-8')); m=open('scenes/s12/_mid.py',encoding='utf-8').read()
i=m.index('# ------------------------------------------------------------------ camera (smooth)'); 
form=g['form'].replace('HD','I_OLD')
s=g['head']+'I_OLD=22.625                                         # version 1: he is in the air\nSHIFT_=0\n'+g['setup']+m[i:m.index('def draw(S,t):')]+'# ------------------------------------------------------------------ small drawings\n'+g['heap'].rstrip()+'\n'+g['stone'].rstrip()+'\n'+g['ring'].rstrip()+'\n'+form.rstrip()+'\n# ------------------------------------------------------------------ the evening of s11 is a sheet of paper\n'+g['sheet'].rstrip()+'\n# ------------------------------------------------------------------\n'+m[m.index('def draw(S,t):'):]
s=s.replace('SHIFT_=0\n','')
open('scenes/s12/scene.py','w',encoding='utf-8').write(s); print(len(s))
