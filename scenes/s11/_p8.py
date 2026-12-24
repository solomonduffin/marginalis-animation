"""the shake: he turns his head to the Compass, the other arm hangs, wide swings. Applied once; do not run again"""
f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
a=s.index("    elif n<13: q=1 if n%2"); b=s.index("    else: a=(.5,.95,1.05)[min(n-13,2)]")
s=s[:a]+'''    elif n<13: q=1 if n%2 else -1; ps=dict(root=(3*q,-5*(n%2),0,1,1.02 if n%2 else .98),torso=-5+2*q,head=(0,0,-4+3*q,-1,1),crest=16*q,armR=-52+13*q,foreR=-62-16*q,h_compass=-66+34*q,armL=14,foreLo=8); fc='concentrate'; sw={'brows':'angry'}      # is it broken? he turns his head to it and shakes it hard
'''+s[b:]
s2=s.replace("armL=lerp(26,9,a),foreLo=lerp(58,4,a)","armL=lerp(14,9,a),foreLo=lerp(8,4,a)"); assert s2!=s
import ast; ast.parse(s2); open(f,'w',encoding='utf-8').write(s2)
