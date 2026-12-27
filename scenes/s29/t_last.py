import sys; sys.path.insert(0,'scenes/s29/flight0')
from kit import *
import flight
DUR=1.
def setup(S): flight.setup(S)
def draw(S,t): flight.draw(S,t-.875)
