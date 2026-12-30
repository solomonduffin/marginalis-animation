"""python tools/scenes_doc/make.py   builds docs/SCENES.md from part1-3.txt here ({x} = second in the scene, becomes film time) and checks it. Write changes into the parts, not into docs/SCENES.md; run it after every new length."""
import json,re,subprocess as sp,sys
from decimal import Decimal as D,ROUND_HALF_UP as H
O=[];t=0;C=json.load(open('edit/film.json'))
for s,l,n in C['scenes']:
    if s in C['skip']: continue
    f=round(l*24); O.append((s,n,t,f)); t+=f
ST={s:a for s,_,a,_ in O}; LEN={s:f for s,_,_,f in O}
def fmt(x,q):
    x=D(x).quantize(D(q),H); m=int(x//60); r=x-60*m; a,_,b=f'{r:f}'.partition('.'); b=b.rstrip('0'); return f'{m}:{int(a):02d}'+('.'+b if b else '')
def ft(s,x):
    assert 0<=float(x)<=LEN[s]/24+1e-6,(s,x); return fmt(D(ST[s])/24+D(x),'0.1')
def head(fr): return fmt(D(fr)/24,'0.01')
def sub(cur,txt):
    def g(m):
        s=m[1][:-1] if m[1] else cur; a,_,b=m[2].partition('-'); A=ft(s,a)
        if not b: return A
        assert float(b)>=float(a); B=ft(s,b); return A if A==B else f'{A} to {B}'
    r=re.sub(r'\{(s\d+:)?([\d.\-]+)\}',g,txt); assert '{' not in r,(cur,re.findall(r'.{20}\{.{20}',r)); return r
S={}
for p in '123':
    for b in re.split(r'^@@ ',open(f'tools/scenes_doc/part{p}.txt',encoding='utf-8').read(),flags=re.M)[1:]:
        h,_,body=b.partition('\n'); s,n,f=[q.strip() for q in h.split(' | ')]; assert s not in S; S[s]=(n,f,sub(s,body.strip()))
assert set(S)==set(ST),set(S)^set(ST)
end=t; tail=round(C['tail']*24)
o=f"""# The film, scene by scene

Version 4, 29 December 2026: {len(O)} scenes, {head(end)} and two seconds of black, {head(end+tail)} in all. Written from the scene notes and, where they were unclear, from the finished pictures. All times are film times unless "in the scene" is said. This is the page to use when Solomon names a time or a moment.

**Scene numbers are not the order of the film.** To get the second inside a scene, take away the start of the scene. Starts and lengths come from `edit/film.json` (`.venv/Scripts/python.exe edit/film.py times`); in the text times are rounded to a tenth of a second. If a length changes, every later time on this page is wrong.

**Solomon has seen version 3 and answered it; version 4 they have not seen yet.** What stands under "Solomon." was said about version 1 (first critique), about version 2 (second critique), about the ideas for version 3 (third pass) or about the finished version 3 (third critique). Times inside their words are times of the version they saw. "Not named in the third critique" means that they have seen the scene in version 3 and said nothing about it.

**What is new in version 4:** s01, s21 to s24 and s02 (shorter, no goose, nobody points, a new story for the Fool), s28 (no sow at the end), s32 and s13 (no hole in the angel scene), s40 (a slow endless window), s16 (longer mathematics), s17 to s19 (a much shorter end, without a last hole). All other scenes are those of version 3.

"The viewers" are three AI viewers (a stranger, an editor, an auditor) of a rough cut of version 3, the fourth one, of 29 December, before its last repairs; the times in their reports (`research/pass3/viewers_rough4.txt`) belong to that cut, not to this page. What they said about scenes that are new in version 4 is left out where it is no longer true.

| Film time | Scene | Name | Seconds | What he feels |
|---|---|---|---|---|
"""
for s,n,a,f in O: o+=f"| {head(a)} to {head(a+f)} | {s} | {S[s][0]} | {f'{round(f/24,2):.2f}'.rstrip('0').rstrip('.')} | {S[s][1]} |\n"
o+="\n`scenes/sNN/NOTES.md` has more: every beat and sound event with its time, how the scene is built, its traps.\n"
for s,n,a,f in O: o+=f"\n## {head(a)}  {S[s][0]} ({s})\n\n{S[s][2]}\n"
o+="""
## Scenes that are out of the film

These five were in version 2. Their folders stay, because other scenes load files from them. The reasons come from the changelist (`history/CHANGELIST_version_3.md`) and from Solomon's words; the diary of version 3 does not give them.

- **s10, The flood.** The burst (s26) took its place, with the best of it. The horn is in s30, "shut, and burst wider" in s31.
- **s25, The demons' hour.** Hell lands on the valley (s27) took its place. Solomon on that part of version 2: "Everything from 4:35 to 5:35 is way too slow and uninteresting."
- **s11, The town besieged.** Threshing day (s28) took its place; the sun as a cork became a scene of its own (s29).
- **s12, The ten thousand forms.** The brake (s32) was built out of it. The many-headed being stays; the changelist sends the strangers from other paintings into the crowd of demons.
- **s14, The builders of the impossible.** The Reader (s33) took its place. Solomon: "But to be honest, I'm not a fan of the Aztec God scene."

## Weak in the whole film

- s34 to s40 are visions in a row. Two of the three viewers of version 3 named this stretch as the one that tires, because the Fool is often absent or wants nothing in it. Solomon asked for such scenes ("Just cool things that happen") and did not name it as a fault in the third critique. In version 4 it is longer, because the rose window is.
- The new 3D scenes are made at low settings and are a little soft. This stays so until Solomon gives the go ahead.
- All sound is temporary. Solomon has said nothing about the sound of version 3; the sound of version 4 has been heard by nobody and was only measured.
- Flashing light (`tools/flash.py`, limit 3 a second): s01, s27, s29, s30 and s35 reach 3.5 to 4 in light; in red light s28 has 4, s29 5, s30 5.5 and s27 6.5, clearly over the limit. Before a public showing the film needs a proper test for photosensitive viewers.
"""
open('docs/SCENES.md','w',encoding='utf-8',newline='\n').write(o)
# ---- checks on the written file
x=open('docs/SCENES.md',encoding='utf-8').read(); T={}
for L in sp.run([sys.executable,'edit/film.py','times'],capture_output=True,text=True).stdout.splitlines():
    m=re.match(r'(s\d+) (\d+):([\d.]+) \+([\d.]+)',L)
    if m: T[m[1]]=(int(m[2])*60+float(m[3]),float(m[4]))
sec=lambda q:int(q.split(':')[0])*60+float(q.split(':')[1])
rows=re.findall(r'^\| ([\d:.]+) to ([\d:.]+) \| (s\d+) \| (.*?) \| ([\d.]+) \|',x,re.M); heads=re.findall(r'^## ([\d:.]+)  (.*) \((s\d+)\)$',x,re.M)
assert [r[2] for r in rows]==list(T)==[h[2] for h in heads]
for r,h in zip(rows,heads):
    a,l=T[r[2]]; assert abs(sec(r[0])-a)<.006 and abs(sec(h[0])-a)<.006 and abs(sec(r[1])-a-l)<.016 and abs(float(r[4])-l)<.011 and r[3]==h[1],(r,h,a,l)
print(len(rows),'rows,',len(heads),'sections, all starts and lengths equal film.py times')
W=re.sub(r'\s+',' ',open('docs/SOLOMON.md',encoding='utf-8').read().replace('\n> ',' ')); bad=0;k=0
norm=lambda q:re.sub(r'\s+',' ',q)
for m in re.findall(r'^\*\*Solomon\.\*\*.*$|^- .*Solomon.*$',x,re.M):
    m=m.replace('"hand offering"','~hand offering~')
    for q in re.findall(r'"([^"]+)"',m):
        k+=1; q=q.replace('~','"'); c=[q,q.rstrip('.,')]
        if not any(norm(z).lower() in W.lower() for z in c): bad+=1; print('NOT FOUND:',q)
        elif norm(q) not in W: print('  punctuation or case differs:',q)
print(k,'quotes checked,',bad,'not found')
for s,b in ((s,S[s][2]) for s in S):
    for w in ('Why it is there.','What happens.','Solomon.','Weak points we know of'): assert w in b,(s,w)
    if 'Done about it.' not in b: print('no "Done about it":',s)
print(len(x),'characters')
