import sys; sys.path[:0]=['.','out/check/dim']; from prep_worm import comp
comp(dict(torso=-2,head=-3,crest=6,armL=8,foreLo=6,armR=-8,foreR=-6),'curious',('crown','openL'),k=4).save('out/check/solid/card.png')
