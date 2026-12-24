import sys; from PIL import Image
fs=sys.argv[2:]; H=900; ims=[]
for f in fs:
    a=Image.open(f).convert('RGBA'); k=min(1.6,H/a.height,1000/a.width); a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS); b=Image.new('RGBA',a.size,(90,110,200,255)); b.alpha_composite(a); ims.append(b)
W=sum(i.width+10 for i in ims); o=Image.new('RGB',(W,H),(20,20,20)); x=0
for i in ims: o.paste(i.convert('RGB'),(x,0)); x+=i.width+10
o.save(sys.argv[1])
