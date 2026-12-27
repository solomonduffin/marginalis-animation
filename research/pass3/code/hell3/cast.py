import json; from PIL import Image,ImageDraw,ImageFont
I=json.load(open('assets/cut/hell3/index.json',encoding='utf8')); assert all(e['license'] in('CC0','Public domain') for e in I)
A=sorted([e for e in I if not e['line_only']],key=lambda e:(e['kind'][0]!='c',-max(e['w'],e['h']))); B=sorted([e for e in I if e['line_only']],key=lambda e:(e['kind'][0]!='c',-max(e['w'],e['h']))); ft=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
def sheet(L,n,N=8,c=230,key='file'):
    s=Image.new('RGB',(N*c,((len(L)+N-1)//N)*(c+18)),(24,17,18)); d=ImageDraw.Draw(s)
    for i,e in enumerate(L):
        im=Image.open(e.get(key) or e['file']).convert('RGBA'); im.thumbnail((c-14,c-14),Image.LANCZOS); x,y=i%N*c,i//N*(c+18); s.paste(im,(x+(c-im.width)//2,y+(c-im.height)//2),im); d.text((x+5,y+c),f"{e['name']}  {max(e['w'],e['h'])}",font=ft,fill='#c8b890')
    s.save(f'research/pass3/img/hell_cast_{n}.jpg',quality=86); print(n,len(L),s.size)
k=48; P=[A[i:i+k] for i in range(0,len(A),k)]+[B[i:i+k] for i in range(0,len(B),k)]
if len(P)>2 and len(P[(len(A)-1)//k])<12: q=P.pop((len(A)-1)//k); P[(len(A)-1)//k-1]+=q
for i,L in enumerate(P): sheet(L,i+1)
