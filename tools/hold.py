"""wait while logs/PAUSE exists (the laptop is without power or internet). At most 9.5 minutes a call."""
import os,time
P=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'logs','PAUSE'); t=time.time()
while os.path.exists(P) and time.time()-t<570: time.sleep(2)
print('STILL PAUSED: run the same command again, timeout 600000 ms' if os.path.exists(P) else 'GO: power and internet are back. Carry on where you were.')
