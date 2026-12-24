"""python tools/log.py "text"   appends to docs/LOG.md with the real clock time"""
import sys,time,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); open('docs/LOG.md','a',encoding='utf-8').write(f"\n**{time.strftime('%H:%M')}** {sys.argv[1]}\n"); print(time.strftime('%H:%M'))
