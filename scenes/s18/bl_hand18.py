"""python tools/blend.py "s18 hand" scenes/s18/bl_hand18.py seqs x OUT N     the right, learned hand of scene 33 (its cut 84), open, palm up: 00000 whole, then it comes apart into its leaves and they run to the right, the arm first, the finger tips last (24 pictures a second)"""
import sys,os; q=open('scenes/s33/bl_hand.py',encoding='utf-8').read(); i=q.index("SL='out/frames3d"); a="gone=min(1.,max(0.,(t-OFF-GONE[0]*(1-u))/GONE[1]))**2.2 if t>OFF else 0."; assert a in q
exec(compile(q[:i].replace(a,'gone=min(1.,max(0.,(GT-.26*(1-u))/.34))**1.7'),'bl_hand.py','exec'))
os.makedirs(A[2],exist_ok=True)
for f in range(int(A[3])):
    p=os.path.abspath(f'{A[2]}/{f:05d}.png')
    if os.path.exists(p): continue
    GT=f/24.; build('out/frames3d/s33/slices/00084.npz',3.5); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FRAME',f)
if 1:          # in the same turn of the graphics card: the row of leaves
    print('LEAVES',flush=True); sys.argv=sys.argv[:sys.argv.index('--')+1]+['rd18','list','out/frames3d/s18/leaf',','.join(map(str,range(29))),'1920','64']; exec(compile(open('scenes/s18/bl_reader18.py',encoding='utf-8').read(),'bl_reader18.py','exec'))
print('ALL DONE'); sys.stdout.flush(); os._exit(0)
