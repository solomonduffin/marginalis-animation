"""Fill the sky cache without the GPU: python scenes/s13/warm.py"""
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import sky
class Dummy:
    def tex(s,*a,**k): return None
sky.Sky(Dummy())
