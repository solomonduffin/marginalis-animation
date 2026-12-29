"""s30 THE RIVER OF DEVILS, AND THE HORN. 20 s. 5a 0-13.75 the flight (scenes/s30/flight), 5b-5d 13.75-20 the bull (horn.py). See NOTES.md"""
import sys; sys.path[:0]=['scenes/s30','scenes/s30/flight']
from kit import *
import flight, horn
DUR=20.; CUT=13.75; WIDE=13.25      # flight time runs from 0 to 14: a quarter of a second is saved between 3 and 4 (WARP)
WARP=lambda t: t if t<3 else t+.25*min(1.,t-3)
def setup(S): flight.setup(S); horn.setup(S)
def draw(S,t):
    if t<CUT: flight.draw(S,WARP(t))
    else: horn.draw(S,t-WIDE)      # half a second of the wide picture is given to the Marotte; everything after it stands at its old time
