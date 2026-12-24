"""Move sounds when the picture moves.
  python audio/retime.py s09 12.0=12.25 14.5=14.75     every cue that starts within 0.03 s of the old time goes to the new one (protected silences and curves inside a cue move with their cue)
  python audio/retime.py s09 --from 14 --to 23 --by 0.25    everything from 14 up to 23 s moves by 0.25
  python audio/retime.py s05 --use old|new              some scenes have two tables in audio/cues/alt: old = the picture before the critics' round, new = after it. This puts one of them in use; the table that was in use is kept as alt/sNN_before.json
  python audio/retime.py s09 --list                    the cue table: time, key, sound, note
Then: python audio/mix.py --patch s09 ; python audio/sync.py s09"""
import json,sys,argparse,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); a=argparse.ArgumentParser(); a.add_argument('scene'); a.add_argument('moves',nargs='*'); a.add_argument('--from',dest='f',type=float); a.add_argument('--to',type=float,default=1e9); a.add_argument('--by',type=float); a.add_argument('--use'); a.add_argument('--list',action='store_true'); o=a.parse_args()
p=f'audio/cues/{o.scene}.json'; C=json.load(open(p,encoding='utf-8')); n=0
def save(p,C): C=sorted(C,key=lambda c:c['t']); open(p,'w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in C)+'\n]\n')
if o.use: q=f'audio/cues/alt/{o.scene}_{o.use}.json'; N=json.load(open(q,encoding='utf-8')); save(f'audio/cues/alt/{o.scene}_before.json',C); save(p,N); print(o.scene,'now uses',q); raise SystemExit
if o.list: [print(f"{c['t']:8.3f}  {c.get('key',''):28s} {c['s']:30s} {c.get('note','')[:90]}") for c in sorted(C,key=lambda c:c['t'])]; raise SystemExit
for c in C:
    d=None; at=c.get('at',c['t'])
    if o.by is not None and o.f is not None and o.f-1e-6<=at<o.to: d=o.by
    for m in o.moves:
        x,y=map(float,m.split('='))
        if abs(at-x)<.03: d=y-x
    if d is not None:
        c['t']=round(c['t']+d,4); n+=1
        if 'at' in c: c['at']=round(c['at']+d,4)
save(p,C); print(o.scene,n,'cues moved')
