"""s30 THE RIVER OF DEVILS, AND THE HORN. 20 s. 5a 0-13.5 the flight (scenes/s30/flight), 5b-5d 13.5-20 the bull (horn.py). See NOTES.md"""
import sys; sys.path[:0]=['scenes/s30','scenes/s30/flight']
from kit import *
import flight, horn
DUR=19.75; CUT=13.5
def setup(S): flight.setup(S); horn.setup(S)
def draw(S,t):
    if t<CUT: flight.draw(S,t)
    else: horn.draw(S,t-CUT)
