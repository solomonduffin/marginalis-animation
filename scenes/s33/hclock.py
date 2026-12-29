"""The clock of the hand (second 0 = HAND0 of the scene): it stands whole behind the last leaves (one picture, 84); from ARR its clock jumps over JUMP seconds (clock(t): scene second -> hand second), so that the pictures of the fist keep their numbers; F0 to F1 it closes and R0 to R1 it rolls until it lies as his own fists do; INS = cut to the two fists side by side, CLOSE = cut to his face, its leaves leave from OFF."""
HAND0=293/24
ARR,JUMP,WAIT=1.,72/24,15/24          # WAIT: after the cut to his face its clock jumps once more, it leaves sooner
F0,F1,R0,R1,INS,CLOSE,OFF=6.17,7.95,6.17,6.95,163/24,208/24,235/24
GONE=(.22,.52)          # its leaves go one after the other, the arm first: spread, time of each
CAMI=(-324.,137.,1.5)          # the two fists: middle of the picture (px from the middle of the near view) and how near
CAMC=(-255.,95.,1.28)          # his face and the fist
SMALL=.74                      # beside him it has come down nearer to his size
def cam(h): return CAMC if h>CLOSE-.01 else CAMI if h>INS-.01 else (0.,0.,1.)
def clock(t):
    h=round((t-HAND0)*24)/24
    if h<=ARR: return h
    h+=JUMP; return h if h<CLOSE+.02 else h+WAIT
def at(h): return HAND0+h-JUMP          # hand second -> scene second, after the jump
def hand_t(h):
    "where nothing moves one picture is used again and again"
    h=round(h*24)/24
    if h<0: return None
    return 3.5 if h<F0 else 8. if 8.<h<CLOSE-.01 else CLOSE if CLOSE-.01<h<OFF else h
def roll(h):
    "how far it has rolled, in degrees: palm up -> thumb on top, fingers toward us, as his own fists lie"
    u=min(1.,max(0.,(h-R0)/(R1-R0))); return 70.*u*u*(3-2*u)
