from kit import *
import sys,math; sys.path.insert(0,'scenes/s13'); from sky import Sky; from angels import *
DUR=21.
def setup(S): S.sky=Sky(S); S.an=Angels(S)
def draw(S,t):
    if t<2:
        S.sky.draw(4,1,calm=(0,0,700,.7),t=t)
        for i in range(6): x=-800+i*320; S.an.draw(x,-300 if i%2 else -260,470,0,look=i+int(t)*6,hl=(x-150,-220),hr=(x+150,-200),skirt=3)
        for i in range(6): x=-800+i*320; S.an.draw(x,240,470,0,look=i+6,hl=(x-150,320),hr=(x+150,290),skirt=-3)
    elif t<4: S.sky.draw(4,1,calm=(0,0,700,.9),t=t); S.an.draw(100,-100,1000,0,look=0,hl=(-350,-120),hr=(420,60),hands=('hand_offer','hand_a'))
    S.post.update(bloom=.5,paper=.4)
