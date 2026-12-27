import sys,io; sys.path.insert(0,'tools'); import net; from PIL import Image,ImageDraw
B='https://openaccess-api.clevelandart.org/api/artworks/'
accs=sys.argv[2:]; items=[]
for a in accs:
    d=net.get(B+a).json()['data']; L=[d['images']]+(d.get('alternate_images') or [])
    for im in L:
        u=(im.get('web') or {}).get('url')
        if u: items.append(u)
n=len(items); C=9; W=Image.new('RGB',(C*220,((n+C-1)//C)*300),'#222'); D=ImageDraw.Draw(W)
for i,u in enumerate(items):
    try: t=Image.open(io.BytesIO(net.get(u,tries=3).content)).convert('RGB'); t.thumbnail((214,276)); W.paste(t,(i%C*220+3,i//C*300+20))
    except BaseException as e: print(u,e)
    D.text((i%C*220+4,i//C*300+4),u.split('/')[-1].replace('_web.jpg',''),fill='#fff')
W.save(sys.argv[1],quality=88)
