"""which 3D frames the film shows, and which are still to be rendered: writes frames_r1.txt"""
import os,sys; sys.path[:0]=['scenes/s15','.']
import act2,geo
N={0} if 0 else set()
for f in range(int(act2.DUR*24)):
    t=f/24
    if t>=act2.TC: n=min(int(round(act2.old(t)*24)),431); N.add(min(n,359) if t<act2.LOOSE else max(n,360))
L=[2400]+list(range(2430,2450))+list(range(2406,2423))+sorted(N); H={int(x[:-4]) for x in os.listdir('out/frames3d/s15_r1') if x[0] in '0123456789'}; K={int(x[:-4]) for x in os.listdir('out/frames3d/s15_rk') if x.endswith('.jpg')}
open('scenes/s15/frames_r1.txt','w').write(','.join(map(str,L))); print(len(L),'needed,',len([n for n in L if n not in H]),'to render,',len([n for n in L if n not in K]),'to ink',[n for n in L if n not in H][:50])
