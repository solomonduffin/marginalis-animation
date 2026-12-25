"""Last change (24 December): his right hand half closed, in two layers, so that the leg of the Compass can lie IN the hand: rh_hpalm (palm, behind the gold), rh_hfing (four fingers and thumb, in front of it). Pen and skin of bake_v2.py, own drawing, no new source."""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
q=open(os.path.join(HERE,'bake_v2.py'),encoding='utf-8').read(); q=q[:q.index("if __name__=='__main__'")]
def R(a,b):
    global q; assert q.count(a)==1,(q.count(a),a); q=q.replace(a,b)
R("half=state=='half'; PALM","half=state in('hpalm','hfing'); PALM")
R("            lay(PALM,1,","            if state=='hpalm': lay(PALM,1,")
R("            zz=blur(","            if state=='hpalm': zz=blur(")
R("            if half:\n                for i,v","            if state=='hfing':\n                for i,v")
R("            else:\n                T=lambda P:rothand(P,196,140,-62)","            elif state=='open':\n                T=lambda P:rothand(P,196,140,-62)")
R("for s in('fist','half','open'): draw(s)","for s in('hpalm','hfing'): draw(s)")
g={'__name__':'v2','__file__':os.path.join(HERE,'bake_v2.py')}; exec(compile(q,'v2','exec'),g); g['hands']()
