"""python scenes/s01/after.py cmd...   my own turn-taking: holds my 3D loop back, waits until its present chunk is running (not waiting), runs cmd, lets the loop go on"""
import os,sys,time,subprocess
PID=sys.argv[1]; open('logs/s01_pause','w').close(); Q='logs/queue'
def waiting():
    try: run=open(Q+'/gpu.run').read().strip()
    except OSError: run=''
    return any(f.startswith('gpu-') and f.split('-')[2]==PID for f in os.listdir(Q)) and run!=PID
while waiting(): time.sleep(1)
try: sys.exit(subprocess.call([os.path.abspath(sys.argv[2])]+sys.argv[3:]))
finally:
    if '--hold' not in os.environ.get('HOLD',''): os.remove('logs/s01_pause')
