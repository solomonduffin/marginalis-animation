"""make the lengths in edit/film.json equal to the finished scene videos: python tools/synclen.py"""
import re,subprocess,os,sys
p='edit/film.json'; s=open(p,encoding='utf-8').read(); o=s
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
for i in range(1,20):
    k=f's{i:02}'; f=f'out/scenes/{k}.mp4'
    if not os.path.exists(f): continue
    d=round(dur(f)*24)/24; m=re.search(rf'\["{k}",([0-9.]+),',s)
    if m and abs(float(m[1])-d)>.01: print(k,m[1],'->',f'{d:g}'); s=s.replace(m[0],f'["{k}",{round(d,4):g},')
if s!=o: open(p,'w',encoding='utf-8',newline='').write(s)
