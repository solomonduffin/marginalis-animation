"""The chequerboard round the crooked house once more, finer, for the closer shot."""
import sys; sys.path.insert(0,'scenes/s06'); import ground as G
G.X0,G.X1,G.Y0,G.Y1,G.R=-40,1080,-70,560,2.4; sys.argv=['x','order']; exec(open('scenes/s06/bake_ground.py').read().replace("out(im,'order')","out(im,'order2')"))
