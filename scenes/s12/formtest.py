from scene import *
import scene as _s
def draw(S,t): S.camera(0,0,0,1); _s.form(S,t); S.post.update(bloom=.4,paper=.5,vig=.3)
