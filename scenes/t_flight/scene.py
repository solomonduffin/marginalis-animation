"""test of s30 shot 5a: python render.py t_flight --at 2 | --preview --smooth"""
import sys; sys.path.insert(0,'scenes/s30/flight')
import flight
DUR=13.5
def setup(S): flight.setup(S)
def draw(S,t): flight.draw(S,t)
