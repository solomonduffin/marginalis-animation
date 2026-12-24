import sys,json; from PIL import Image
F=['calm','happy','shock','scared','blink','sad','angry','order','gold']; H=int(sys.argv[2]); R=[]
for n in sys.argv[3:]:
    d='assets/cut/cast/'+n; r=json.load(open(d+'/rig.json')); f=r['parts']['head']['faces']; row=Image.new('RGB',(len(F)*H,H),(224,212,186)); 
    for i,k in enumerate(F): a=Image.open(d+'/'+f[k]); a.thumbnail((H-8,H-8)); row.paste(a,(i*H+4,4),a)
    R.append(row)
S=Image.new('RGB',(len(F)*H,len(R)*H)); [S.paste(x,(0,i*H)) for i,x in enumerate(R)]; S.save(sys.argv[1],quality=88); print(S.size)
