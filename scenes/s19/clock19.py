"""film time -> the clock of the 3D set, for scene 19 (used by scene.py and book3d19.py). When the snail has lifted its eyes the candle burns 1 s longer (WAIT)."""
import path as PT
WAIT=1.; EYES=12.667; HOLD=(446.4,449.7)
def clock(t):
    if t<EYES: return PT.clock(t)
    e=WAIT+(HOLD[1]-HOLD[0])/24
    if t<EYES+e: return (HOLD[0]+(HOLD[1]-HOLD[0])*(t-EYES)/e)/24
    return PT.clock(t-WAIT)
def hold(t): return PT.sm(PT.pr(t,EYES-.2,EYES+.2))*(1-PT.sm(PT.pr(t,EYES+WAIT,EYES+WAIT+.25)))
