import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,'scenes/s17')
from look_peak import look
for i,(t,k) in enumerate(((22.75,'col'),(21.75,'line'))): look(t,1.3,(-350,-350,750,800),k,(),grid=(i==0 and len(sys.argv)>2)).save(sys.argv[1]+f'/lk{i}.jpg',quality=93)
