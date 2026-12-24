"""test: scene 10 with the drawn rift light"""
import sys,os; sys.path.insert(0,'scenes/s10')
import world,importlib,kit.riftlight as rl
importlib.reload(rl)
world.rift=lambda S,x,y,r,white=0.,pw=1.08,side=-1.: rl.rift(S,x,y,r,white,side=side)
exec(compile(open('scenes/s10/scene.py',encoding='utf-8').read(),'scenes/s10/scene.py','exec'))
