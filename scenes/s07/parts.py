import json,sys; from PIL import Image,ImageDraw
d=sys.argv[1]; out=sys.argv[2]; r=json.load(open(d+'/rig.json')); print('h',r.get('height'),'foot',r.get('foot'),'hides',r.get('hides'))
n=list(r['parts']); c=300; W=6; H=(len(n)+W-1)//W; S=Image.new('RGB',(W*c,H*c),(120,140,130)); D=ImageDraw.Draw(S)
for i,k in enumerate(n):
    p=r['parts'][k]; im=Image.open(d+'/'+p['img']).convert('RGBA'); print(k,im.size,'piv',p['pivot'],'par',p.get('parent'),'at',p.get('at'),'z',p.get('z'),'grp',p.get('grp'),'rest',p.get('rest'))
    im.thumbnail((c-20,c-40)); S.paste(im,(i%W*c+5,i//W*c+25),im); D.text((i%W*c+5,i//W*c+5),k,fill=(255,255,255))
S.save(out,quality=88)
